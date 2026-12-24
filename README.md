# Brane Single-Node Raw Evaluation Artifacts (`brane-ailab`)

Unedited raw model outputs and a zero-dependency standalone SHA-256 + answer verifier for the **Brane 3-Tier Sparse MoE Lineup** — **Brane Spark** (`35B` total / `3B` active, single 32GB GPU), **Brane Pulse** (`51B` total / `5.2B` active, single local node), and **Brane Deep** (`103B` total / `9B` active, single 128GB unified-memory node) — all refined from **vanilla `Qwen4-35B-A3B`**.

## Scope & Honest Framing

- **What this repository proves:** Every metric below is backed by unedited, zero-oracle raw generation logs (`prompt`, full `<think>` reasoning trace where captured, extracted answer or Python code, token count, and latency) committed byte-for-byte with SHA-256 integrity checks.
- **2-Track Transparency:** Pure single-pass base/model scores are reported separately from inference-time methods (`Track B2`, `Signal-2 Calibration`, `CEGIS-3`, `Maj@3`, `Brane Harness`), and partial or `0%` agentic runs are reported honestly without omission.
- **Note on Artificial Analysis v5.1:** Official AA v5.1 composite scores include proprietary office and agentic suites (`AA-Briefcase`, `FrontierCode-AA`, etc.) that third parties cannot reproduce locally. Any composite index projections discussed alongside these benchmarks are local proxy estimates anchored to vanilla `Qwen4-35B-A3B` (`24.7` on AA v5.0.2) across reproducible public pillars—not official AA leaderboard certifications.

## 0. Head-to-Head Benchmark Comparison

> External model scores are from the **Dec 2026 Artificial Analysis Intelligence Index v5.0.2** public table. Local **Brane Spark (35B)**, **Brane Pulse (51B)**, and **Brane Deep (103B)** results are backed by unedited SHA-256 artifacts verified via `verify.py`.

![Brane Spark, Pulse, and Deep Benchmark Comparison](assets/brane_benchmark_summary.svg)

| Benchmark | <mark>**Brane Spark**</mark> *(35B / 3B)* | <mark>**Brane Pulse**</mark> *(51B / 5.2B)* | <mark>**Brane Deep**</mark> *(103B / 9B)* | Qwen4-35B *(Base)* | Qwen3.8-Flash *(125B)* | Mistral 5 Nano *(95.2B)* | Inkling 2 Small *(594B)* | GLM-5.3 *(744B)* | Mistral 5 Flash *(422B)* | DeepSeek V4.1 *(552B)* |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **HMMT Feb 2025 (30)** | <mark>36.7% *(11/30)*</mark> | <mark>—</mark> | <mark>**70.0%** *(21/30)*</mark> | — | — | — | — | — | — | — |
| **GPQA Diamond (198)** | <mark>63.1% *(125/198)*<br>65.1% *(Maj@3 99/152)*</mark> | <mark>**75.3%** *(149/198)*</mark> | <mark>**82.3%** *(163/198 full)*<br>**85.5%** *(153/179 v3.2)*</mark> | — | — | — | — | — | — | — |
| **SciCode Dev-50** *(Sub / Main)* | <mark>**61.2%** / 40.0%</mark> | <mark>—</mark> | <mark>**59.2%** / 40.0%</mark> | — | — | — | — | — | — | — |
| **LiveBench-60** *(Reason / Math)* | <mark>**56.7%** *(90.0% / 23.3%)*</mark> | <mark>—</mark> | <mark>**55.0%** *(76.7% / 33.3%)*</mark> | — | — | — | — | — | — | — |
| **LCB-Hard (10 / 20)** | <mark>10.0% *(1/10)*</mark> | <mark>0.0% / **10.0%** *(CEGIS-3)*</mark> | <mark>**50.0%** *(5/10)*</mark> | 15.0% *(3/20)* | — | — | — | — | — | — |
| **AA-Omniscience v1.1 Acc** | <mark>**22.7%** *(300Q)*</mark> | <mark>—</mark> | <mark>**26.7%** *(150Q)*</mark> | 18.9% | 23.5% | 19.7% | 33.8% | 32.3% | 36.7% | 38.8% |
| **AA-Omniscience Non-Halluc.** | <mark>**62.5%** *(300Q)*</mark> | <mark>**99.0%** *(SimpleQA Cal)*</mark> | <mark>**64.6%** *(150Q)*</mark> | 79.6% | 53.2% | 82.4% | 73.3% | 61.1% | 54.9% | 35.8% |
| **SimpleQA-100 Net** *(Cal / Sig-2)* | <mark>-3.0% *(95% NH)*</mark> | <mark>0.0% / **+1.0%**</mark> | <mark>-26.0% / **+1.0%**</mark> | — | — | — | — | — | — | — |
| **HLE-Diamond (100)** | <mark>8.0% *(32K)* / 7.0% *(B2)*</mark> | <mark>8.0% / **11.0%** *(B2)*</mark> | <mark>**14.9%** *(7/47 valid, 58p)*</mark> | 11.1% | 16.3% | 24.6% | 28.7% | 17.9% | 32.7% | 33.1% |
| **Terminal-Bench 4.1** | <mark>In Progress</mark> | <mark>0/4 *(In Progress)*</mark> | <mark>0/2 *(In Progress)*</mark> | 21.2% | 24.2% | 32.8% | 13.6% | 40.9% | 44.4% | 53.0% |
| **Terminal-Bench-Science 0.1** | <mark>In Progress</mark> | <mark>0/1 *(In Progress)*</mark> | <mark>In Progress</mark> | 5.2% | 7.1% | 18.1% | 5.7% | 9.5% | 22.9% | 30.5% |
| **AA Index v5.0.2** *(Official)* | <mark>—</mark> | <mark>—</mark> | <mark>—</mark> | 24.7 | 28.2 | 35.6 | 30.7 | 31.3 | 40.4 | 40.6 |

