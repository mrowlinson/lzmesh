#!/usr/bin/env python3
"""Two-end self-test for the wave comms bus. Writes tmp/comms/selftest.log.

Proves, with measured latencies:
  part A (direct): parked waitmsg receiver + sendmsg sender, 5 msgs.
    wake latency (sent_ts -> waitmsg return) < 1s each.
  part B (ack): ackd acks a test QUESTION + test drop + each part-A msg.
    ack latency (file mtime -> ack_ts) < 1s each.
  part C (dispatcher): dispatch routes dispatcher-lane msg to a sink lane.
    dispatcher hop (sent_ts -> forward) < 1s, sink e2e < 2s,
    ack carries the recv/ack/triage triple.
  part D (watcher): extended watch.sh emits COMMS-NEW + MAILBOX-DROP.

All test artifacts (test Q/drop/msgs/acks/state) are removed afterwards;
only selftest.log remains as evidence. Exit 0 = PASS, 1 = FAIL.
"""
import json
import os
import shutil
import subprocess
import sys
import time
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
COMMS = REPO / "tmp" / "comms"
INBOX = COMMS / "inbox"
ACKDIR = COMMS / "ack"
QUERIES = REPO / "tmp" / "queries"
DROPS = REPO / "tmp" / "hints" / "drops"
WATCH = REPO / "tmp" / "mailbox-watch"
LOG = COMMS / "selftest.log"

LANE = "selftest"
SINK = "selftest-sink"
QNAME = "QUESTION-SELFTEST-R12-COMMS.md"
DNAME = "SELFTEST-R12-COMMS.md"

lines = []


def log(s: str):
    print(s, flush=True)
    lines.append(s)


def run(cmd, timeout=30, **kw):
    return subprocess.run(cmd, capture_output=True, text=True, timeout=timeout, **kw)


def cleanup():
    for p in [QUERIES / QNAME, DROPS / DNAME]:
        try:
            p.unlink()
        except OSError:
            pass
    for d in [INBOX / LANE, INBOX / SINK]:
        shutil.rmtree(d, ignore_errors=True)
    test_ids = (["SELFTEST-A%d" % i for i in range(1, 6)]
                + ["Q-SELFTEST-R12-COMMS", "D-SELFTEST-R12-COMMS.md",
                   "SELFTEST-C1"])
    for tid in test_ids:
        try:
            (ACKDIR / (tid + ".json")).unlink()
        except OSError:
            pass
    # watcher state created by part D
    for p in WATCH.glob("comms-selftest*"):
        try:
            p.unlink()
        except OSError:
            pass
    for p in WATCH.glob("drop-SELFTEST-*"):
        try:
            p.unlink()
        except OSError:
            pass
    for p in list(WATCH.glob("SELFTEST-*")) + list(WATCH.glob("W-SELFTEST-*")):
        try:
            p.unlink()
        except OSError:
            pass


def wait_for(path: Path, timeout: float) -> bool:
    t0 = time.time()
    while time.time() - t0 < timeout:
        if path.exists():
            return True
        time.sleep(0.05)
    return False


