# lib/limits-linux.sh -- Linux resource-limit enforcement for easy-ssh.
#
# Source of truth for limit parsing (client side) and the remote probe+exec
# snippet (server side). Standalone: tests/limits-linux.sh sources this file
# directly. Embedding into ./easy-ssh (if any) is owned by the CLI wiring.
#
# Requires the host script to define: die().
# Bash 3.2 compatible (macOS system bash). No arrays, no associative arrays,
# no ${var^^}, no mapfile.
#
# Fixed env contract (all lanes):
#   EASY_SSH_MEM_LIMIT    bytes, plain integer (client parses 4G-style input)
#   EASY_SSH_CPU_PERCENT  integer, percent of one core (cpus * 100)
#   EASY_SSH_MEM_POLICY   kill | suspend (default: kill)
# Flags: submit/run [--mem 4G] [--cpu 50%] [--cpus 2];
# --cpu and --cpus together is an error.

# Print a canonical byte count for a --mem spec (1024, 512M, 4G, 1T, ...).
limits_linux_parse_mem() {
    local spec=$1
    local re='^([0-9]+)([KkMmGgTt][iI]?[Bb]?|[Bb])?$'
    local num unit mult
    [[ $spec =~ $re ]] || die "invalid --mem value '$spec' (want bytes like 1024, or 512M, 4G)"
    num=${BASH_REMATCH[1]}
    unit=${BASH_REMATCH[2]:-}
    num=${num#"${num%%[!0]*}"}; [ -n "$num" ] || num=0
    [ "${#num}" -le 18 ] || die "invalid --mem value '$spec' (size overflows)"
    [ "$num" -ge 1 ] || die "invalid --mem value '$spec' (must be >= 1)"
    mult=1
    case $unit in
        [Kk]*) mult=1024 ;;
        [Mm]*) mult=1048576 ;;
        [Gg]*) mult=1073741824 ;;
        [Tt]*) mult=1099511627776 ;;
    esac
    local bytes=$((num * mult))
    # $(( )) wraps silently on overflow; bytes < num proves it (mult >= 1).
    [ "$bytes" -ge "$num" ] || die "invalid --mem value '$spec' (size overflows)"
    printf '%s\n' "$bytes"
}

