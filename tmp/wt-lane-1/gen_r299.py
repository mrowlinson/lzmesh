#!/usr/bin/env python3
"""lane-1: generate REFRESH299-NOTES.md from R298-FULL-380L (carry+1). Run from anywhere."""
import re, sys

ROOT = "/Users/mrowlinson/Projects/LZMESH-cleanroom"
TRI = ROOT + "/tmp/triage"
R298 = TRI + "/REFRESH298-NOTES.md"
OUT = ROOT + "/tmp/wt-lane-1/REFRESH299-NOTES.md"
EM = "\u2014"
ARR = "\u2192"

ONES_ORD = {1:'first',2:'second',3:'third',4:'fourth',5:'fifth',6:'sixth',7:'seventh',
 8:'eighth',9:'ninth',10:'tenth',11:'eleventh',12:'twelfth',13:'thirteenth',14:'fourteenth',
 15:'fifteenth',16:'sixteenth',17:'seventeenth',18:'eighteenth',19:'nineteenth',20:'twentieth',
 30:'thirtieth',40:'fortieth',50:'fiftieth',60:'sixtieth',70:'seventieth',80:'eightieth',90:'ninetieth'}
TENS = {20:'twenty',30:'thirty',40:'forty',50:'fifty',60:'sixty',70:'seventy',80:'eighty',90:'ninety'}
def words_ord(n):
    if n in ONES_ORD: return ONES_ORD[n]
    if n < 100: return TENS[n//10*10]+'-'+ONES_ORD[n%10]
    if n == 100: return 'one-hundredth'
    return 'one-hundred-'+words_ord(n-100)
def num_ord(n):
    if 10 <= n % 100 <= 20: s = 'th'
    else: s = {1:'st',2:'nd',3:'rd'}.get(n % 10, 'th')
    return f"{n}{s}"
SPELL_BUMP = {words_ord(n): words_ord(n+1) for n in range(1, 132)}

def bump_h(m): return "STAGED-UNSAT-" + num_ord(int(m.group(1))+1)
def bump_rc(m): return num_ord(int(m.group(1))+1) + "-round-carry"
def bump_bo(m): return "body-or-" + num_ord(int(m.group(1))+1) + "-carry"
def bump_r(m): return num_ord(int(m.group(1))+1) + "-round"
def must_sub(pat, rep, text, expect=1, tag=""):
    out, n = re.subn(pat, rep, text)
    assert n == expect, f"REPLACE-FAIL {tag}: fired {n}x want {expect}x :: {pat[:70]}"
    return out

src = open(R298).read().split("\n")
assert len(src) == 381 and src[-1] == "", f"R298 shape changed: {len(src)} lines"
body = src[:-1]  # 380 content lines
assert body[26] == "## STAGES carry+1 (R298 1..115)", body[26]
assert body[369].startswith("## STAGE-115"), body[369]
assert body[372] == "## Split + queues + posture", body[372]
assert body[377] == "## Gaps (ride next, never retro-fold)", body[377]

# ---- carried STAGE-1..114 (R298 lines 28..369 = idx 27..368) ----
carried = body[27:369]
assert carried[0].startswith("## STAGE-1 ") and carried[-1] == "", "carry range off"
new_carried = []
for ln in carried:
    if not ln.strip():
        new_carried.append(ln); continue
    o = ln
    o = o.replace("body-landed-R297-adopt", "ZZZ-PROTECT-BODY-R297-ZZZ")
    o = o.replace("R297-adopt", "R298-adopt")
    o = o.replace("ZZZ-PROTECT-BODY-R297-ZZZ", "body-landed-R297-adopt")
    o = o.replace("SATISFIES-R297-", "SATISFIES-R298-")
    o = o.replace("via-R297-gaps-carry", "via-R298-gaps-carry")
    o = re.sub(r"STAGED-UNSAT-(\d+)(?:st|nd|rd|th)\b(?!-round)", bump_h, o)
    o = re.sub(r"(\d+)(?:st|nd|rd|th)-round-carry", bump_rc, o)
    o = re.sub(r"body-or-(\d+)(?:st|nd|rd|th)-carry", bump_bo, o)
    def bump_spell(m):
        w = m.group(1)
        assert w in SPELL_BUMP, f"unknown spelled ordinal: {w}"
        return "; " + SPELL_BUMP[w] + "-stage" + m.group(2)
    o = re.sub(r"; ([a-z-]+)-stage(-never-pre-staged-per-R89|-per-R89)", bump_spell, o)
    new_carried.append(o)
# residual checks on carried block
joined = "\n".join(new_carried)
assert "via-R297" not in joined and "SATISFIES-R297" not in joined, "R297 residue"
r297_left = [l for l in new_carried if "R297" in l]
assert len(r297_left) == 1 and "STAGE-114" in new_carried[new_carried.index(r297_left[0])-1], r297_left
assert new_carried[0] == f"## STAGE-1 {EM} A182-STAGED-UNSAT-132nd", new_carried[0]
assert "one-hundred-thirty-second-stage-never-pre-staged-per-R89" in new_carried[1]
assert new_carried[3] == f"## STAGE-2 {EM} P120-STAGED-UNSAT-132nd", new_carried[3]
assert "one-hundred-thirty-first-stage-per-R89" in new_carried[4], new_carried[4]

# ---- new header/ADOPT ----
head = [
 f"# REFRESH299-NOTES {EM} R299 FULL (carry+1 from R298-FULL-380L)",
 "Repo: /Users/mrowlinson/Projects/LZMESH-cleanroom/",
 "Prev: tmp/triage/REFRESH298-NOTES.md FULL 380L split 0+115",
 "This: R299 FULL split 0+116 (STAGE-1..116)",
 "State: R298 FULL; mailbox L5310 R167-latest zero-new; V217 HOLD 11/21 0 flips (V218-landed-owed-next-never-pre-cited queue-depth-ONLY)",
 "",
 "## Reads",
 "- tmp/triage/REFRESH298-NOTES.md FULL (windowed "+chr(8804)+"40L, via-adopt, never verbatim giant tails)",
 f"- tmp/audit/AUDIT-R295.md {EM} A295-body check: present-FULL {ARR} 1st-NEW scope-CONFIRMED-R299; absent {ARR} owed-never-pre-staged-per-R89 + AUDIT-R382 latest-check + AUDIT-R383 ABSENT-check (ahead-lane-skew-never-pre-staged-per-R89-race-never-fault)",
 "- tmp/verdict/VERDICT-R217.md (V217-cited-+1-in-order; V218-landed-owed-next-never-pre-cited; queue-depth-ONLY)",
 "- MAILBOX.md tail window only (ends L5310 R167-latest zero-new)",
 "",
 "## ADOPT (wholesale from R298-FULL-380L)",
 "- Adopt: 0+115 = A182/P120/R133 131st + chain + A294 1st-NEW-scope-CONFIRMED-R298",
 "- Carry: +1 "+ARR+" 0+116 for R299 (no pre-grade, never-fault-a-race)",
 "- Tails: carried via-adopt, never quoted verbatim, never re-read giant single-line tails",
 "- A295 scope: TBD via AUDIT-R295 body check (present-FULL "+ARR+" 1st-NEW scope-CONFIRMED-R299; absent "+ARR+" owed-never-pre-staged-per-R89)",
 "- Verdict: V217 HOLD 11/21 0 flips CITED (+1-in-order; V218-landed-owed-next-never-pre-cited; queue-depth-ONLY check)",
 "- Mailbox: zero-new carry unless tail shows >L5310 / >R167",
 "- Confirmed: A295-body-PRESENT-FULL-30L "+ARR+" 1st-NEW-scope-CONFIRMED-R299; V217-HOLD-11/21-0-flips-CITED-366L-first-hand-L1 (V218-landed-376L-owed-next-never-pre-cited-race-never-fault-never-pre-grade); mailbox-ends-L5310-R167-latest-zero-new; A382-latest-115L-mtime-09:53:04-size-15525-ahead-lane-skew-never-pre-staged-per-R89 (A382-L1/L4/L8-cites-R298-ABSENT-2nd-observation-owed-next + R297-FULL-0+114-latest-complete-377L-mtime-09:47:17-size-54081-UNCHANGED-carries-2nd-round-CONVERGES-A381-record-never-a-flip-never-fault-the-race + R296-and-older-via-record-outside-window-never-re-opened-CONVERGES-never-a-flip + R298-ABSENT-2nd-observation-THERE-closed-by-R298-FULL-380L-HERE-never-a-flip-never-fault-the-race; R298-inside-A382-R297-R298-window-ABSENT-2nd-observation-never-graded-THERE-R298-FULL-flushed-HERE-race-never-fault); A381-PRESENT-115L-wc-only-never-graded-HERE (superseded-by-A382-latest-never-a-flip-never-fault-the-race); A383-ABSENT-race-never-fault-never-pre-grade",
 "- Parent: R298-FULL-380L (split 0+115) "+ARR+" R299 split 0+116",
 "- Window: "+chr(8804)+"40L reads; giant single-line tails via-adopt, never verbatim",
 "- Rules: adopt-wholesale + carry-+1 + never-pre-grade + never-fault-a-race",
 "- Date: 2026-09-18; mode: MAX effort, terse fragments",
 "- Status: FULL "+EM+" STAGE-1..116 + Split+Gaps flushed, no marker",
 "",
 "## STAGES carry+1 (R299 1..116)",
]
assert body[0].startswith("# REFRESH298-NOTES"), "R298 head moved"

# ---- new STAGE-115 (A294 2nd template) + STAGE-116 (A295 1st-NEW) ----
st115 = [
 f"## STAGE-115 {EM} A294-STAGED-UNSAT-2nd-scope-only",
 "A294 = STAGED-UNSAT-2nd-round-carry-OPEN-scope-only via-R298-adopt (body-landed-R298-adopt-never-re-opened-never-re-grade) + SATISFIES-R298-A294-owed (body-or-2nd-carry) + scope-CONFIRMED-R298-carry-never-graded-via-R298-adopt; second-stage-never-pre-staged-per-R89. A294-ungraded-HERE. Grade owed next-audit/verdict; record-check-owed-next-audit-via-R298-gaps-carry (THERE-never-graded-HERE).",
 "",
]
st116 = [
 f"## STAGE-116 {EM} A295-STAGED-UNSAT-1st-NEW-scope-only",
 "A295 = body-PRESENT-HERE-first-hand (AUDIT-R295.md 30L DIRECT-FULL; verdict-letter-L7-first-hand-A294-SOUND-A293-only-2-carried-0-new-0-forks-split-0+39-HOLDS) + STAGED-UNSAT-1st-NEW-scope-only-OPEN + SATISFIES-R298-next-owed-NEW (A295-body-LANDED-first-hand-30L-first-stage-never-pre-staged-per-R89; A295-owed-next-at-R298-never-pre-staged) + scope-CONFIRMED-R299-via-header-never-graded (R259-scope-owed-next-carry-via-A295-gaps-L29-first-hand-never-pre-staged-per-R89 + R259-0+76-split-owed-at-flush-never-pre-grade-carry-via-A295-gaps-L29-first-hand + R259-FULL-owed-next-PRESENT-HERE-238L-wc-only-never-graded-HERE-race-carry-via-A295-gaps-L29-first-hand-never-pre-grade-never-fault-the-race + R258-FULL-242L-LANDED-carries-via-A295-L1/L3-first-hand-THERE-never-re-opened-HERE-CONFIRMS-A294-owed-scope-never-a-flip-via-A295-L7-first-hand + R257-FULL-239L-LANDED-carries-via-A295-L5-record-adopt-THERE-never-re-opened-HERE + R256-side-via-A295-record-adopt-THERE-never-re-opened-HERE + mailbox-ends-L5310-R167-latest-zero-new-NO-R168-via-A295-L12-first-hand + VERIFY-1-CONFIRMED-A294-L7-exact-via-A295-L10/L11-first-hand-never-verbatim + FAULT-1/FAULT-2-CARRIED-0-NEW-NIT-RE-EXAM-HOLDS-via-A295-L15-L18-first-hand-never-verbatim + Q76-FULL-LANDED-first-hand-via-A295-L1/L3/L20-L21-never-verbatim-never-pre-grade-never-fault-the-race (Q76-SATISFIED-CLOSED-1+42-clean-sweep-1569/3138-exact-0-OPEN-ALL-NO-AFFECT-fold-nothing-carry-relevance-only-followups-ride-Q77)); first-stage-never-pre-staged-per-R89. A295-ungraded-HERE. Grade + record-check owed next-audit/verdict (A295-record-check-owed-next-audit-via-A295-gaps-L29-first-hand; A294-record-check-SATISFIED-verdict-only-carry-via-A295-L30-first-hand; never-graded-HERE).",
 "",
]

# ---- split block from R298 L373-377 ----
split_hdr = "## Split + queues + posture"
sp = body[373]
sp = must_sub(r"(\d+)(?:st|nd|rd|th)-round", bump_r, sp, expect=112, tag="split-ordinals")
sp = must_sub(r"Split 0\+115 \(zero closed HERE, 115 staged-unsat", "Split 0+116 (zero closed HERE, 116 staged-unsat", sp, tag="split-head")
sp = must_sub(r"114-carried-each-\+1 \+ 1-new-A294-1st-scope-CONFIRMED-R298 \+ 0-closed = 0\+115",
               "115-carried-each-+1 + 1-new-A295-1st-scope-CONFIRMED-R299 + 0-closed = 0+116", sp, tag="split-arith")
sp = must_sub(r"R128\.\.R298 precedent chain "+EM+" extends precedent-by-R298",
               "R128..R299 precedent chain "+EM+" extends precedent-by-R299", sp, tag="split-precedent")
sp = must_sub(r"One-hundred-thirty-first all-staged refresh HERE",
               "One-hundred-thirty-second all-staged refresh HERE", sp, tag="split-refresh")
sp = must_sub(r"A294 1st-NEW-scope-only\b",
               "A294 2nd-round scope-only + A295 1st-NEW-scope-only", sp, tag="split-newtail")
assert "A294 1st-NEW" not in sp and "0+116" in sp and "A295 1st-NEW-scope-only" in sp

q = body[374]
qhead, sep, _ = q.partition("V216 11/21-HOLD")
assert sep, "queue V216 sentence not found"
v217 = ("V217 11/21-HOLD-0-flips converges queue-depth-ONLY-first-hand-L1 (V216-adopted-THERE + "
 "mailbox-0-row-ends-L5310-R167-latest-converges-no-fork + R290-FULL-1ST-356L-latest-THERE-superseded-by-R298-FULL-380L-HERE-never-a-flip + "
 "R291-ABSENT-1ST-THERE-closed-by-R291-FULL-359L-HERE-never-a-flip-never-fault-the-race + "
 "R292/R293/R294/R295/R296/R297/R298-postdate-V217-unread-THERE-closed-by-FULLs-HERE-never-a-flip-never-fault-the-race + "
 "R299-postdates-V217-unread-THERE-closed-by-FULL-HERE-never-a-flip-never-fault-the-race; lanes-disjunct-no-split-impact-no-fork; "
 "V217-THERE-side-records-never-graded-HERE-queue-depth-ONLY-wall; V218-landed-376L-owed-next-never-pre-cited-race-never-fault-never-pre-grade; "
 "A295-body-LANDED-FIRST-HAND-30L-scope-CONFIRMED-R299-never-a-flip-never-fault-the-race).")
queue = qhead + v217
r167 = must_sub(r"Sibling-R298-PARTIAL", "Sibling-R299-PARTIAL", body[375], tag="r167-sib")
assert body[376] == "", "split block blank moved"
split_block = [split_hdr, sp, queue, r167, ""]

# ---- gaps block: transform R298 L379, hand-finish L380 ----
g = body[378]
G = [
 ("A295-body-or-1st-owed-next-R299 (scope-CONFIRMED-at-staging-via-A295-header",
  "A296-body-or-1st-owed-next-R300 (scope-CONFIRMED-at-staging-via-A296-header"),
 ("A294-1st-NEW-STAGED-HERE-carry (body-PRESENT-first-hand-30L-scope-CONFIRMED-R298-never-a-flip)",
  "A295-1st-NEW-STAGED-HERE-carry (body-PRESENT-first-hand-30L-scope-CONFIRMED-R299-never-a-flip)"),
 ("A294-record-check-owed-next-audit-via-A294-gaps-L29-first-hand",
  "A295-record-check-owed-next-audit-via-A295-gaps-L29-first-hand"),
 ("A293-full-cycle-verify-owed-next (R260/R261-legs-if-intaked + R262-intake-at-flush-via-A294-gaps-L29-first-hand)",
  "A294-full-cycle-verify-owed-next (R261/R262-legs-if-intaked + R263-intake-at-flush-via-A295-gaps-L29-first-hand)"),
 ("A293-record-check-SATISFIED-verdict-only-carry-via-A294-L30-first-hand",
  "A294-record-check-SATISFIED-verdict-only-carry-via-A295-L30-first-hand"),
 ("R297-oweds-SATISFIED-HERE-carry (114-carried-each-+1 + A294-owed-next-at-R297-now-1st-NEW-first-hand-30L-scope-CONFIRMED-R298-never-a-flip)",
  "R298-oweds-SATISFIED-HERE-carry (115-carried-each-+1 + A295-owed-next-at-R298-now-1st-NEW-first-hand-30L-scope-CONFIRMED-R299-never-a-flip)"),
 ("Q76-grade-owed-next-carry-via-A294-first-hand (file-ABSENT-THERE-ENOENT-race-never-fault-body-avail-IMPOSSIBLE-never-pre-grade; relevance-only-at-flush-never-substance; followups-ride-probe-lane)",
  "Q76-SATISFIED-CLOSED-carry-via-A295-first-hand (1+42-clean-sweep + 1569/3138-exact + 0-OPEN-ALL-NO-AFFECT-fold-nothing first-hand-THERE-never-re-opened-HERE; relevance-only-never-substance) + Q77-grade-owed-next-carry-via-A295-gaps-L29-first-hand (relevance-only-at-flush-never-substance; followups-ride-probe-lane)"),
 ("Q75-SATISFIED-CLOSED-carry-via-A294-record-adopt (1+40-clean-sweep + 3006-exact + ALL-NO-AFFECT-fold-nothing first-hand-THERE-never-re-opened-HERE; relevance-only-never-substance)",
  "Q75-SATISFIED-CLOSED-carry-via-A295-record-adopt (1+40-clean-sweep + majors-recur + ALL-NO-AFFECT-fold-nothing via-Q76-L738-record-THERE-never-re-opened-HERE; relevance-only-never-substance)"),
 ("Q76/Q75/Q74/Q73-followups", "Q77/Q76/Q75/Q74-followups"),
 ("R299-staging-rows-if-filed + R299-substance-grades-owed-verdict/probe-lanes",
  "R300-staging-rows-if-filed + R300-substance-grades-owed-verdict/probe-lanes"),
 ("V217-queue-depth-next-never-pre-cited (V216-HOLD-11/21-0-flips-CITED-confirmed-HERE; V217-landed-366L-owed-next-never-pre-cited-HERE)",
  "V218-queue-depth-next-never-pre-cited (V217-HOLD-11/21-0-flips-CITED-confirmed-HERE; V218-landed-376L-owed-next-never-pre-cited-HERE)"),
 ("A295..A381-owed-never-pre-staged-per-R89 (A381-latest-115L-ahead-lane-skew-race-never-fault; A382-ABSENT-race-never-fault-never-pre-grade)",
  "A296..A382-owed-never-pre-staged-per-R89 (A382-latest-115L-ahead-lane-skew-race-never-fault; A383-ABSENT-race-never-fault-never-pre-grade)"),
]
for old, new in G:
    assert g.count(old) == 1, f"gaps miss: {old[:60]}"
    g = g.replace(old, new)
g, n1 = re.subn(r"carry-via-A294-gaps-L29-first-hand", "carry-via-A295-gaps-L29-first-hand", g)
assert n1 == 5, f"gaps via-A294-gaps count {n1}"
g, n2 = re.subn(r"carry-via-A294-first-hand", "carry-via-A295-first-hand", g)
assert n2 == 1, f"gaps via-A294-first count {n2}"
g, n3 = re.subn(r"via-A294-record-adopt", "via-A295-record-adopt", g)
assert n3 == 7, f"gaps via-A294-record count {n3}"
g, n4 = re.subn(r"via-A293-record", "via-A294-record", g)
assert n4 == 5, f"gaps via-A293-record count {n4}"
for stale in ["R297", "V216", "V217-landed", "V217-queue-depth", "A293-full-cycle",
              "A381-latest", "A382-ABSENT", "Q76-grade-owed", "3006-exact", "R299-staging",
              "A295-body-or-1st-owed-next-R299", "A294-1st-NEW-STAGED-HERE"]:
    assert stale not in g, f"gaps stale: {stale}"

fin = body[379]
assert fin.startswith("A294-scope-SATISFIED"), fin[:40]
fin = fin.replace("A294", "A295").replace("R298", "R299").replace("STAGE-115", "STAGE-116")
assert fin.startswith("A295-scope-SATISFIED-first-stage-carry (R299-header + R299-ADOPT-A295-body-LANDED-30L + R299-STAGE-116; A295-record-check-owed-next-audit). Zero emission legs. No commits.")
gaps_block = ["## Gaps (ride next, never retro-fold)", g, fin]

out = head + new_carried + st115 + st116 + split_block + gaps_block
assert len(out) == 383, f"want 383L got {len(out)}"
text = "\n".join(out) + "\n"
# global gates
for k in range(1, 117):
    assert text.count(f"## STAGE-{k} ") == 1, f"STAGE-{k} count"
assert text.count("## STAGE-") == 116
for stale in ["SATISFIES-R297", "via-R297", "R298-oweds-SATISFIED-HERE-carry (114",
              "A294 1st-NEW-scope-only", "V216-HOLD-11/21-0-flips-CITED", "A382-ABSENT"]:
    assert stale not in text, f"global stale: {stale}"
assert text.endswith("Zero emission legs. No commits.\n")
open(OUT, "w").write(text)
print(f"WROTE {OUT} {len(out)}L {len(text)}B OK")