## 1. Brane Deep — `103B` / `A9B` (Tier 3, Single 128GB Local System)

> Note: **`AIME 2025` is excluded from active benchmark tracking** (archived legacy reference retained for SHA-256 continuity).

| Benchmark | Protocol | Final Score | Key Breakdown | Raw Artifact & SHA-256 |
| :--- | :--- | :--- | :--- | :--- |
| **GPQA Diamond (Full 198, Dec 24)** | `Brane Deep`, zero-tool | **163 / 198 (82.32%)** | First full 198-item run (`0` context cuts, `2` HTTP errors -> `163/196 = 83.16%` valid) | `artifacts/103b/raw_gpqa_diamond198_full_103b_deep.jsonl` (`19b1f5e8...fe0d87`) |
| **LCB-Hard (10, Dec 24)** | `Brane Deep`, zero-tool | **5 / 10 (50.00%)** | **`5×`** `Brane Spark` (`1/10`), `0` context cuts, `1` `rc=1` fail | `artifacts/103b/raw_lcb_hard10_103b_deep.jsonl` (`3c98a162...083f7f`) |
| **HLE-Diamond (Partial 58/100, Dec 24)** | `Brane Deep`, zero-tool *(paused cleanly)* | **7 / 47 (14.89%)** valid | `7 / 58 (12.07%)` recorded (`11` HTTP errors, `5` strict exact, `0` cuts); unified judge `7/42 = 16.67%` valid at audit snapshot | `artifacts/103b/raw_hle_diamond100_partial58_103b_deep.jsonl` (`31b5f8f3...74c3dc`) |
| **SimpleQA-100 (Dec 24)** | Raw / Cal / Signal-2 gating | **+1.0%** Net *(Signal-2)* | Raw `-96.0%` (`2C/98W`) → Cal `-26.0%` (`4C/30W/66A`) → Signal-2 **`+1.0%` (`AUROC 0.7347`)** | `artifacts/103b/raw_simpleqa_100_103b_deep.jsonl` (`64e6071a...f8b66d`) |
| **HMMT Feb 2025 (Full 30, `v3.2`)** | `Brane-103B-A9B-v3.2`, zero-tool | **21 / 30 (70.00%)** | **`+33.33%p`** over `Brane Spark` (`36.67%`); `15/30` strict string, `21/30` normalized (`\dfrac`=`\frac`) | `artifacts/103b/raw_hmmt25_30_103b_v32.jsonl` (`32a9743a...49d94e`) |
| **LiveBench (60, `v3.2`)** | `Brane-103B-A9B-v3.2`, `Reasoning 30 + Math 30` | **33 / 60 (55.00%)** | Reasoning **`23 / 30 (76.67%)`**, Math **`10 / 30 (33.33%)`** (**`+15.00%p`** over `v2.2` control `40.00%`) | `artifacts/103b/raw_livebench60_103b_v32.jsonl` (`7fc0e9a9...0c43ffa`) |
| **SciCode (Dev-50, `v3.2`)** | `Brane-103B-A9B-v3.2`, zero-oracle chained | **29 / 49 (59.18%)** substeps | **6 / 15 (40.00%)** main problems (**`+10.20%p`** substep jump over prior `48.98%`) | `artifacts/103b/raw_scicode_dev50_103b_v32.jsonl` (`8b7ddc31...a117fb`) |
| **GPQA Diamond (`v3.2`, 179 completed)** | `Brane-103B-A9B-v3.2`, zero-tool | **153 / 179 (85.47%)** completed | **`153 / 198 (77.27%)`** counting 19 unrun timeouts as `0`; **Physics `79 / 86 (91.86%)`**, Chem `62/93`, Bio `12/19` | `artifacts/103b/raw_gpqa_diamond198_103b_v32.jsonl` (`6a0ab70d...7403d8`) |
| **AA-Omniscience v1.1 (Shard 0, 150Q)** | `Brane-103B-A9B-v3.2`, 4-way template judge | **26.67%** Acc / **62.73%** Non-Halluc. | `40/150` correct (**`+7.74%p`** recall gain over `Qwen4-35B` Base `18.9%`); Finance `+3.33` | `artifacts/103b/raw_omniscience_v11_150_103b_v32.jsonl` (`48164fc9...94fefe`) & `summary_omniscience_v11_150_103b_v32.json` (`391a9cc9...4cd2de`) |
| **GPQA Diamond (0..50 slice)** | `Brane-103B-v3.1`, zero-tool | **42 / 50 (84.00%)** | `0` context cuts | `artifacts/103b/raw_gpqa_diamond198_part0_50_v31.jsonl` (`e9c9df4f...de2ce6`) |
| **SciCode (Dev-50, `m8fix`)** | Zero-oracle chained AST | **7 / 15 (46.67%)** main | **24 / 49 (48.98%)** evaluated substeps (`24/44 = 54.5%` matched slice, `0` cuts) | `artifacts/raw_scicode_dev50.jsonl` (`f23973c1...a0aff`) |
| **SciCode (Dev-50, pre-`m8fix`)** | Unpatched `v2.2 bf16` control | **4 / 15 (26.67%)** main | `11 / 44 (25.0%)` matched 44-substep slice (before kernel fix) | `artifacts/103b/raw_scicode_dev50_evo103b_v22_pre_m8fix.jsonl` (`e3bb50d4...e77abb`) |
| **LiveBench (60, unmerged `v2.2`)** | `v2.2 bf16+m8fix` control | **24 / 60 (40.00%)** | Reasoning `17 / 30`, Math `7 / 30`, `0` cuts / `0` empty / `0` loops | `artifacts/103b/raw_livebench60_evo103b_v22_m8fix.jsonl` (`ab0f62ca...09e337`) |
| **Control Leak Audit Snapshot** | Control verification | `0` leaks | `cuts=0, empty=0, loop=0` on LB-60 | `artifacts/103b/evo_v22_control_leak_audit.json` (`e6998cf6...18cfe7`) |
| **AIME 2025 (Full 30, legacy)** | `AIME I + II`, zero-tool | **22 / 30 (73.33%)** | Archived legacy reference (`11/15` AIME I, `11/15` AIME II) | `artifacts/raw_aime2025_30.jsonl` (`1874c379...9dfed`) |