# Print an integer percent for a --cpu spec (50, 50%).
limits_linux_parse_cpu() {
    local spec=$1
    local re='^([0-9]+)%?$'
    local num
    [[ $spec =~ $re ]] || die "invalid --cpu value '$spec' (want percent like 50 or 50%)"
    num=${BASH_REMATCH[1]}
    num=${num#"${num%%[!0]*}"}; [ -n "$num" ] || num=0
    [ "${#num}" -le 18 ] || die "invalid --cpu value '$spec' (size overflows)"
    [ "$num" -ge 1 ] || die "invalid --cpu value '$spec' (must be >= 1)"
    printf '%s\n' "$num"
}

# Print an integer percent for a --cpus spec (2, 1.5, 0.5).
# Fractional counts truncate past two decimals (1.567 -> 156), matching the CLI.
limits_linux_parse_cpus() {
    local spec=$1
    local re='^([0-9]+)(\.([0-9]+))?$'
    local int frac pct
    [[ $spec =~ $re ]] || die "invalid --cpus value '$spec' (want core count like 2)"
    int=${BASH_REMATCH[1]}
    frac=${BASH_REMATCH[3]:-}
    frac=${frac}00
    frac=${frac:0:2}
    int=${int#"${int%%[!0]*}"}; [ -n "$int" ] || int=0
    frac=${frac#"${frac%%[!0]*}"}; [ -n "$frac" ] || frac=0
    [ "${#int}" -le 18 ] || die "invalid --cpus value '$spec' (size overflows)"
    { [ "$int" -gt 0 ] || [ "$frac" -gt 0 ]; } || die "invalid --cpus value '$spec' (must be greater than zero)"
    pct=$((int * 100 + frac))
    # $(( )) wraps silently on overflow; pct < int proves it (100x scale-up).
    [ "$pct" -ge "$int" ] || die "invalid --cpus value '$spec' (size overflows)"
    printf '%s\n' "$pct"
}

# Parse leading --mem/--cpu/--cpus options from "$@".
# Flags override EASY_SSH_MEM_LIMIT / EASY_SSH_CPU_PERCENT from the environment.
# On success sets LIMITS_NSHIFT to the number of "$@" entries consumed.
# Dies on invalid values or on --cpu combined with --cpus.
limits_linux_parse_limit_flags() {
    local mem cpu saw_cpu saw_cpus n val
    mem=${EASY_SSH_MEM_LIMIT:-}
    cpu=${EASY_SSH_CPU_PERCENT:-}
    saw_cpu=0
    saw_cpus=0
    n=0
    if [ -n "$mem" ]; then
        case $mem in
            '' | *[!0-9]*) die "invalid EASY_SSH_MEM_LIMIT '$mem' (want bytes integer)" ;;
        esac
        [ "${#mem}" -le 18 ] || die "invalid EASY_SSH_MEM_LIMIT '$mem' (size overflows)"
        [ "$mem" -ge 1 ] || die "invalid EASY_SSH_MEM_LIMIT '$mem' (want bytes >= 1)"
    fi
    if [ -n "$cpu" ]; then
        case $cpu in
            '' | *[!0-9]*) die "invalid EASY_SSH_CPU_PERCENT '$cpu' (want integer percent)" ;;
        esac
        [ "${#cpu}" -le 18 ] || die "invalid EASY_SSH_CPU_PERCENT '$cpu' (size overflows)"
        [ "$cpu" -ge 1 ] || die "invalid EASY_SSH_CPU_PERCENT '$cpu' (want integer >= 1)"
    fi
    while [ $# -gt 0 ]; do
        case "$1" in
            --mem)
                [ $# -ge 2 ] || die "missing value for --mem"
                mem=$(limits_linux_parse_mem "$2") || return 1
                shift 2
                n=$((n + 2))
                ;;
            --mem=*)
                mem=$(limits_linux_parse_mem "${1#--mem=}") || return 1
                shift
                n=$((n + 1))
                ;;
            --cpu)
                [ "$saw_cpus" -eq 0 ] || die "cannot combine --cpu and --cpus"
                [ $# -ge 2 ] || die "missing value for --cpu"
                cpu=$(limits_linux_parse_cpu "$2") || return 1
                saw_cpu=1
                shift 2
                n=$((n + 2))
                ;;
            --cpu=*)
                [ "$saw_cpus" -eq 0 ] || die "cannot combine --cpu and --cpus"
                cpu=$(limits_linux_parse_cpu "${1#--cpu=}") || return 1
                saw_cpu=1
                shift
                n=$((n + 1))
                ;;
            --cpus)
                [ "$saw_cpu" -eq 0 ] || die "cannot combine --cpu and --cpus"
                [ $# -ge 2 ] || die "missing value for --cpus"
                val=$(limits_linux_parse_cpus "$2") || return 1
                cpu=$val
                saw_cpus=1
                shift 2
                n=$((n + 2))
                ;;
            --cpus=*)
                [ "$saw_cpu" -eq 0 ] || die "cannot combine --cpu and --cpus"
                val=$(limits_linux_parse_cpus "${1#--cpus=}") || return 1
                cpu=$val
                saw_cpus=1
                shift
                n=$((n + 1))
                ;;
            --)
                shift
                n=$((n + 1))
                break
                ;;
            --*)
                die "unknown limit option: $1"
                ;;
            *)
                break
                ;;
        esac
    done
    EASY_SSH_MEM_LIMIT=$mem
    EASY_SSH_CPU_PERCENT=$cpu
    if [ -n "$mem" ] || [ -n "$cpu" ]; then
        case ${EASY_SSH_MEM_POLICY:-kill} in
            kill | suspend) ;;
            *) die "invalid EASY_SSH_MEM_POLICY '${EASY_SSH_MEM_POLICY}' (want kill or suspend)" ;;
        esac
    fi
    LIMITS_NSHIFT=$n
}

# True when any limit is configured.
limits_linux_enabled() {
    [ -n "${EASY_SSH_MEM_LIMIT:-}" ] || [ -n "${EASY_SSH_CPU_PERCENT:-}" ]
}

