#!/usr/bin/env python3
"""Append one receipt line to receipts.jsonl with a sha256 prev_hash chain.
Usage: receipt.py '<json-fields>'   (prev_hash, and file sha256s for inputs/outputs given as paths, are filled in)
Input JSON may set inputs/outputs as lists of paths (strings) or {path} objects; they are stored as {path, sha256}.
prev_hash = sha256 of the previous line's UTF-8 bytes without the trailing newline; null for the first line.
"""
import hashlib, json, os, sys

LEDGER = os.path.join(os.path.dirname(os.path.abspath(__file__)), "receipts.jsonl")

def sha_file(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()

def norm_files(items):
    out = []
    for it in items or []:
        p = it if isinstance(it, str) else it["path"]
        out.append({"path": p, "sha256": sha_file(p) if os.path.isfile(p) else None})
    return out

def main():
    rec = json.loads(sys.argv[1])
    rec["inputs"] = norm_files(rec.get("inputs"))
    rec["outputs"] = norm_files(rec.get("outputs"))
    prev = None
    if os.path.isfile(LEDGER) and os.path.getsize(LEDGER) > 0:
        with open(LEDGER, "rb") as f:
            lines = [ln.rstrip(b"\n") for ln in f if ln.strip()]
        if lines:
            prev = hashlib.sha256(lines[-1]).hexdigest()
    rec["prev_hash"] = prev
    line = json.dumps(rec, ensure_ascii=False, sort_keys=True)
    with open(LEDGER, "a", encoding="utf-8") as f:
        f.write(line + "\n")
    print(line)

if __name__ == "__main__":
    main()
