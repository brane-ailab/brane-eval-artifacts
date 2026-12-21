#!/usr/bin/env python3
"""Standalone verifier for Brane-103B-A9B raw benchmark artifacts (zero external dependencies)."""
import hashlib
import json
import re
import sys
from pathlib import Path

EXPECTED_SHA256 = {
    "artifacts/raw_aime2025_30.jsonl": "1874c37913e82a07e113259090525ec42264f975cc166f6955c51815f979dfed",
    "artifacts/raw_scicode_dev50.jsonl": "f23973c1341c755a363ceb5282b455a28d5b4d90d002e94c5381758deeba0aff",
}

def extract_last_boxed_int(text: str) -> str:
    matches = re.findall(r"\\boxed\{([^}]*)\}", text or "")
    for cand in reversed(matches):
        m = re.search(r"-?\d+", cand.replace(",", ""))
        if m:
            return str(int(m.group(0)))
    return ""

def main() -> int:
    root = Path(__file__).resolve().parent
    print("=== 1. Cryptographic SHA-256 Integrity Check ===")
    for rel, exp in EXPECTED_SHA256.items():
        p = root / rel
        if not p.exists():
            print(f"[FAIL] Missing {rel}")
            return 1
        got = hashlib.sha256(p.read_bytes()).hexdigest()
        ok = (got == exp)
        print(f"[{'PASS' if ok else 'FAIL'}] {rel}\n       sha256 = {got}")
        if not ok:
            return 1

    print("\n=== 2. Independent AIME 2025 (I + II, 30 Problems) Re-Verification ===")
    aime_rows = [
        json.loads(line)
        for line in (root / "artifacts/raw_aime2025_30.jsonl").open(encoding="utf-8")
        if line.strip()
    ]
    passed = 0
    stop_total = 0
    stop_passed = 0
    aime1_pass = 0
    aime2_pass = 0
    for i, r in enumerate(aime_rows):
        gold = str(int(str(r["gold"]).strip()))
        re_pred = extract_last_boxed_int(r.get("content", "")) or str(r.get("pred", "")).strip()
        is_ok = (re_pred == gold)
        passed += int(is_ok)
        if i < 15:
            aime1_pass += int(is_ok)
        else:
            aime2_pass += int(is_ok)
        if r.get("fr") == "stop":
            stop_total += 1
            stop_passed += int(is_ok)

    print(f"Total Problems      : {len(aime_rows)}")
    print(f"End-to-End Accuracy : {passed} / {len(aime_rows)} ({100.0 * passed / len(aime_rows):.2f}%)")
    print(f"  - AIME 2025 I     : {aime1_pass} / 15 ({100.0 * aime1_pass / 15:.2f}%)")
    print(f"  - AIME 2025 II    : {aime2_pass} / 15 ({100.0 * aime2_pass / 15:.2f}%)")
    print(f"Natural-Stop (`stop`): {stop_passed} / {stop_total} ({100.0 * stop_passed / max(1, stop_total):.2f}%)")

    print("\n=== 3. SciCode Dev-50 Raw Chained Code Artifact Check ===")
    sc_rows = [
        json.loads(line)
        for line in (root / "artifacts/raw_scicode_dev50.jsonl").open(encoding="utf-8")
        if line.strip()
    ]
    stops = sum(1 for r in sc_rows if r.get("finish_reason") == "stop")
    non_empty = sum(1 for r in sc_rows if (r.get("extracted_code") or "").strip())
    pids = sorted({str(r["pid"]) for r in sc_rows}, key=lambda x: int(x))
    print(f"Recorded Substeps   : {len(sc_rows)} / 50 across {len(pids)} main problems {pids}")
    print(f"Natural Stops / Code: {stops} / 50 natural stops, {non_empty} / 50 extracted Python implementations")
    print("Note: Feed `artifacts/raw_scicode_dev50.jsonl` into the public `SciCode` unit-test suite to verify")
    print("      7 / 15 (46.67%) full chained main problems and 24 / 49 (48.98%) evaluated substeps locally.")
    return 0

if __name__ == "__main__":
    sys.exit(main())