def main():
    failures = []
    py = sys.executable
    cleanup()
    (INBOX / LANE).mkdir(parents=True, exist_ok=True)
    (INBOX / SINK).mkdir(parents=True, exist_ok=True)
    log("SELFTEST-START %s" % time.strftime("%FT%TZ", time.gmtime()))

    # ---- part A + B: ackd + direct waitmsg/sendmsg ----
    ackd = subprocess.Popen([py, str(COMMS / "ackd.py"), "--run-secs", "60",
                             "--no-backfill"],
                            stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                            text=True)
    try:
        time.sleep(0.5)  # let ackd park
        for i in range(1, 6):
            mid = "SELFTEST-A%d" % i
            rx = subprocess.Popen([py, str(COMMS / "waitmsg.py"), LANE, "15"],
                                  stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                                  text=True)
            time.sleep(0.5)  # ensure receiver parked before send
            r = run([py, str(COMMS / "sendmsg.py"), LANE, "--from", "selftest",
                     "--subject", "partA %d" % i, "--body", "hello %d" % i,
                     "--id", mid])
            if r.returncode != 0:
                failures.append("sendmsg A%d failed: %s" % (i, r.stderr.strip()))
                rx.kill()
                continue
            try:
                out, err = rx.communicate(timeout=15)
            except subprocess.TimeoutExpired:
                rx.kill()
                failures.append("waitmsg A%d: no delivery within 15s" % i)
                continue
            if rx.returncode != 0:
                failures.append("waitmsg A%d exit=%d" % (i, rx.returncode))
                continue
            try:
                msg = json.loads(out)
                sent_ts = float(msg["sent_ts"])
                lat = time.time() - sent_ts
            except (ValueError, KeyError, TypeError):
                failures.append("waitmsg A%d: bad payload" % i)
                continue
            ok = lat < 1.0
            log("PART-A msg=%s wake_latency=%.3f %s [%s]" %
                (mid, lat, "OK" if ok else "FAIL", err.strip().splitlines()[-1]
                 if err.strip() else "no-stderr"))
            if not ok:
                failures.append("wake latency A%d = %.3f >= 1s" % (i, lat))
            # ack for this msg must exist with recv+ack ts within 1s of arrival
            ap = ACKDIR / (mid + ".json")
            if not wait_for(ap, 5):
                failures.append("ack missing for %s" % mid)
                continue
            ack = json.loads(ap.read_text())
            alat = ack["ack_ts"] - sent_ts  # arrival -> ack stamp
            ok = ("recv_ts" in ack and "ack_ts" in ack and alat < 1.0)
            log("PART-B msg=%s ack_latency=%.3f %s" %
                (mid, alat, "OK" if ok else "FAIL"))
            if not ok:
                failures.append("ack latency %s = %.3f" % (mid, alat))

        # test QUESTION + drop -> ackd must ack within 1s of arrival
        q = QUERIES / QNAME
        q.write_text("# selftest question\n")
        t_arr = q.stat().st_mtime
        aqp = ACKDIR / "Q-SELFTEST-R12-COMMS.json"
        if wait_for(aqp, 5):
            a = json.loads(aqp.read_text())
            lat = a["ack_ts"] - t_arr
            ok = lat < 1.0
            log("PART-B Q-SELFTEST-R12-COMMS ack_latency=%.3f %s" %
                (lat, "OK" if ok else "FAIL"))
            if not ok:
                failures.append("Q ack latency %.3f" % lat)
        else:
            failures.append("Q ack missing")
        d = DROPS / DNAME
        d.write_text("# selftest drop\n")
        t_arr = d.stat().st_mtime
        adp = ACKDIR / "D-SELFTEST-R12-COMMS.md.json"
        if wait_for(adp, 5):
            a = json.loads(adp.read_text())
            lat = a["ack_ts"] - t_arr
            ok = lat < 1.0
            log("PART-B D-SELFTEST-R12-COMMS.md ack_latency=%.3f %s" %
                (lat, "OK" if ok else "FAIL"))
            if not ok:
                failures.append("drop ack latency %.3f" % lat)
        else:
            failures.append("drop ack missing")
        # Retire part-B artifacts now: part D's watcher run must see only
        # what part D plants (no stray MAILBOX-NEW/DROP state).
        for p in [QUERIES / QNAME, DROPS / DNAME]:
            try:
                p.unlink()
            except OSError:
                pass
    finally:
        ackd.terminate()
        try:
            ack_out = ackd.communicate(timeout=10)[0]
        except subprocess.TimeoutExpired:
            ackd.kill()
            ack_out = ""
    for ln in (ack_out or "").strip().splitlines():
        if ln.startswith("ACK "):
            log("ackd: " + ln)

    # ---- part C: dispatcher routes dispatcher-lane -> sink ----
    disp = subprocess.Popen([py, str(COMMS / "dispatch.py"), "--run-secs", "30"],
                            stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                            text=True)
    try:
        time.sleep(0.5)
        mid = "SELFTEST-C1"
        rx = subprocess.Popen([py, str(COMMS / "waitmsg.py"), SINK, "15"],
                              stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                              text=True)
        time.sleep(0.5)
        r = run([py, str(COMMS / "sendmsg.py"), "dispatcher", "--from", "selftest",
                 "--subject", "partC", "--body", "route me", "--id", mid,
                 "--route", SINK])
        if r.returncode != 0:
            failures.append("sendmsg C1 failed: %s" % r.stderr.strip())
            rx.kill()
        else:
            try:
                out, err = rx.communicate(timeout=15)
            except subprocess.TimeoutExpired:
                rx.kill()
                failures.append("dispatcher e2e: sink got nothing within 15s")
                out = ""
            if out:
                msg = json.loads(out)
                e2e = time.time() - float(msg["sent_ts"])
                ok = e2e < 2.0
                log("PART-C msg=%s sink_e2e=%.3f %s" %
                    (mid, e2e, "OK" if ok else "FAIL"))
                if not ok:
                    failures.append("dispatcher e2e %.3f >= 2s" % e2e)
        ap = ACKDIR / (mid + ".json")
        if wait_for(ap, 5):
            a = json.loads(ap.read_text())
            triple = all(k in a for k in ("recv_ts", "ack_ts", "triage_ts"))
            hop = a.get("triage_ts", 0) - a.get("recv_ts", 0)
            ok = triple and hop < 1.0 and a.get("route") == SINK
            log("PART-C msg=%s triple=%s route=%s hop=%.3f %s" %
                (mid, triple, a.get("route"), hop, "OK" if ok else "FAIL"))
            if not ok:
                failures.append("dispatcher triple/route bad: %s" % a)
        else:
            failures.append("dispatcher ack missing for %s" % mid)
    finally:
        disp.terminate()
        try:
            disp_out = disp.communicate(timeout=10)[0]
        except subprocess.TimeoutExpired:
            disp.kill()
            disp_out = ""
    for ln in (disp_out or "").strip().splitlines():
        if ln.startswith("DISPATCH "):
            log("dispatch: " + ln)

    # ---- part D: watcher extension ----
    r = run(["bash", "-n", str(WATCH / "watch.sh")])
    if r.returncode != 0:
        failures.append("watch.sh syntax check failed")
        log("PART-D watch.sh syntax FAIL")
    else:
        log("PART-D watch.sh syntax OK")
        wmid = "W-SELFTEST-D1"
        (INBOX / LANE).mkdir(parents=True, exist_ok=True)
        (INBOX / LANE / (wmid + ".json")).write_text(json.dumps(
            {"id": wmid, "from": "selftest", "to": LANE, "subject": "d",
             "body": "d", "sent_ts": time.time()}) + "\n")
        ddrop = DROPS / "SELFTEST-D1.md"
        ddrop.write_text("# selftest watcher drop\n")
        try:
            w = subprocess.Popen(["bash", str(WATCH / "watch.sh")],
                                 stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                                 text=True)
            time.sleep(6)
            w.terminate()
            try:
                wout = w.communicate(timeout=10)[0]
            except subprocess.TimeoutExpired:
                w.kill()
                wout = ""
        finally:
            try:
                (INBOX / LANE / (wmid + ".json")).unlink()
            except OSError:
                pass
            try:
                ddrop.unlink()
            except OSError:
                pass
        has_comms = ("COMMS-NEW" in wout and LANE in wout)
        has_drop = "MAILBOX-DROP" in wout and "SELFTEST-D1" in wout
        log("PART-D COMMS-NEW %s / MAILBOX-DROP %s" %
            ("OK" if has_comms else "FAIL", "OK" if has_drop else "FAIL"))
        for ln in wout.strip().splitlines():
            if "COMMS-NEW" in ln or "MAILBOX-DROP" in ln:
                log("watch: " + ln)
        if not has_comms:
            failures.append("watch.sh emitted no COMMS-NEW for planted msg")
        if not has_drop:
            failures.append("watch.sh emitted no MAILBOX-DROP for planted drop")

    cleanup()
    verdict = "PASS" if not failures else "FAIL"
    log("SELFTEST-%s failures=%d" % (verdict, len(failures)))
    for f in failures:
        log("FAILURE: " + f)
    LOG.write_text("\n".join(lines) + "\n")
    return 0 if not failures else 1


if __name__ == "__main__":
    sys.exit(main())