# Print VAR=val assignments (space separated) exporting the active limits
# for the remote snippet. Only call when limits_linux_enabled is true.
limits_linux_env_assignments() {
    local out=""
    [ -n "${EASY_SSH_MEM_LIMIT:-}" ] && out="EASY_SSH_MEM_LIMIT=${EASY_SSH_MEM_LIMIT}"
    if [ -n "${EASY_SSH_CPU_PERCENT:-}" ]; then
        [ -n "$out" ] && out="$out "
        out="${out}EASY_SSH_CPU_PERCENT=${EASY_SSH_CPU_PERCENT}"
    fi
    [ -n "$out" ] && out="$out "
    out="${out}EASY_SSH_MEM_POLICY=${EASY_SSH_MEM_POLICY:-kill}"
    printf '%s' "$out"
}

# Print the remote probe+exec snippet. Runs on the server under
# `bash -c '<snippet>' easy-ssh-limits '<command source>'` with the
# EASY_SSH_* limit env vars set. $1 is shell source for the job command.
# Path selection happens server-side: systemd-run primary, then the
# fallback chain (nice + cpulimit-if-present + RSS monitor).
# No arrays: must run on old server bash (RHEL6-era 4.1+) too.
limits_linux_remote_snippet() {
    cat <<'LIMITS_SNIPPET_EOF'
_easy_cmd=$1
_easy_mem=${EASY_SSH_MEM_LIMIT:-}
_easy_cpu=${EASY_SSH_CPU_PERCENT:-}
_easy_policy=${EASY_SSH_MEM_POLICY:-kill}
_easy_props=""
[ -n "$_easy_mem" ] && _easy_props="$_easy_props -p MemoryMax=$_easy_mem"
[ -n "$_easy_cpu" ] && _easy_props="$_easy_props -p CPUQuota=${_easy_cpu}%"
_easy_flags=""
_easy_sys=0
if command -v systemd-run >/dev/null 2>&1 && [ -d /run/systemd/system ]; then
    # Canary each argv variant: validates flags and properties on this host.
    # shellcheck disable=SC2086
    if systemd-run --user --scope -q -G $_easy_props -- true >/dev/null 2>&1; then
        _easy_flags="--user --scope -q -G"
        _easy_sys=1
    # shellcheck disable=SC2086
    elif systemd-run --user --scope -q $_easy_props -- true >/dev/null 2>&1; then
        _easy_flags="--user --scope -q"
        _easy_sys=1
    fi
fi
if [ "$_easy_sys" = 1 ]; then
    # --scope is synchronous and propagates the command exit code.
    # shellcheck disable=SC2086
    exec systemd-run $_easy_flags $_easy_props -- bash -c "$_easy_cmd"
fi
_easy_tree_pids() {
    if command -v ps >/dev/null 2>&1; then
        ps -e -o pid= -o ppid= -o rss= 2>/dev/null | awk -v root="$1" '
            { pid[$1] = $2 }
            END {
                member[root] = 1; changed = 1
                while (changed) {
                    changed = 0
                    for (p in pid) {
                        if ((pid[p] in member) && !(p in member)) {
                            member[p] = 1; changed = 1
                        }
                    }
                }
                for (p in member) print p
            }'
    else
        echo "$1"
    fi
}
_easy_tree_rss_kb() {
    if command -v ps >/dev/null 2>&1; then
        ps -e -o pid= -o ppid= -o rss= 2>/dev/null | awk -v root="$1" '
            { pid[$1] = $2; rss[$1] = $3 }
            END {
                member[root] = 1; changed = 1
                while (changed) {
                    changed = 0
                    for (p in pid) {
                        if ((pid[p] in member) && !(p in member)) {
                            member[p] = 1; changed = 1
                        }
                    }
                }
                sum = 0
                for (p in member) sum += rss[p]
                print sum + 0
            }'
    else
        awk '/^VmRSS:/ { print $2 + 0; found = 1 } END { if (!found) print 0 }' "/proc/$1/status" 2>/dev/null || echo 0
    fi
}
_easy_flag=""
_easy_tmpd=""
if [ -n "$_easy_mem" ]; then
    _easy_tmpd=$(mktemp -d "${TMPDIR:-/tmp}/easy-ssh-limits.XXXXXX" 2>/dev/null) || {
        echo "easy-ssh: cannot create scratch dir for memory monitor" >&2
        exit 1
    }
    _easy_flag="$_easy_tmpd/suspended"
fi
if command -v nice >/dev/null 2>&1; then
    nice -n 10 bash -c "$_easy_cmd" &
else
    bash -c "$_easy_cmd" &
fi
_easy_target=$!
_easy_clamp=""
if [ -n "$_easy_cpu" ]; then
    if command -v cpulimit >/dev/null 2>&1; then
        _easy_cap=$_easy_cpu
        if [ "$_easy_cap" -gt 100 ]; then
            _easy_cap=100
            echo "easy-ssh: CPU fallback capped at 100% (cpulimit throttles one process)" >&2
        fi
        cpulimit -q -l "$_easy_cap" -p "$_easy_target" 2>/dev/null &
        _easy_clamp=$!
    else
        echo "easy-ssh: no CPU throttle available (no systemd, no cpulimit); nice only" >&2
    fi
fi
_easy_mon=""
if [ -n "$_easy_mem" ]; then
    (
        _easy_lim_kb=$((_easy_mem / 1024))
        [ "$_easy_lim_kb" -lt 1 ] && _easy_lim_kb=1
        while kill -0 "$_easy_target" 2>/dev/null; do
            _easy_rss=$(_easy_tree_rss_kb "$_easy_target")
            case $_easy_rss in '' | *[!0-9]*) _easy_rss=0 ;; esac
            if [ "$_easy_rss" -gt "$_easy_lim_kb" ]; then
                if [ "$_easy_policy" = suspend ]; then
                    [ -n "$_easy_clamp" ] && kill "$_easy_clamp" 2>/dev/null
                    # shellcheck disable=SC2086,SC2046
                    kill -STOP $(_easy_tree_pids "$_easy_target") 2>/dev/null
                    printf 'memory limit exceeded (RSS %sKB > %sKB); job suspended (SIGSTOP), resume with: kill -CONT %s\n' "$_easy_rss" "$_easy_lim_kb" "$_easy_target" > "$_easy_flag"
                    exit 0
                else
                    echo "easy-ssh: memory limit exceeded (RSS ${_easy_rss}KB > ${_easy_lim_kb}KB); killing job" >&2
                    # shellcheck disable=SC2086,SC2046
                    kill -KILL $(_easy_tree_pids "$_easy_target") 2>/dev/null
                    exit 0
                fi
            fi
            sleep 0.5
        done
    ) &
    _easy_mon=$!
