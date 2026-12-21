# Brane Single-Node Raw Evaluation Artifacts (`brane-ailab`)

Unedited raw model outputs and a zero-dependency standalone SHA-256 + answer verifier for **Brane-35B-A3B** (`35B` total / `3B` active sparse MoE, running on a single **32GB GPU**) and **Brane-103B-A9B** (`103B` total / `9B` active sparse MoE, running on a single **128GB unified-memory node**), both refined from **vanilla `Qwen4-35B-A3B`**.

## Scope & Honest Framing

- **What this repository proves:** Every metric below is backed by unedited, zero-oracle raw generation logs (`prompt`, full `<think>` reasoning trace where captured, extracted answer or Python code, token count, and latency) committed byte-for-byte with SHA-256 integrity checks.
- **Note on Artificial Analysis v5.1:** Official AA v5.1 composite scores include proprietary office and agentic suites (`AA-Briefcase`, `FrontierCode-AA`, etc.) that third parties cannot reproduce locally. Any composite index projections discussed alongside these benchmarks are local proxy estimates anchored to vanilla `Qwen4-35B-A3B` (`24` on AA v5.1) across reproducible public pillars—not official AA v5.1 leaderboard certifications.

## 1. Brane-103B-A9B (`103B` / `A9B`, Single 128GB Local Node)

> Note: **`AIME 2025` is excluded from active benchmark tracking** (legacy archive retained only for SHA-256 continuity).

| Benchmark | Protocol | Final Score | Key Breakdown | Raw Artifact & SHA-256 |
| :--- | :--- | :--- | :--- | :--- |
| **GPQA Diamond (0..50 slice)** | `Brane-103B-v3.1-CoreZH5`, zero-tool | **42 / 50 (84.00%)** | `0` context cuts (remaining `50..198` sharded on Spark 1·2 `v3.2`) | `artifacts/103b/raw_gpqa_diamond198_part0_50_v31.jsonl` (`e9c9df4f...de2ce6`) |
| **SciCode (Dev-50, `m8fix`)** | Zero-oracle chained AST | **7 / 15 (46.67%)** main | **24 / 49 (48.98%)** evaluated substeps (`24/44 = 54.5%` on matched 44-substep slice, `0` cuts) | `artifacts/raw_scicode_dev50.jsonl` (`f23973c1...a0aff`) |
| **SciCode (Dev-50, pre-`m8fix`)** | Unpatched `v2.2 bf16` control | **4 / 15 (26.67%)** main | `11 / 44 (25.0%)` on matched 44-substep slice (before `gdn_gated` kernel fix) | `artifacts/103b/raw_scicode_dev50_evo103b_v22_pre_m8fix.jsonl` (`e3bb50d4...e77abb`) |
| **LiveBench (60, unmerged `v2.2`)** | `v2.2 bf16+m8fix` control (no `CoreZH5`) | **24 / 60 (40.00%)** | Reasoning `17 / 30 (56.67%)`, Math `7 / 30 (23.33%)`, `0` cuts / `0` empty / `0` loops | `artifacts/103b/raw_livebench60_evo103b_v22_m8fix.jsonl` (`ab0f62ca...09e337`) |
| **EVO Leak Audit Snapshot** | Live control-node check | `0` leaks | `cuts=0, empty=0, loop=0` on LB-60 + `empty=0, unparsed=0` on ProMax Rust smoke | `artifacts/103b/evo_v22_control_leak_audit.json` (`e6998cf6...18cfe7`) |
| **AIME 2025 (Full 30, legacy)** | `AIME I + II`, zero-tool | **22 / 30 (73.33%)** | Archived legacy reference (`11/15` AIME I, `11/15` AIME II) | `artifacts/raw_aime2025_30.jsonl` (`1874c379...9dfed`) |

## 2. Brane-35B-A3B (`35B` / `A3B`, Single 32GB Local GPU)

