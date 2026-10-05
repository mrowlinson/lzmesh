#!/usr/bin/env bash
# lib/limits-darwin.sh — macOS limit enforcement with stock tools only.
#
# Env contract (set by the easy-ssh CLI; see sibling cli-skill lane):
#   EASY_SSH_MEM_LIMIT    bytes, non-negative int. 0/unset = no cap.
#   EASY_SSH_CPU_PERCENT  int, percent of one core (cpus*100). 100+/unset
#                         = unclamped. No hard cap exists on macOS; values
#                         below 100 map to an advisory taskpolicy QoS clamp
#                         plus a nice level (best-effort, documented).
#   EASY_SSH_MEM_POLICY   kill|suspend. Default kill.
#
# Enforcement honesty (see tmp/wave01/mac-research.md):
#   - CPU: taskpolicy QoS + nice only demote scheduling; idle CPU is still
#     fully usable. Never presented as a ceiling.
#   - MEM: userspace RSS tripwire (ps -o rss= poll, 0.2s). taskpolicy -m and
#     ulimit -v are unenforced/rejected unprivileged on macOS 27 and are not
#     used. RSS overcounts shared pages (fail-closed tripwire, not metering).
#
# Exit codes from limits_darwin_exec:
#   target rc     target exited on its own (cap never tripped)
#   137           mem cap tripped, policy=kill (target SIGKILLed)
#   140           mem cap tripped, policy=suspend (target left SIGSTOPped;
#                 operator resumes with kill -CONT)
#   2             invalid limit env
#
# NOTE: policy=suspend leaves the target STOPPED holding its stdio fds.
# Never capture a suspend run via $(...): the stopped target holds the
# pipe open and the capture never completes. Redirect to a file instead
# (see mem_suspend_tier in tests/limits-darwin.sh).

set -u

LIMITS_DARWIN_KILL_EXIT=137
LIMITS_DARWIN_SUSPEND_EXIT=140
LIMITS_DARWIN_USAGE_EXIT=2
LIMITS_DARWIN_POLL_SECS=0.2

limits_darwin_is_uint() {
    [[ ${1:-} =~ ^[0-9]+$ ]]
}

# QoS class for a cpu percent, or empty for unclamped. Prints class|$rc.
limits_darwin_qos_class() {
    local pct=${1:-}
    [[ -z $pct ]] && return 0
    limits_darwin_is_uint "$pct" || { echo "error: EASY_SSH_CPU_PERCENT must be a non-negative int, got '$pct'" >&2; return 1; }
    if (( pct >= 100 )); then
        return 0
    elif (( pct > 50 )); then
        echo "utility"
    elif (( pct > 25 )); then
        echo "utility"
    else
        echo "background"
    fi
}

# Nice level for a cpu percent. Prints 0 when unclamped.
limits_darwin_nice_level() {
    local pct=${1:-}
    [[ -z $pct ]] && { echo "0"; return 0; }
    limits_darwin_is_uint "$pct" || { echo "error: EASY_SSH_CPU_PERCENT must be a non-negative int, got '$pct'" >&2; return 1; }
    if (( pct >= 100 )); then
        echo "0"
    elif (( pct > 75 )); then
        echo "5"
    elif (( pct > 50 )); then
        echo "10"
    elif (( pct > 25 )); then
        echo "15"
    else
        echo "19"
    fi
}

# Warn-only preflight. Always returns 0; never blocks launch.
limits_darwin_preflight() {
    local batt therm pressure avail_kb
    if command -v pmset >/dev/null 2>&1; then
        batt=$(pmset -g batt 2>/dev/null | head -n 3 || true)
        if [[ $batt == *"discharg"* ]]; then
            local pct
            pct=$(printf '%s' "$batt" | grep -o '[0-9]*%' | head -n 1 | tr -d '%' || true)
            if [[ -n ${pct:-} ]] && (( pct < 20 )); then
                echo "easy-ssh limits: warning: battery discharging at ${pct}%" >&2
            fi
        fi
        therm=$(pmset -g therm 2>/dev/null || true)
        if [[ -n $therm && $therm != *"No thermal warning"* ]]; then
            echo "easy-ssh limits: warning: thermal warning recorded (pmset -g therm)" >&2
        fi
    fi
    if command -v sysctl >/dev/null 2>&1; then
        pressure=$(sysctl -n kern.memorystatus_vm_pressure_level 2>/dev/null || true)
        if [[ $pressure == "4" ]]; then
            echo "easy-ssh limits: warning: memory pressure critical" >&2
        elif [[ $pressure == "2" ]]; then
            echo "easy-ssh limits: warning: memory pressure elevated" >&2
        fi
    fi
    avail_kb=$(df -k / 2>/dev/null | awk 'NR==2 {print $4}' || true)
    if limits_darwin_is_uint "${avail_kb:-}" && (( avail_kb < 1048576 )); then
        echo "easy-ssh limits: warning: root disk low (${avail_kb}KB free)" >&2
    fi
    return 0
}

