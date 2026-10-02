#!/bin/bash
# Mailbox watcher: alert on QUESTIONs lacking ANSWERs. stdout sparse (alerts only).
# State: tmp/mailbox-watch/<id> = "first_epoch last_epoch alerts".
# Dies with parent session; re-arm is a resume-checklist item.
cd /Users/mrowlinson/Projects/LZMESH-cleanroom || exit 3
ST=tmp/mailbox-watch
mkdir -p "$ST" || exit 3
echo "WATCHER-START $(date -u +%FT%TZ 2>/dev/null || echo nodate)"
pass1=1
[ -f "$ST/PASS1DONE" ] && pass1=0
while true; do
  for q in tmp/queries/QUESTION-*.md; do
    [ -f "$q" ] || continue
    id="${q#tmp/queries/QUESTION-}"; id="${id%.md}"
    [ -f "tmp/hints/answers/ANSWER-${id}.md" ] && continue
    now=$(date +%s) || exit 3
    sf="$ST/$id"
    if [ ! -f "$sf" ]; then
      echo "$now $now 0" > "$sf" || exit 3
      if [ "$pass1" = "0" ]; then
        echo "MAILBOX-NEW $id"
        echo "$now $now 1" > "$sf" || exit 3
      fi
      continue
    fi
    read first last count < "$sf"
    case "$count" in ''|*[!0-9]*) count=0;; esac
    case "$first" in ''|*[!0-9]*) first=$now;; esac
    case "$last" in ''|*[!0-9]*) last=$now;; esac
    if [ "$((now - last))" -ge 1200 ] && [ "$count" -lt 3 ]; then
      echo "MAILBOX-REALERT $id age=$((now - first))s n=$((count + 1))"
      echo "$first $now $((count + 1))" > "$sf" || exit 3
    fi
  done
  # R12-comms: alert once on new memo drops.
  for f in tmp/hints/drops/*; do
    [ -f "$f" ] || continue
    [ "$(basename "$f")" = ".gitkeep" ] && continue
    id="drop-$(basename "$f")"
    if [ ! -f "$ST/$id" ]; then
      date +%s > "$ST/$id" || exit 3
      [ "$pass1" = "0" ] && echo "MAILBOX-DROP $(basename "$f")"
    fi
  done
  # R12-comms: alert once on new comms-bus msgs.
  for lane in tmp/comms/inbox/*/; do
    [ -d "$lane" ] || continue
    lname="$(basename "$lane")"
    for m in "$lane"*.json; do
      [ -f "$m" ] || continue
      id="comms-${lname}-$(basename "$m")"
      if [ ! -f "$ST/$id" ]; then
        date +%s > "$ST/$id" || exit 3
        [ "$pass1" = "0" ] && echo "COMMS-NEW $lname/$(basename "$m")"
      fi
    done
  done
  [ "$pass1" = "1" ] && { touch "$ST/PASS1DONE"; pass1=0; }
  sleep 15 || exit 3
done