| Benchmark | Protocol | Final Score | Key Breakdown | Raw Artifact & SHA-256 |
| :--- | :--- | :--- | :--- | :--- |
| **SciCode (Dev-50, `ZH5`)** | Zero-oracle chained AST | **30 / 49 (61.22%)** substeps | **6 / 15 (40.00%)** full main problems (`26/44 = 59.1%` matched slice, `0` cuts) | `artifacts/35b/raw_scicode_dev50_35b.jsonl` (`ef38a928...e5457`) |
| **SciCode (Dev-50, `M3v2`)** | Legacy core reference | **3 / 15 (20.00%)** main | `19 / 44 (43.2%)` on matched 44-substep slice | `artifacts/35b/raw_scicode_dev50_evo35b_m3v2.jsonl` (`1c269844...d9867`) |
| **LiveBench (60, `ZH5`)** | `Reasoning 30 + Math 30` | **34 / 60 (56.67%)** | **Reasoning `27 / 30` (90.00%)**, Math `7 / 30` (`23.33%`), `0` cuts | `artifacts/35b/raw_livebench60_35b.jsonl` (`1ae8c880...db849`) |
| **LiveBench (60, `M3v2`)** | Legacy core reference | See `verify.py` | Paired comparison baseline against `ZH5` | `artifacts/35b/raw_livebench60_evo35b_m3v2.jsonl` (`2b8acebb...04757`) |
| **Terminal-Bench 4.1 (partial 5/12)** | `Brane-35B-ZH5`, unshackled | **0 / 5** (in progress) | `len_cuts=0` across 5 completed stratified tasks (`6/12` running) | `artifacts/35b/tb41_stratified12_partial5_zeno35b_zh5.jsonl` (`afd32977...f05e90`) |
| **HMMT Feb 2025 (30)** | Full 30, zero-tool | **9 / 30 (30.00%)** | `11 / 30 (36.67%)` when normalizing `\dfrac` to `\frac` | `artifacts/35b/raw_hmmt25_30_35b.jsonl` (`380c229a...7e8d9`) |
| **HLE-Fast-20 (20)** | 20-item slice, zero-tool | **2 / 20 (10.00%)** | `0` context cuts | `artifacts/35b/raw_hle_fast20_35b.jsonl` (`5ca6f1b4...3ed73`) |

## 3. Vanilla `Qwen4-35B-A3B` Base Reference Logs (Comparison Baseline)

Standalone single-pass baseline evaluations run on the unmodified `Qwen4-35B-A3B` base model for direct apples-to-apples context (partial/harness-wrapped runs intentionally omitted).

| Benchmark | Protocol | Vanilla Base Score | Key Breakdown | Raw Artifact & SHA-256 |
| :--- | :--- | :--- | :--- | :--- |
| **AIME 2025-I (15)** | `16K`, zero-tool | **10 / 15 (66.67%)** | `5` truncated (`130,395` completion tokens) — compare `103B` AIME I **`11/15 (73.33%)`** | `artifacts/qwen4_base/aime2025_i_vanilla_qwen4_35b_base_16k.json` (`5ac9ce81...1f054`) |
| **LCB-Hard (20)** | `16K`, zero-tool | **3 / 20 (15.00%)** | `159 / 852 (18.66%)` testcases, `15` truncated | `artifacts/qwen4_base/lcb_hard20_vanilla_qwen4_35b_base_16k.json` (`2beae661...9f549`) |
| **LCB v6 (175)** | Full `test6.jsonl` | **64 / 175 (36.57%)** | Easy `41/43 (95.35%)`, Med `18/52 (34.62%)`, Hard `5/80 (6.25%)`, `64` truncated | `artifacts/qwen4_base/lcb_v6_base_qwen4_35b.json` (`ac501e9b...9bb8`) |
| **IFEval (30)** | 30-prompt slice | **22 / 30 (73.33%)** strict | `23/30 (76.67%)` loose, `37/45 (82.22%)` instruction strict (`jsonl` + `_scored.json`) | `artifacts/qwen4_base/ifeval30_vanilla_qwen4_35b_base.jsonl` (`d6c5d311...b9893`) |

## Quick Verification (Zero External Dependencies)

```bash
python3 verify.py
```

`verify.py` verifies all 18 SHA-256 digests and re-grades the raw logs in under 1 second. To re-execute the 50 generated Python functions for either `SciCode` log (`103B` or `35B`), pass the chained `extracted_code` entries (`1..k`) into the official public `scicode-bench` unit-test suite on your own machine.