# Print pid plus all descendants (parent first), one per line.
# String queue (not arrays): safe under set -u on bash 3.2.
limits_darwin_tree_pids() {
    local root=$1 queue pid child
    queue="$root"
    echo "$root"
    while [[ -n $queue ]]; do
        pid=${queue%% *}
        if [[ $queue == *" "* ]]; then
            queue=${queue#* }
        else
            queue=""
        fi
        for child in $(pgrep -P "$pid" 2>/dev/null || true); do
            echo "$child"
            queue="$queue $child"
        done
    done
}

# Total RSS in KB for pid tree. Prints 0 when nothing is measurable.
limits_darwin_tree_rss_kb() {
    local root=$1 total=0 rss pid
    for pid in $(limits_darwin_tree_pids "$root" 2>/dev/null); do
        rss=$(ps -o rss= -p "$pid" 2>/dev/null | tr -d ' ' || true)
        if limits_darwin_is_uint "${rss:-}"; then
            total=$((total + rss))
        fi
    done
    echo "$total"
}

limits_darwin_signal_tree() {
    local sig=$1 root=$2 pid
    for pid in $(limits_darwin_tree_pids "$root" 2>/dev/null); do
        kill "-$sig" "$pid" 2>/dev/null || true
    done
}

limits_darwin_tree_dead() {
    local root=$1 pid
    for pid in $(limits_darwin_tree_pids "$root" 2>/dev/null); do
        kill -0 "$pid" 2>/dev/null || continue
        return 1
    done
    return 0
}

# Run "$@" under the env-contract limits. See header for exit codes.
limits_darwin_exec() {
    (( $# >= 1 )) || { echo "error: limits_darwin_exec needs a command" >&2; return "$LIMITS_DARWIN_USAGE_EXIT"; }

    local mem_limit=${EASY_SSH_MEM_LIMIT:-}
    local cpu_pct=${EASY_SSH_CPU_PERCENT:-}
    local policy=${EASY_SSH_MEM_POLICY:-kill}

    if [[ -n $mem_limit ]]; then
        limits_darwin_is_uint "$mem_limit" || { echo "error: EASY_SSH_MEM_LIMIT must be bytes (non-negative int), got '$mem_limit'" >&2; return "$LIMITS_DARWIN_USAGE_EXIT"; }
    fi
    if [[ -n $cpu_pct ]]; then
        limits_darwin_is_uint "$cpu_pct" || { echo "error: EASY_SSH_CPU_PERCENT must be a non-negative int, got '$cpu_pct'" >&2; return "$LIMITS_DARWIN_USAGE_EXIT"; }
    fi
    case "$policy" in
        kill|suspend) ;;
        *) echo "error: EASY_SSH_MEM_POLICY must be kill|suspend, got '$policy'" >&2; return "$LIMITS_DARWIN_USAGE_EXIT"; ;;
    esac

    limits_darwin_preflight

    local prefix=() qos nice_level
    if [[ -n $cpu_pct ]] && (( cpu_pct < 100 )); then
        qos=$(limits_darwin_qos_class "$cpu_pct")
        nice_level=$(limits_darwin_nice_level "$cpu_pct")
        if (( nice_level > 0 )) && command -v nice >/dev/null 2>&1; then
            prefix+=(nice -n "$nice_level")
        fi
        if [[ -n $qos ]] && command -v taskpolicy >/dev/null 2>&1; then
            prefix+=(taskpolicy -c "$qos")
        fi
    fi

    # No memory cap: run foreground, preserve exact exit code.
    # (${#prefix[@]} guard: "${prefix[@]}" on an empty array is fatal
    # under set -u on bash 3.2.)
    if [[ -z $mem_limit || $mem_limit == "0" ]]; then
        if (( ${#prefix[@]} > 0 )); then
            "${prefix[@]}" "$@"
        else
            "$@"
        fi
        return $?
    fi

    local cap_kb=$(((mem_limit + 1023) / 1024))
    (( cap_kb >= 1 )) || cap_kb=1

    if (( ${#prefix[@]} > 0 )); then
        "${prefix[@]}" "$@" &
    else
        "$@" &
    fi
    local target=$!
    local rss tripped=""

    while kill -0 "$target" 2>/dev/null; do
        rss=$(limits_darwin_tree_rss_kb "$target")
        if (( rss >= cap_kb )); then
            tripped=$rss
            break
        fi
        sleep "$LIMITS_DARWIN_POLL_SECS"
    done

    if [[ -z $tripped ]]; then
        wait "$target"
        return $?
    fi

    if [[ $policy == "suspend" ]]; then
        limits_darwin_signal_tree STOP "$target"
        echo "easy-ssh limits: memory cap ${mem_limit}B exceeded (rss ${tripped}KB); suspended pid $target (kill -CONT to resume)" >&2
        return "$LIMITS_DARWIN_SUSPEND_EXIT"
    fi

    limits_darwin_signal_tree TERM "$target"
    local i
    for i in 1 2 3 4 5 6 7 8 9 10; do
        limits_darwin_tree_dead "$target" && break
        sleep "$LIMITS_DARWIN_POLL_SECS"
    done
    limits_darwin_signal_tree KILL "$target"
    wait "$target" 2>/dev/null || true
    echo "easy-ssh limits: memory cap ${mem_limit}B exceeded (rss ${tripped}KB); killed pid $target" >&2
    return "$LIMITS_DARWIN_KILL_EXIT"
}

# Direct execution: limit this command.
if [[ "${BASH_SOURCE[0]:-}" == "$0" ]]; then
    limits_darwin_exec "$@"
fi