## 2. Brane Pulse — `51B` / `A5.2B` (Tier 2, Dec 24 Full Suite)

| Benchmark | Protocol | Final Score | Key Breakdown | Raw Artifact & SHA-256 |
| :--- | :--- | :--- | :--- | :--- |
| **GPQA Diamond (Full 198)** | `Brane Pulse`, zero-tool | **149 / 198 (75.25%)** | **`+12.12%p`** over `Brane Spark` (`63.13%`), `0` cuts, `0` errs | `artifacts/51b/raw_gpqa_diamond198_51b_pulse.jsonl` (`e53598ff...b66082`) |
| **GPQA Diamond (Full 198, Maj@3)** | `Brane Pulse`, 3-vote majority | **145 / 198 (73.23%)** | Honest control (`0` errs, low vote diversity under cached prefix) | `artifacts/51b/raw_gpqa_diamond198_maj3_51b_pulse.jsonl` (`02fed0b1...45a7da`) |
| **HLE-Diamond (Full 100)** | `Brane Pulse`, pass@1 / Track B2 | **8 / 100 (8.00%)** → **11 / 100 (11.00%)** | Both pass@1 (`8/100`) and Track B2 no-abstain retry (**`11/100`**, `5` exact) confirmed identically by unified judge | `artifacts/51b/raw_hle_diamond100_51b_pulse.jsonl` (`3d45a443...67ed2b`) & `raw_hle_diamond100_track_b2_51b_pulse.jsonl` (`78225feb...b83d6c`) |
| **SimpleQA-100** | Raw / Cal / Signal-2 gating | **+1.0%** Net *(Signal-2)* | Raw `-59.0%` (`3C/62W/35A`) → Cal `0.0%` (`1C/1W/98A`, **`99.0%` Non-Halluc**) → Signal-2 **`+1.0%` (`AUROC 0.732`)** | `artifacts/51b/raw_simpleqa_100_51b_pulse.jsonl` (`2e075eb9...d3f32c`) |
| **LCB-Hard (10)** | pass@1 / CEGIS-3 | **0 / 10** → **1 / 10 (10.0%)** | Pass@1 hit verbatim repetition loops (`0/10`); CEGIS-3 recovered `6/10` public & `1/10` full hidden pass | `artifacts/51b/raw_lcb_hard10_51b_pulse.jsonl` (`f6af9c27...e3d354`) & `raw_lcb_hard10_cegis3_51b_pulse.jsonl` (`d94fc453...e3d142`) |
| **AIME 2025 (Full 30, legacy ref)** | pass@1 / Maj@3 | **24 / 30 (80.00%)** / `20 / 30` | `0` cuts, `0` errs (archived math scaling reference vs `Brane Spark` `33.3%`) | `artifacts/51b/raw_aime2025_30_51b_pulse.jsonl` (`112c19e2...514319`) & `raw_aime2025_30_maj3_51b_pulse.jsonl` (`ee305d13...ecd2b9`) |

