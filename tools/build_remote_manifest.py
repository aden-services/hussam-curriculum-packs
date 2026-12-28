#!/usr/bin/env python3
"""Validates remote curriculum packs and rebuilds manifest.json with SHA-256."""
import hashlib
import json
import os
import re
from datetime import datetime, timezone

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
META_DIR = os.path.join(ROOT, "meta")
SPARKLE_RE = re.compile(r"[\u2728\u2726\u2727\u2734\u2733\U0001f4ab\U0001fa84]")


def file_entry(rel_path: str):
    full = os.path.join(ROOT, rel_path.replace("/", os.sep))
    if not os.path.exists(full):
        return None
    raw = open(full, "rb").read()
    text = raw.decode("utf-8")
    if SPARKLE_RE.search(text):
        raise ValueError(f"Sparkle symbol found in {rel_path}")
    data = json.loads(text)
    if not data.get("words") or not data.get("letters"):
        raise ValueError(f"Pack {rel_path} missing words or letters")
    return {
        "path": rel_path,
        "sizeBytes": len(raw),
        "sha256": hashlib.sha256(raw).hexdigest(),
    }


def main():
    packs = []
    if os.path.isdir(META_DIR):
        for fn in sorted(os.listdir(META_DIR)):
            if not fn.endswith(".json"):
                continue
            spec = json.load(open(os.path.join(META_DIR, fn), encoding="utf-8"))
            code = spec["code"]
            rh = file_entry(f"read_helper/{code}.json")
            wh = file_entry(f"write_helper/{code}.json")
            if rh:
                spec["rh"] = rh
            if wh:
                spec["wh"] = wh
            if rh or wh:
                packs.append(spec)
    out = {
        "schemaVersion": 1,
        "updatedAt": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "packs": packs,
    }
    with open(os.path.join(ROOT, "manifest.json"), "w", encoding="utf-8") as f:
        json.dump(out, f, ensure_ascii=False, indent=2)
    print(f"Wrote manifest.json with {len(packs)} pack(s).")


if __name__ == "__main__":
    main()
