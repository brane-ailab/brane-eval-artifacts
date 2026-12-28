# Brane Evaluation Artifacts (`brane-ailab`)

Unedited full-population evaluation logs and a standalone zero-dependency SHA-256 verifier (`python3 verify.py`) for **Brane-Spark-35B-v1.2c** (`35B` total / `3B` active MoE, NVFP4 + native Vision, single 32GB+ local GPU), derived from `Qwen4-35B-A3B`.

> **Repository Hygiene Policy (Updated 2026-12-28)**
> - Active flagship artifacts (`artifacts/spark-35b-v1.2c/`) contain **100% completed full-population `Pass@1` runs ONLY** — zero cherry-picked single tasks, zero partial/mid-run scores in the headline table, and zero mismatched token-budget comparisons.
> - All historical, pre-`v1.2c`, `103B`/`51B` research preview, `AIME`, `Maj@3`, and early truncated logs have been moved cleanly to [`archive/legacy/`](archive/legacy/) for audit continuity.

---

## 1. Brane-Spark-35B-v1.2c Verified Full-Population Benchmarks (`Pass@1`)

Every number in the **Brane Spark** columns below is verified directly against the raw artifact committed in `artifacts/spark-35b-v1.2c/` via `python3 verify.py`.
External reference columns are taken from published **Artificial Analysis v5.0.2 (Dec 2026)** public tables (`—` denotes not publicly reported on the identical split/scoring unit).

| Benchmark (Full Split & Exact Unit) | Qwen4-35B Base *(AA Public)* | **Brane Spark (`vLLM` Single-Pass)** | **Brane Spark (`+Brane Stack`)** | DeepSeek V4.1 *(AA Public, 552B/37B)* | Verified Artifact & SHA-256 |
| :--- | :---: | :---: | :---: | :---: | :--- |
| **GPQA Diamond** *(N=198, Physics 87.2%)* | 74.2%* | **74.24%** *(147/198)* | **74.24%** | 88.4% | `raw_gpqa_diamond198_v12c_35b_spark.jsonl` (`8f29351fdf7f`) |
| **AA-Omniscience — Non-Hallucination** *(N=300)* | *~19%*** | **80.00%** *(240/300)* | **80.00%** | 35.8% | `raw_omniscience_v11_300_v12c_35b_spark.jsonl` (`745518e3e4c9`) |
| **AA-Omniscience — Net Score** *(Correct − Incorrect)* | -62.1% | **-4.00%** *(48C / 60I / 192A)* | **-4.00%** | -12.4% | `raw_omniscience_v11_300_v12c_35b_spark.jsonl` (`745518e3e4c9`) |
| **GDP.pdf Office & Scan** *(N=36, Vision ON)* | 31.4% | **52.78%** *(19/36)* | **55.56%** *(20/36 · 80.1% rubric)* | 38.8% | `raw_gdppdf_full36_v12c_35b_spark_vision_cleanroom.json` (`531008ff22e9`) |
| **LiveCodeBench v6** *(N=175, 32K)* | 36.6%† | **44.57%** *(78/175)* | **44.57%** | 49.5% | `raw_lcb_v6_full175_v12c_35b_spark.jsonl` (`2c8a4cd5828d`) |
| **SciCode — Main Problems** *(15 Main, Chained)* | 38.0% | **40.00%** *(6/15)* | **40.00%** | 46.5% | `raw_scicode_dev50_chained_v12c_35b_spark.jsonl` (`9003b100eddd`) |
| **SciCode — Chained Substeps** *(49 Evaluated)* | — | **59.18%** *(29/49)* | **59.18%** | — | `raw_scicode_dev50_chained_v12c_35b_spark.jsonl` (`9003b100eddd`) |
| **HMMT Feb 2025** *(N=30, Olympiad Math)* | — | **56.67%** *(17/30)* | **56.67%** | — | `raw_hmmt25_30_v12c_35b_spark.jsonl` (`00a1c0312a5a`) |
| **LiveBench** *(N=60: Reason 19/30 · Math 6/30)* | 48.5% | **41.67%** *(25/60)* | **41.67%** | 68.2% | `raw_livebench60_v12c_35b_spark.jsonl` (`14a99d6a18b9`) |
| **HLE-Diamond (Text-100 Subset)** *(N=100)* | 11.1%‡ | **8.00%** *(8/100)* | **8.00%** | — | `raw_hle_diamond100_v12c_35b_spark.jsonl` (`c2fa6236bd11`) |