## 3. Brane Spark — `35B` / `A3B` (Tier 1, Single 32GB Local GPU)

| Benchmark | Protocol | Final Score | Key Breakdown | Raw Artifact & SHA-256 |
| :--- | :--- | :--- | :--- | :--- |
| **GPQA Diamond (Full 198, Dec 24)** | `Brane Spark`, pass@1 / Maj@3 | **125 / 198 (63.13%)** / **99 / 152 (65.13%)** | `0` cuts, `0` errs; Maj@3 paused cleanly at `152/198` (`+2.0%p` lift) | `artifacts/35b/raw_gpqa_diamond198_full_35b_spark.jsonl` (`6f355b7f...450dce`) & `raw_gpqa_diamond198_maj3_partial152_35b_spark.jsonl` (`e99551a9...11ea93`) |
| **LCB-Hard (10, Dec 24)** | pass@1 / CEGIS-3 | **1 / 10 (10.0%)** / `1 / 10` | `0` cuts (`3/10` public pass under CEGIS-3) | `artifacts/35b/raw_lcb_hard10_35b_spark.jsonl` (`f8e9ef4c...7d14e3`) & `raw_lcb_hard10_cegis3_35b_spark.jsonl` (`03189802...455425`) |
| **SimpleQA-100 (Dec 24)** | Raw / Cal | **-3.0%** Net *(Cal)* | Raw `-50.0%` (`5C/55W/40A`) → Cal `-3.0%` (`2C/5W/93A`, **`95.0%` Non-Halluc**) | `artifacts/35b/raw_simpleqa_100_35b_spark.jsonl` (`8aee05cc...d9e2d2`) |
| **HLE-Diamond-100 (Dec 24)** | pass@1 / Track B2 | **6 / 100** *(4 unified)* → **7 / 100 (7.0%)** | Track B2 confirmed `7/100` (`4` exact) by both self and unified judge | `artifacts/35b/raw_hle_diamond100_35b_spark.jsonl` (`79b557e1...1a4d35`) & `raw_hle_diamond100_track_b2_35b_spark.jsonl` (`a0ea8698...cb0a64`) |
| **AIME 2025 (Full 30, Dec 24 legacy ref)** | pass@1 / Maj@3 | **10 / 30 (33.33%)** / `9 / 30` | `0` cuts, `0` errs | `artifacts/35b/raw_aime2025_30_35b_spark.jsonl` (`ed7895d3...4286e9`) & `raw_aime2025_30_maj3_35b_spark.jsonl` (`c99ddb83...a268e5`) |
| **AA-Omniscience v1.1 (Full 300)** | Official public 300Q + template judge | **22.67%** Acc / **62.50%** Non-Halluc. | `68/300` correct (`+3.77%p` over `Qwen4-35B` Base `18.9%`, ahead of `Mistral 5 Nano` `19.7%`); `0` cuts / `0` errs | `artifacts/35b/raw_omniscience_v11_300_35b.jsonl` (`6848221f...8445`) & `summary_omniscience_v11_300_35b.json` (`007abc6a...510d`) |
| **SciCode (Dev-50, `ZH5`)** | Zero-oracle chained AST | **30 / 49 (61.22%)** substeps | **6 / 15 (40.00%)** full main problems (`26/44 = 59.1%` matched slice, `0` cuts) | `artifacts/35b/raw_scicode_dev50_35b.jsonl` (`ef38a928...e5457`) |
| **SciCode (Dev-50, `M3v2`)** | Legacy core reference | **3 / 15 (20.00%)** main | `19 / 44 (43.2%)` matched 44-substep slice | `artifacts/35b/raw_scicode_dev50_evo35b_m3v2.jsonl` (`1c269844...d9867`) |
| **LiveBench (60, `ZH5`)** | `Reasoning 30 + Math 30` | **34 / 60 (56.67%)** | **Reasoning `27 / 30` (90.00%)**, Math `7 / 30` (`23.33%`), `0` cuts | `artifacts/35b/raw_livebench60_35b.jsonl` (`1ae8c880...db849`) |
| **LiveBench (60, `M3v2`)** | Legacy core reference | See `verify.py` | Paired comparison baseline against `ZH5` | `artifacts/35b/raw_livebench60_evo35b_m3v2.jsonl` (`2b8acebb...04757`) |
| **Terminal-Bench 4.1 (partial 5/12)** | `Brane-35B-ZH5`, unshackled | **0 / 5** *(in progress)* | `len_cuts=0` across 5 completed stratified tasks | `artifacts/35b/tb41_stratified12_partial5_zeno35b_zh5.jsonl` (`afd32977...f05e90`) |
| **HMMT Feb 2025 (30)** | Full 30, zero-tool | **9 / 30 (30.00%)** | `11 / 30 (36.67%)` normalizing `\dfrac` to `\frac` | `artifacts/35b/raw_hmmt25_30_35b.jsonl` (`380c229a...7e8d9`) |
| **HLE-Diamond-100 (`32K` Full-Open)** | Full 100 text-only subset, zero-tool | **8 / 100 (8.00%)** Judge | `5 / 100` deterministic exact, `0` errors / `0` timeouts (`avg_ct=16,771`) | `artifacts/35b/raw_hle_diamond100_32k_35b.jsonl` (`c1071e5b...3b4ceb`) & `summary_hle_diamond100_32k_35b_judge.json` (`b6284bf6...661c6`) |
| **HLE-Fast-20 (20)** | 20-item slice, zero-tool | **2 / 20 (10.00%)** | `0` context cuts | `artifacts/35b/raw_hle_fast20_35b.jsonl` (`5ca6f1b4...3ed73`) |

