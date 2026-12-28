#!/usr/bin/env python3
"""Zero-dependency cryptographic & score verifier for Brane-Spark-35B-v1.2c active artifacts."""
import hashlib, json, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent

EXPECTED = [
  {
    "path": "artifacts/spark-35b-v1.2c/raw_business_bench_desk_doc36_v12c_35b_spark_vision_cleanroom.json",
    "sha256": "0cf16f3d299ffe8cec772eb497b01b43928dee8ca9bc0710737437310a3c8966",
    "rows": 36,
    "bytes": 25901
  },
  {
    "path": "artifacts/spark-35b-v1.2c/raw_business_bench_desk_ops151_v12c_35b_spark_vision_cleanroom.json",
    "sha256": "fb308f138351fb16e448f7785dddb50c8959c3066c2c338098b7c461d8016388",
    "rows": 151,
    "bytes": 67995
  },
  {
    "path": "artifacts/spark-35b-v1.2c/raw_gpqa_diamond198_v12c_35b_spark.jsonl",
    "sha256": "ffbc280b4963937b6dc682c74dc428cb0405dd616fc704d4d7ab28bf64613424",
    "rows": 198,
    "bytes": 33655
  },
  {
    "path": "artifacts/spark-35b-v1.2c/raw_hle_diamond100_v12c_35b_spark.jsonl",
    "sha256": "c5651c35f1defb079887940d69a5da07d9516be8327ed8ef0bdfba171d5dbc4b",
    "rows": 100,
    "bytes": 27722
  },
  {
    "path": "artifacts/spark-35b-v1.2c/raw_hmmt25_30_v12c_35b_spark.jsonl",
    "sha256": "4f535ed1b87efab43f3b91dcc96dcf366965d7281da1caaaab8678a3b5cea681",
    "rows": 30,
    "bytes": 5555
  },
  {
    "path": "artifacts/spark-35b-v1.2c/raw_lcb_v6_full175_v12c_35b_spark.jsonl",
    "sha256": "2c8a4cd5828de7944291980f1e0b8c9807cfbe4311299ae4fc7518c90133bd54",
    "rows": 175,
    "bytes": 210503
  },
  {
    "path": "artifacts/spark-35b-v1.2c/raw_livebench60_v12c_35b_spark.jsonl",
    "sha256": "eb30a8fa80a6a00c34aeace557daeefcc47c8677a1b1740f342c59ad4d7ed621",
    "rows": 60,
    "bytes": 5529374
  },
  {
    "path": "artifacts/spark-35b-v1.2c/raw_omniscience_v11_300_v12c_35b_spark.jsonl",
    "sha256": "745518e3e4c9f3e2b069248613b4afa53e973ec2fd67684e016890e1f8e6cac9",
    "rows": 300,
    "bytes": 72411
  },
  {
    "path": "artifacts/spark-35b-v1.2c/raw_scicode_dev50_chained_v12c_35b_spark.jsonl",
    "sha256": "9003b100eddd8221fe7f41a7a6b817f574ef75a2dc984220da5c49d90433d048",
    "rows": 50,
    "bytes": 56995
  }
]

def sha256_file(p: Path) -> str:
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for ch in iter(lambda: f.read(65536), b""):
            h.update(ch)
    return h.hexdigest()

def summarize(rel: str, p: Path) -> str:
    if p.suffix == ".json":
        d = json.loads(p.read_text(encoding="utf-8"))
        res = d.get("results", {})
        n = len(res)
        pre = sum(1 for v in res.values() if v.get("pre_passed"))
        post = sum(1 for v in res.values() if v.get("post_passed"))
        reg = sum(1 for v in res.values() if v.get("regressed"))
        cp = sum(v.get("post_checks", 0) for v in res.values())
        ct = sum(v.get("total_checks", 0) for v in res.values())
        return f"PRE={pre}/{n} ({100*pre/n:.2f}%) -> POST={post}/{n} ({100*post/n:.2f}%), rubric={cp}/{ct} ({100*cp/ct:.2f}%), regressions={reg}"
    rows = [json.loads(l) for l in p.read_text(encoding="utf-8").splitlines() if l.strip()]
    n = len(rows)
    if "gpqa" in rel or "lcb" in rel or "hmmt" in rel or "hle" in rel:
        ok = sum(1 for r in rows if r.get("ok"))
        return f"{ok}/{n} ({100*ok/n:.2f}%)"
    if "omniscience" in rel:
        cor = sum(1 for r in rows if r.get("grade") == "CORRECT")
        inc = sum(1 for r in rows if r.get("grade") == "INCORRECT")
        abs_ = sum(1 for r in rows if r.get("grade") == "NOT_ATTEMPTED")
        nh = 100.0 * (n - inc) / n
        net = 100.0 * (cor - inc) / n
        return f"correct={cor}/{n} ({100*cor/n:.1f}%), incorrect={inc}/{n} ({100*inc/n:.1f}%), abstain={abs_}/{n} ({100*abs_/n:.1f}%), non_halluc={nh:.1f}%, net={net:+.1f}%"
    if "scicode" in rel:
        pids = len(set(r.get("pid") for r in rows))
        return f"{n} chained substep rows across {pids} main problems (raw unedited code generations)"
    if "livebench" in rel:
        suites = {}
        for r in rows:
            s = r.get("suite", "?")
            suites[s] = suites.get(s, 0) + 1
        if all("ok" in r for r in rows):
            ok = sum(1 for r in rows if r.get("ok"))
            return f"{ok}/{n} ({100*ok/n:.2f}%) across {suites}"
        return f"{n} full rows ({suites}, raw unedited completions)"
    return f"{n} rows"

def main():
    fails = 0
    print(f"Verifying {len(EXPECTED)} active Brane-Spark-35B-v1.2c full-population artifacts...")
    for item in EXPECTED:
        p = ROOT / item["path"]
        if not p.exists():
            print(f"  [FAIL] MISSING: {item['path']}")
            fails += 1
            continue
        got_sha = sha256_file(p)
        if got_sha != item["sha256"]:
            print(f"  [FAIL] SHA256 MISMATCH: {item['path']} (got {got_sha[:12]}, exp {item['sha256'][:12]})")
            fails += 1
            continue
        if p.suffix == ".jsonl":
            n = sum(1 for l in p.read_text(encoding="utf-8").splitlines() if l.strip())
        else:
            n = len(json.loads(p.read_text(encoding="utf-8")).get("results", {}))
        if n != item["rows"]:
            print(f"  [FAIL] ROW COUNT MISMATCH: {item['path']} (got {n}, exp {item['rows']})")
            fails += 1
            continue
        print(f"  [PASS] {item['path']} | sha256={got_sha[:12]} | {summarize(item['path'], p)}")
    print(f"\nResult: {len(EXPECTED)-fails}/{len(EXPECTED)} PASS")
    sys.exit(1 if fails else 0)

if __name__ == "__main__":
    main()