fi
_easy_rc=0
_easy_susp=0
while kill -0 "$_easy_target" 2>/dev/null; do
    if [ -n "$_easy_flag" ] && [ -f "$_easy_flag" ]; then
        echo "easy-ssh: $(cat "$_easy_flag")" >&2
        _easy_rc=99
        _easy_susp=1
        break
    fi
    sleep 0.2
done
if [ -n "$_easy_flag" ] && [ -f "$_easy_flag" ]; then
    _easy_rc=99
    _easy_susp=1
else
    wait "$_easy_target"
    _easy_rc=$?
fi
[ -n "$_easy_clamp" ] && kill "$_easy_clamp" 2>/dev/null
[ -n "$_easy_mon" ] && kill "$_easy_mon" 2>/dev/null
# Never wait when suspended: the target is alive-but-STOPPED, so a bare
# wait would block forever. Clamp/mon are already dead (monitor exits
# after suspending, and it kills the clamp first so SIGCONT cannot resume).
[ "$_easy_susp" = 1 ] || wait 2>/dev/null
[ -n "$_easy_tmpd" ] && rm -rf "$_easy_tmpd"
exit "$_easy_rc"
LIMITS_SNIPPET_EOF
}

# Wrap shell source for remote execution under the active limits.
# Prints the input unchanged when no limit is configured.
limits_linux_wrap_command() {
    local cmd_text=$1
    local snippet qsnippet qcmd assignments
    if ! limits_linux_enabled; then
        printf '%s' "$cmd_text"
        return 0
    fi
    snippet=$(limits_linux_remote_snippet) || return 1
    assignments=$(limits_linux_env_assignments) || return 1
    printf -v qsnippet '%q' "$snippet"
    printf -v qcmd '%q' "$cmd_text"
    printf '%s bash -c %s easy-ssh-limits %s' "$assignments" "$qsnippet" "$qcmd"
}