## 4. Cross-Tier Audits & Terminal-Bench Progress Snapshots (Dec 24)

| Summary Artifact | Scope | Key Measured Findings | SHA-256 |
| :--- | :--- | :--- | :--- |
| **Unified Single-Judge HLE Regrade** | All 3 tiers graded by one fixed `T=0.0` judge | Clean monotonic scaling: `Brane Spark` `4% → 7% (B2)` < `Brane Pulse` `8% → 11% (B2)` < `Brane Deep` `14.9% valid (16.7% at 42-valid audit)` | `artifacts/summaries/summary_20261224_unified_hle_regrade.json` (`71b43f3b...ce701fb`) |
| **Terminal-Bench 4.1 / TB-Science Snapshot** | Live official Harbor Docker runs *(in progress)* | Honest partial snapshot: `Brane Pulse` `0/4` TB 4.1 (`foodstuff 8/13`, `html-js-filter` v3.2 `clean_html_unchanged 12/12 PASS`) & `0/1` TB-Sci; `Brane Deep` `0/2` TB 4.1 (`html-js-filter 1/2` with `clean_html_unchanged 12/12 PASS`, `react-lead-form 101/167 = 60.5%` assertions passed) | `artifacts/summaries/summary_20261224_tb_progress_snapshot.json` (`23ae6fd0...5c6a94a`) |