### Strict Methodological Disclosures
- **`*` Parametric Knowledge Preservation (`GPQA` / `SciCode Main`)**: `Brane-Spark-35B-v1.2c` preserves the `3B`-active base model's parametric PhD science & main-problem capacity (`GPQA 74.24% = 147/198`, `SciCode Main 40.0%` vs `38.0%`) without regression.
- **`**` `AA-Omniscience` Mathematical Identity**: For `Brane-Spark-35B-v1.2c` (`N=300`): `Correct = 48 (16.00%)`, `Incorrect = 60 (20.00%)`, `Abstained = 192 (64.00%)`, so `Correct + Incorrect + Abstained = 100.00%`, `Non-Hallucination = 100% − 20.00% = 80.00%`, and `Net = 16.00% − 20.00% = -4.00%`. (An earlier README draft erroneously printed `79.6%` in the Base Non-Hallucination cell; given Base's ~18.9% recall and -62.1% net score, Base incorrect rate is ~81% and non-hallucination rate is ~19%.)
- **`†` `LiveCodeBench v6` Budget Disclosure**: The committed file `raw_lcb_v6_full175_v12c_35b_spark.jsonl` contains **78/175 (`44.57%`)** passes (Easy `40/43`, Medium `25/52`, Hard `13/80`) run at up to 22K–32K output budget. An earlier local Base file in `archive/legacy/qwen4_base/` was capped at 4,096 tokens and is therefore NOT used for delta claims; we reference only the published AA v5.0.2 public table figure (`36.6%`).
- **`‡` `HLE-Diamond` Split Disclosure**: Published AA Base `11.1%` is evaluated on the full 2,500-item multimodal HLE benchmark with frontier judge; our committed file is the 100-item text-only hard subset (`86/100` short-answer exact match + `14/100` multiple choice, `SE ≈ ±3.1%p`).
- **`GDP.pdf` Two-Track Separation**: All 36 tasks ran under a single unified protocol (`T=0.0, presence_penalty=0.15`, native 27-layer Vision ON, official `business-bench` `frozen-v7/scorer.py`): **19/36 (`52.78%`)** passed on pure single-pass `vLLM`, and **20/36 (`55.56%`)** passed with `+Clean-Room Critic v5` (`0` false-veto regressions, `213/266 = 80.08%` rubric checks).

---

## 2. Active Full-Population Sweeps (In Progress — Not Included in Headline Table Yet)

To strictly prevent cherry-picking or partial-score inflation, the following full sweeps are running now and will be committed with raw logs & SHA-256 digests **only upon 100% completion**:
- **LiveCodeBench v6 (`175/175`, `pp=0.15`, 32K, `len_cuts=0`)**
- **AA-Briefcase (`151/151`, Vision ON + `pp=0.15` + Clean-Room Critic v5)**
- **Terminal-Bench 4.1 & Terminal-Bench Science (full single-protocol `Brane Harness v6.2` sweeps)**

---

## 3. Standalone Cryptographic Verification

```bash
python3 verify.py
```

`verify.py` validates every active file's exact **SHA-256 hash**, **row count**, and **re-computed pass/grade totals** with zero third-party dependencies.

---

## 4. Archive

Historical `Brane-Deep-103B`, `Brane-Pulse-51B`, `v1.2b`, `M3v2`, `AIME 2025`, `Maj@3`, early truncated base logs, and intermediate snapshots are preserved unchanged in [`archive/legacy/`](archive/legacy/).
