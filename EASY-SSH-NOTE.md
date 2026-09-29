# easy-ssh wiring (lane p11-sshwire, INFRA-ONLY)

Remote job scaffold for LZMESH-cleanroom. No port/, timing, or benchmark changes.

## Paths

- Local project: repo root (run easy-ssh from here)
- Config: `.easy-ssh.conf` → host `MacBookAir`, remote_dir `~/Projects/LZMESH-jobs`
- Ignores: `.easy-ssh-ignore` (build/, *.o, *.a, port_cli, tmp/, vectors/, noise)
- Remote job dir: `/Users/meganrowlinson/Projects/LZMESH-jobs` (rsync target, NOT a git checkout)
- Pristine checkout (NEVER a sync target): `/Users/meganrowlinson/Projects/LZMESH-cleanroom`

## Verified 2026-09-29 (PATH="$HOME/.easy-ssh:$PATH"; CLI lives at ~/.easy-ssh, NOT on default PATH)

1. `printf 'MacBookAir\n~/Projects/LZMESH-jobs\n' | easy-ssh init` → wrote .easy-ssh.conf
2. `easy-ssh run "uname -m && sw_vers -productVersion && pwd"` → arm64, 27.0.1, .../LZMESH-jobs (sync 5.4MB total = tmp/ excluded)
3. `easy-ssh submit "echo ROUNDTRIP-OK && echo hello-from-air > sshwire-probe.txt && cat sshwire-probe.txt"` → pid 70310
4. `easy-ssh monitor` → ROUNDTRIP-OK, hello-from-air, exit 0; `easy-ssh status` → job: finished (exit 0)
5. `easy-ssh pull sshwire-probe.txt` → fetched `hello-from-air` (15 bytes); probe file removed both sides after

## Checkout-untouched proof

- BEFORE: Air `~/Projects/LZMESH-cleanroom` @ ed9443a8, `git status --short` empty
- AFTER: same HEAD ed9443a8, status empty. Job dir is a separate path; checkout never synced to.

## Usage for later lanes

```bash
export PATH="$HOME/.easy-ssh:$PATH"
easy-ssh submit "<cmd>"   # substantive work only; runs in ~/Projects/LZMESH-jobs
easy-ssh monitor          # stream; Ctrl+C detaches, job keeps running
easy-ssh status           # ssh + job state
easy-ssh pull <rel-path>  # fetch artifact (relative to remote_dir)
```

Keep footprint tiny on the Air; pull results, then clean up remote job dirs.