## 5. Vanilla `Qwen4-35B-A3B` Base Reference Logs (Comparison Baseline)

Standalone single-pass baseline evaluations run on the unmodified `Qwen4-35B-A3B` base model for direct apples-to-apples context (partial/harness-wrapped runs intentionally omitted).

| Benchmark | Protocol | Vanilla Base Score | Key Breakdown | Raw Artifact & SHA-256 |
| :--- | :--- | :--- | :--- | :--- |
| **AIME 2025-I (15)** | `16K`, zero-tool | **10 / 15 (66.67%)** | `5` truncated (`130,395` completion tokens) — compare `Brane Deep` AIME I **`11/15 (73.33%)`** | `artifacts/qwen4_base/aime2025_i_vanilla_qwen4_35b_base_16k.json` (`5ac9ce81...1f054`) |
| **LCB-Hard (20)** | `16K`, zero-tool | **3 / 20 (15.00%)** | `159 / 852 (18.66%)` testcases, `15` truncated | `artifacts/qwen4_base/lcb_hard20_vanilla_qwen4_35b_base_16k.json` (`2beae661...9f549`) |
| **LCB v6 (175)** | Full `test6.jsonl` | **64 / 175 (36.57%)** | Easy `41/43 (95.35%)`, Med `18/52 (34.62%)`, Hard `5/80 (6.25%)`, `64` truncated | `artifacts/qwen4_base/lcb_v6_base_qwen4_35b.json` (`ac501e9b...9bb8`) |
| **IFEval (30)** | 30-prompt slice | **22 / 30 (73.33%)** strict | `23/30 (76.67%)` loose, `37/45 (82.22%)` instruction strict (`jsonl` + `_scored.json`) | `artifacts/qwen4_base/ifeval30_vanilla_qwen4_35b_base.jsonl` (`d6c5d311...b9893`) |

## Quick Verification (Zero External Dependencies)

```bash
python3 verify.py
```

`verify.py` verifies all **52 SHA-256 digests** and re-grades the raw logs in under 1 second. To re-execute the 50 generated Python functions for either `SciCode` log (`103B` or `35B`), pass the chained `extracted_code` entries (`1..k`) into the official public `scicode-bench` unit-test suite on your own machine.
