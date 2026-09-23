#!/usr/bin/env python3
"""corpus_adapter — manifest load/verify/iterate; battery-ingest bridge.

Encode-side inputs (kind=enc) regenerate deterministically from
gen_corpus (no bulk storage). Decode-side vectors (kind=dec) load from
adv/*.bin. Battery lane integration (no framework edit needed):

    import corpus_adapter as ca
    man = ca.load_manifest()
    for iid, data in ca.iter_seed(man, seed=0):   # yields (input_id, bytes)
        ...battery.run_cell(oracle, port, sel, iid, data)...

Or monkeypatch scaffold corpus: battery.corpus_for_seed =
    lambda seed, tier: ca.iter_seed(man, seed).
"""

import hashlib
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import gen_corpus as gc

MANIFEST = os.path.join(HERE, "manifest.json")


def load_manifest(path=MANIFEST):
    with open(path) as f:
        return json.load(f)


def regen(rec):
    """Regenerate one kind=enc input from its manifest record."""
    assert rec["kind"] == "enc"
    return gc.gen_input(rec["seed"], rec["size"], rec["family"], rec["k"])


def load_adv(rec, here=HERE):
    assert rec["kind"] == "dec"
    with open(os.path.join(here, rec["file"]), "rb") as f:
        return f.read()


def iter_seed(man, seed):
    """Yield (input_id, bytes) for one seed's encode-side inputs, in order."""
    for rec in man["inputs"]:
        if rec["seed"] == seed:
            yield rec["id"], regen(rec)


def iter_adv(man, here=HERE):
    for rec in man["adversarial"]:
        yield rec["id"], load_adv(rec, here)


def verify(man, here=HERE):
    """Regenerate everything, compare shas. Returns (ok, errors, stats)."""
    errors = []
    n_enc = n_adv = b_enc = b_adv = 0
    seen = set()
    for rec in man["inputs"]:
        if rec["id"] in seen:
            errors.append(f"dup id {rec['id']}")
        seen.add(rec["id"])
        data = regen(rec)
        n_enc += 1
        b_enc += len(data)
        if len(data) != rec["bytes"]:
            errors.append(f"{rec['id']}: len {len(data)} != {rec['bytes']}")
        if hashlib.sha256(data).hexdigest() != rec["sha256"]:
            errors.append(f"{rec['id']}: sha mismatch")
    # per-seed aggregates (manifest/plan order, same as generator)
    for ps in man["per_seed"]:
        h = hashlib.sha256()
        sb = 0
        for rec in man["inputs"]:
            if rec["seed"] != ps["seed"]:
                continue
            h.update(bytes.fromhex(rec["sha256"]))
            sb += rec["bytes"]
        if h.hexdigest() != ps["sha256"] or sb != ps["bytes"]:
            errors.append(f"seed {ps['seed']}: aggregate mismatch")
    for rec in man["adversarial"]:
        if rec["id"] in seen:
            errors.append(f"dup id {rec['id']}")
        seen.add(rec["id"])
        data = load_adv(rec, here)
        n_adv += 1
        b_adv += len(data)
        if len(data) != rec["bytes"]:
            errors.append(f"{rec['id']}: len {len(data)} != {rec['bytes']}")
        if hashlib.sha256(data).hexdigest() != rec["sha256"]:
            errors.append(f"{rec['id']}: sha mismatch")
    c = man["counts"]
    if c["enc_inputs"] != n_enc or c["enc_bytes"] != b_enc:
        errors.append("enc totals mismatch")
    if c["adv_inputs"] != n_adv or c["adv_bytes"] != b_adv:
        errors.append("adv totals mismatch")
    stats = {"enc": n_enc, "enc_bytes": b_enc, "adv": n_adv,
             "adv_bytes": b_adv}
    return (len(errors) == 0, errors, stats)
