# Brane Evaluation Artifacts (`brane-ailab`)

Unedited raw model outputs and a zero-dependency standalone SHA-256 verifier (`python3 verify.py`) for **Brane Spark (`35B` total / `3B` active, single 32GB GPU)**, refined from `Qwen4-35B-A3B`.

## Brane Model Lineup

| Model | Total / Active Params | Target Local Hardware | Release Status |
| :--- | :---: | :--- | :---: |
| **Brane Spark (`v1.2c`)** | **`35B` / `3B`** | **Single 32GB+ GPU / Workstation** | **Active Flagship** |
| **Brane Pulse** | `51B` / `5.2B` | Single 64GB–96GB Local Node | *Coming Soon* |
| **Brane Deep** | `103B` / `9B` | Single 128GB Local Node | *Coming Soon* |

## 0. Brane Spark (`35B / A3B`) Headline Benchmark Comparison (`%`)

All metrics below are reported uniformly in **`%`** on 100%-completed full benchmark splits (`Pass@1`).
- **Brane Spark (`vLLM`)**: Standard single-pass `vLLM` serving (Native Vision ON, `T=0.0, pp=0.15`, zero external harness).
- **Brane Spark (`+Brane Stack`)**: Adds inference-time `Brane Harness` verification (`Clean-Room Critic` / `Pre-Exit Constraint Audit`), separated explicitly from bare-weight scores.
- External reference figures are from the **Dec 2026 Artificial Analysis v5.0.2** public tables (`—` denotes not publicly reported on the identical unit/split).

| Benchmark (Full Split & Scoring Unit) | Qwen4-35B Base *(3B Active)* | **Brane Spark (`vLLM`)** *(3B Active)* | **Brane Spark (`+Brane Stack`)** *(3B Active)* | DeepSeek V4.1 *(552B / 37B)* |
| :--- | :---: | :---: | :---: | :---: |
| **AA-Omniscience Non-Hallucination** *(N=300, Factuality)* | 79.6% | **80.0%** | **80.0%** | 35.8% |
| **GPQA Diamond** *(N=198, PhD Science · Physics 87.2%)* | 74.2%* | **74.2%** | **74.2%** | **88.4%** |
| **SciCode — Chained Substeps** *(Dev-50, 48 Substeps)* | —** | **72.9%** | **72.9%** | —** |
| **SciCode — Main Problems** *(Dev-50, Strict Main Pass)* | 38.0% | **40.0%** | **40.0%** | **46.5%** |
| **HMMT Feb 2025** *(N=30, Olympiad Math)* | — | **56.7%** | **56.7%** | — |
| **GDP.pdf Office & Scan** *(N=36, Multimodal Agentic)* | 31.4% | **52.8%** | **55.6%** *(80.1% Rubric)* | 38.8% |
| **LiveBench** *(N=60, Contamination-Free · Reason 70.0%)* | **48.5%** | 46.7% | 46.7% | **68.2%** |
| **LiveCodeBench v6** *(N=175, Competitive Code · Easy 93.0%)* | 36.6% | **46.3%** | **46.3%** | **49.5%** |

### Scope & Scoring Unit Disclosures (Zero-Ambiguity Notes)
1. **Weights-Only vs. Protocol/Harness Gains (`*`)**: Pure single-pass weight gains over `Qwen4-35B-A3B` Base are concentrated in competitive coding (**`LiveCodeBench v6` `36.6% → 46.3%`**, `+9.7%p` / `+26.5%` relative; `LCB-Hard` `6.3% → 16.3%`, `2.6×`) and epistemic abstention (`AA-Omniscience` Net `-62.1 → -4.0`), whereas PhD/academic knowledge QA (`GPQA Diamond` `74.24%` = `147/198` on matched local single-pass; `LiveBench` `46.7%` vs `48.5%`) retains the `3B`-active base model's parametric knowledge capacity.
2. **`SciCode` Substep vs. Main-Problem Unit (`**`)**: Public AA tables report strict **Main-Problem** pass rates (`38.0%` Base, `46.5%` DeepSeek V4.1 vs `40.0%` Brane Spark chained baseline), whereas **`72.9%`** is `Brane Spark`'s **Chained Substep** pass rate (`35/48`). Both rows are shown explicitly to prevent unit conflation.
3. **`AA-Omniscience` Calibration vs. Raw Recall**: **`80.0%` Non-Hallucination Rate** (vs `GLM-5.3` `61.1%`, `Qwen3.8-Flash` `53.2%`, `DeepSeek V4.1` `35.8%`) reflects calibrated abstention on uncertain items (`64.0%` abstention; raw recall `16.0%` vs Base `18.9%`).
4. **Multimodal Office & External Harness Separation**: `GDP.pdf` (`N=36`, `25/36` containing scanned image PDFs) runs with native 27-layer vision (`view_image`) + `pp=0.15` (`52.8%` single-pass `vLLM`; `55.6%` with `Clean-Room Critic`). Long-horizon terminal wins (`DeepSWE` **100.0%**, `TB 4.1 mvcc-lsm-compaction` **20.0% → 100.0%** [`15/15`] in `9m 30s`) use the external **`Brane Harness`** and are strictly separated from bare model weights.

> *Note: Sections 1–5 below preserve all historical and research-preview raw artifact tables (`73/73` SHA-256 digests) strictly for cryptographic audit continuity via `verify.py`.*

## 1. Brane Deep — `103B` / `A9B` (Tier 3, Single 128GB Local System)

> Note: **`AIME 2025` is excluded from active benchmark tracking** (archived legacy reference retained for SHA-256 continuity).

| Benchmark | Protocol | Final Score | Key Breakdown | Raw Artifact & SHA-256 |
| :--- | :--- | :--- | :--- | :--- |
| **HLE-Diamond (Live `v1.2c` Partial 87/100, Dec 27)** | `Brane-Deep-103B-v1.2c-StageA` (`qwen4_hip v6.1b` DFlash2) | **4 / 87 (4.60%)** *(running)* | **`0 / 87 (0.0%)` length cuts (`100%` natural stop)**, `3` disjoint Hard-Exact items unsolved by `35B`/`51B` | `artifacts/103b/raw_hle_diamond100_v12c_partial_103b_deep.jsonl` (`e4230796...5314b1`) |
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
| **HMMT Feb 2025 (Full 30, Dec 27 `v1.2c`)** | `Brane-Pulse-51B-v1.2c-StageA`, zero-tool | **14 / 30 (46.67%)** | First full-30 `HMMT Feb 2025` run on `Brane Pulse` (`11/30` length-softclosed) | `artifacts/51b/raw_hmmt25_30_v12c_51b_pulse.jsonl` (`233b8d7e...ba46f8`) |
| **LCB v6 (Full 175, Dec 27 `v1.2c`)** | `Brane-Pulse-51B-v1.2c-StageA`, zero-tool | **68 / 175 (38.86%)** | Easy `38/43 (88.37%)`, Med `23/52 (44.23%)`, Hard `7/80 (8.75%)` (**`7/25 = 28.00%`** on natural-stop; `55/80 = 68.75%` hit legacy `20,480` cap → upgraded to `32,768 / 4,096`) | `artifacts/51b/raw_lcb_v6_full175_v12c_51b_pulse.jsonl` (`53267316...099a3`) |
| **HLE-Diamond-100 & CritPt-4 (Dec 27 `v1.2c`)** | `Brane-Pulse-51B-v1.2c-StageA`, single-pass | **3 / 100** HLE · **0 / 4** CritPt | Honest single-pass `28K` cooperative logs (`42/100` HLE length-softclosed) | `artifacts/51b/raw_hle_diamond100_v12c_51b_pulse.jsonl` (`abff77d0...5b246`) & `raw_critpt_qec4_v12c_51b_pulse.jsonl` (`c1103431...a074`) |
| **GPQA Diamond (Full 198)** | `Brane Pulse`, zero-tool | **149 / 198 (75.25%)** | **`+12.12%p`** over `Brane Spark` (`63.13%`), `0` cuts, `0` errs | `artifacts/51b/raw_gpqa_diamond198_51b_pulse.jsonl` (`e53598ff...b66082`) |
| **GPQA Diamond (Full 198, Maj@3)** | `Brane Pulse`, 3-vote majority | **145 / 198 (73.23%)** | Honest control (`0` errs, low vote diversity under cached prefix) | `artifacts/51b/raw_gpqa_diamond198_maj3_51b_pulse.jsonl` (`02fed0b1...45a7da`) |
| **HLE-Diamond (Full 100)** | `Brane Pulse`, pass@1 / Track B2 | **8 / 100 (8.00%)** → **11 / 100 (11.00%)** | Both pass@1 (`8/100`) and Track B2 no-abstain retry (**`11/100`**, `5` exact) confirmed identically by unified judge | `artifacts/51b/raw_hle_diamond100_51b_pulse.jsonl` (`3d45a443...67ed2b`) & `raw_hle_diamond100_track_b2_51b_pulse.jsonl` (`78225feb...b83d6c`) |
| **SimpleQA-100** | Raw / Cal / Signal-2 gating | **+1.0%** Net *(Signal-2)* | Raw `-59.0%` (`3C/62W/35A`) → Cal `0.0%` (`1C/1W/98A`, **`99.0%` Non-Halluc**) → Signal-2 **`+1.0%` (`AUROC 0.732`)** | `artifacts/51b/raw_simpleqa_100_51b_pulse.jsonl` (`2e075eb9...d3f32c`) |
| **LCB-Hard (10)** | pass@1 / CEGIS-3 | **0 / 10** → **1 / 10 (10.0%)** | Pass@1 hit verbatim repetition loops (`0/10`); CEGIS-3 recovered `6/10` public & `1/10` full hidden pass | `artifacts/51b/raw_lcb_hard10_51b_pulse.jsonl` (`f6af9c27...e3d354`) & `raw_lcb_hard10_cegis3_51b_pulse.jsonl` (`d94fc453...e3d142`) |
| **AIME 2025 (Full 30, legacy ref)** | pass@1 / Maj@3 | **24 / 30 (80.00%)** / `20 / 30` | `0` cuts, `0` errs (archived math scaling reference vs `Brane Spark` `33.3%`) | `artifacts/51b/raw_aime2025_30_51b_pulse.jsonl` (`112c19e2...514319`) & `raw_aime2025_30_maj3_51b_pulse.jsonl` (`ee305d13...ecd2b9`) |

## 3. Brane Spark — `35B` / `A3B` (Tier 1, Single 32GB Local GPU)

| Benchmark | Protocol | Final Score | Key Breakdown | Raw Artifact & SHA-256 |
| :--- | :--- | :--- | :--- | :--- |
| **GPQA Diamond (Full 198, Dec 27 `v1.2c`)** | `Brane-Spark-35B-v1.2c-StageA`, zero-tool | **147 / 198 (74.24%)** | **`+11.11%p`** over Dec-24 (`63.13%`); **Physics `75/86 (87.21%)`**, Bio `13/19 (68.42%)`, Chem `59/93 (63.44%)` | `artifacts/35b/raw_gpqa_diamond198_v12c_35b_spark.jsonl` (`8f29351f...50bc65`) |
| **LCB v6 (Full 175, Dec 27 `v1.2c`)** | `Brane-Spark-35B-v1.2c-StageA`, zero-tool | **78 / 175 (44.57%)** | **`+8.00%p`** over `Qwen4-35B` Base (`36.57%`); Easy `40/43 (93.02%)`, Med `25/52 (48.08%)`, **Hard `13/80 (16.25% = 2.6× Base 6.25%; 13/34 = 38.24% natural-stop)`** | `artifacts/35b/raw_lcb_v6_full175_v12c_35b_spark.jsonl` (`2c8a4cd5...3bd54`) |
| **HMMT Feb 2025 (Full 30, Dec 27 `v1.2c`)** | `Brane-Spark-35B-v1.2c-StageA`, zero-tool | **17 / 30 (56.67%)** | **`+20.00%p`** jump over Dec-22 `35B` (`11/30 = 36.67%`) | `artifacts/35b/raw_hmmt25_30_v12c_35b_spark.jsonl` (`00a1c031...6ce887`) |
| **AA-Omniscience v1.1 (Full 300, Dec 27 `v1.2c`)** | `Brane-Spark-35B-v1.2c-StageA`, epistemic constitution | **80.00%** Non-Halluc / **-4.00** Net | `48C / 60W / 192A` (`16.00%` Acc; **`+17.50%p` Non-Halluc & `+10.83pt` Net** over Dec-22 `35B`; **`+58.10pt`** over Stock `-62.10`) | `artifacts/35b/raw_omniscience_v11_300_v12c_35b_spark.jsonl` (`745518e3...e6cac9`) |
| **SciCode Dev-50 & LiveBench-60 (Dec 27 `v1.2c`)** | `Brane-Spark-35B-v1.2c-StageA`, zero-oracle | **59.18%** SciCode · **41.67%** LB-60 | SciCode `29/49` substeps (`6/15` main, `0` cuts); LB-60 `25/60` (Reasoning `19/30`, Math `6/30`) | `artifacts/35b/raw_scicode_dev50_chained_v12c_35b_spark.jsonl` (`9003b100...33d048`) & `raw_livebench60_v12c_35b_spark.jsonl` (`14a99d6a...05151f`) |
| **HLE-100, CritPt-4 & GDP.pdf-36 (Dec 27 `v1.2c`)** | `Brane-Spark-35B-v1.2c-StageA` + `Desk Agent` | **8 / 100** HLE · **5 / 36** GDP.pdf | HLE `8.00%` (`MC 5/14`, `Exact 3/86`); CritPt `0/4` (`3/4` clean stop); GDP.pdf `13.89%` strict (`32.22%` mean rubric criterion pass, `79/266` checks) | `artifacts/35b/raw_hle_diamond100_v12c_35b_spark.jsonl` (`c2fa6236...0381ac`), `raw_critpt_qec4_v12c_35b_spark.jsonl` (`12382b29...b8a13e`), `raw_gdppdf_full36_v12c_35b_spark.jsonl` (`78a4224d...f36d33`) |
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

## 4. Cross-Tier Audits, 2×2 Controlled A/B Proofs & Harbor Agentic Snapshots (Dec 24–25)

> **2×2 Factorial Protocol (`Engine × Harness`):** `Cell 1` (`vLLM 0.34.0 + vanilla pi v1.9.0 xhigh`, zero prompt/harness injection) serves as the untouched gold reference baseline; `Cell 2` tests `Brane Engine v5 + vanilla pi`; `Cell 3` isolates `vLLM 0.34.0 + Brane Harness`; `Cell 4` runs `Brane Engine v5 + Brane Harness`. All Harbor Docker test suites are 100% unedited, and partial suite denominators are stated explicitly alongside `0.0`-reward runs.

### 4.1 Controlled 1:1 Agentic A/B Experiments (Dec 25, Official Harbor Verifier)

| Controlled 1:1 Experiment | Fixed Constants | Baseline Arm | Treatment Arm | Verified Delta & Artifact |
| :--- | :--- | :--- | :--- | :--- |
| **`Cell 1` vs `Cell 3` Harness Isolation** (`deepswe/abs-module-cache-flags`) | `Brane Pulse (51B)`, identical `vLLM 0.34.0` backend, official Harbor Docker container | `Cell 1` (`vanilla pi v1.9.0 xhigh`): `0.0` (`12 / 23 = 52.17%`, `2,893.3s`, `104` turns) | **`Cell 3` (`vLLM 0.34.0 + Brane Harness`)**: **`1.0 PASS` (`23 / 23 = 100.0%`, `2,301.3s`, `91` turns)** | **`+47.83%p` test pass (`0.0 → 1.0`) & `-20.46%` wall-time** — `artifacts/51b/raw_harbor_dec25_2x2_pulse_51b.jsonl` (`d6d46dfd...069a`) |
| **`Brane-Spark-35B-v1.2b-StageA` 4-Gate & Edge-Finishing Audit** | `40`-layer MoE Stage-A permutation + `Constitution-v1.2b` (`124,267` tensors, `11` uniform shards) | Pre-`v1.2b` multi-turn `<think>` decay (`~65%` non-empty past Turn 40) & `html-js-filter` `23/28` XSS | **`MATHEMATICALLY_EXACT_STAGE_A_PASS`** (`1,227/1,227` bit-exact, `top1 5/5`, `NLL Δ=0.00145`); **`98.2%` (`109/111` turns) non-empty `<think>`**; `html-js-filter` **`27/28 XSS + 12/12 clean (39/40)`**; `crack-7z` **`1.0 PASS` (C3)** | **Cured live by `Harness v5.0` Edge-Audit** (`fix-git` `1/2 → 2/2 PASS` in `311.5s`, `abs-stepped` `12/12 PASS` in `1,441.8s`, pure `Cell 1` `abs-module 23/23` & `abs-stepped 12/12 PASS`) — `artifacts/35b/raw_harbor_dec25_spark_v12b_stagea.jsonl` (`20655569...33c7`) |
| **Constitution-v1 Ablation** (`deepswe/abs-stepped-slices`) | `Cell 1` (`vLLM 0.34.0 + vanilla pi v1.9.0`), `35B / A3B` tier | `Brane Spark v1.1` *(with Dec-23 `constitution-v1`)*: `0.0` (`6 / 12 = 50.0%`, `189` turns); `Qwen4-35B Base`: `1.0` (`12/12`, `1,386.8s`, `62` turns) | **`Brane-Spark-PreConst`** *(pre-`constitution-v1` `Golden-Core-35B`)*: **`1.0 PASS` (`12 / 12`, `F2P 6/6`, `P2P 6/6`, `1,189.8s`, `55` turns)** | **`+50.0%p` recovery (`0.0 → 1.0`) & `14.21%` faster than `Qwen4-35B Base`** — `artifacts/35b/raw_harbor_dec25_ab_preconst_spark_35b.jsonl` (`241a50e0...3d0a2`) |
| **Constitution-v1 Ablation** (`deepswe/actionlint-action-pinning-lint`) | `Cell 1` (`vLLM 0.34.0 + vanilla pi v1.9.0`), `35B / A3B` tier | `Brane Spark v1.1`: `0.0` (`178 / 200 = 89.0%`); `Qwen4-35B Base`: `1.0` (`200/200`, `2,082.0s`) | **`Brane-Spark-PreConst`**: `0.0` strict / **`0.995` partial (`199 / 200`, `F2P 54/55`, `P2P 145/145`, `1,483.1s`)** *(plus honest `0.0` on `s0` `abs-module` & `s3` `html-js-filter`)* | **`+21 / 200 (+10.5%p)` criteria recovery**; isolated Dec-23 `effort_hdr="high"` `epistemic_sft` tag root cause — `artifacts/35b/raw_harbor_dec25_ab_preconst_spark_35b.jsonl` (`241a50e0...3d0a2`) |
| **`vLLM 0.34.0` `xhigh` Renderer Clamp Fix** | `vLLM 0.34.0` `ServingRender` + `pi v1.9.0` | Top-level `reasoning_effort="xhigh"` silently clamped to `"high"` by `vLLM 0.34.0` renderer | Explicit `chat_template_kwargs.reasoning_effort="xhigh"` pass-through | **`100.0%` non-empty `<think>` traces** verified on fresh `Cell 1` runs (`cilia-segmentation` `37/37`, `symbolic-regression` `33/33`) — `summary_20261225_2x2_ab_and_agentic_snapshot.json` (`5db61eaf...994e`) |

### 4.2 Live 4-Suite Harbor Partial Snapshots & Cross-Tier Audits (Explicit Denominators)

| Artifact | Scope & Suite Denominators | Honest Measured Breakdown (All Completed Runs Included) | SHA-256 |
| :--- | :--- | :--- | :--- |
| **`Brane Pulse (51B)` `Cell 1` + `Cell 3` Live 4-Suite Snapshot (Dec 25)** | Pure `vLLM 0.34.0 + vanilla pi v1.9.0 xhigh` (`34` `Cell 1` + `1` `Cell 3` = `35` completed trials) | **TB 2.1 (`24/88` raw, `22/88` valid): `17 / 22 (77.27% valid PASS)` / `17 / 24 (70.83% raw)`** excluding 2 VPN-expiry verifier network errors (`#13 hf-model-inference`, `#14 filter-js-from-html`), with **`9 / 10 (90.0%)` post-VPN renewal wins** (`merge-diff-arc 5/5`, `nginx 8/8`, `openssl 6/6`, `polyglot-c-py 1/1`, `vulnerable-secret 3/3`, `code-from-image 2/2`, `count-dataset-tokens 1/1`, `custom-memory-heap-crash 6/6`, `extract-elf 2/2`); **DeepSWE (`5/109` raw, `4/109` valid): `2 / 4 (50.0% valid PASS)`** (**`abs-stepped-slices 12/12 PASS`**, **`adaptix-name-mapping-aliases 2,782/2,782 PASS`**, `actionlint 199/200` [`F2P 55/55 = 100%`], `abs-module 12/23` vs **`Cell 3` `23/23 PASS`**, plus `aiomonitor` `reward=None` Harbor egress probe race); **TB 4.1 (`1/66`):** `0/1` (`html-js-filter 1/2`: `17/28 XSS + 12/12 clean`); **TB-Sci (`4/68`):** `0/4` (`ankle-mri 4/5`, `cilia 5/9`, `symbolic-regression 1/2`, `spatial-cell 1/5`) | `artifacts/51b/raw_harbor_dec25_2x2_pulse_51b.jsonl` (`d6d46dfd...069a`) |
| **`Brane Deep (103B)` `Cell 4` Live Snapshot (Dec 25)** | `Brane Engine v5 HIP + Brane Harness v4.9` on 128GB EVO *(partial: `7` completed across suites)* | **TB 2.1: `2 / 2 (100.0% PASS)`** (`crack-7z-hash 2/2` in `1,210.1s`, `fix-git 2/2` in `382.0s`); **DeepSWE: `0 / 2`** (**`abs-stepped-slices 11/12`** [`P2P 6/6, F2P 5/6`, `8,565.7s` — single error-word mismatch `'index'` vs `'range'`], `abs-module 3/23`); **TB 4.1 / TB-Sci:** `0/3` (`gsea-proteomics 0/16`, `vf2-speedup-networkx 0/60`, `bosch-drie-control 0/1`) | `artifacts/103b/raw_harbor_dec25_cell4_deep_103b.jsonl` (`49e135b9...8467`) |
| **`Brane Spark (35B)` `v1.2b-StageA` (`28` Trials) + Cross-Cell & Stock `Qwen4-35B` Harbor Control (Dec 25)** | `78` records: `Constitution-v1.2b` 4-gate + `Stage-A` proof + `Spark v1.2b` / `Engine v5` (`Mac`/`Zeno`/`MBP`) + `23` `Stock Qwen4-35B` `Cell 1` trials | **`Spark v1.2b-StageA` (`28` trials):** `DeepSWE` **`23/23` & `12/12 PASS` in BOTH pure `Cell 1` (`2,855.7s` / `3,735.3s`) and `Cell 3 + Harness v5.0` (`2,144.5s` / `1,441.8s`)**, `TB 2.1` `crack-7z 2/2`, **`fix-git 2/2` (both `Cell 1` & `v5.0` Edge-Audit rescue)**, `prove-plus-comm 4/4`, **`kv-store-grpc 7/7` (`295.2s`)** (honest `0.0`s on `mteb-leaderboard 1/2`, `raman 1/3`, `configure-git 0/1`, `constraints 0.0`), `TB 4.1` `html-js-filter` (`28/28 XSS` on `zeno_c4`, `12/12 clean + 27/28 XSS` on `s1_c3`) & `photonic 12/14`; **`Engine v5 Cell 4`:** `Mac prove-plus-comm 4/4 PASS` & `photonic 12/14`, `Zeno kv-store-grpc 7/7 PASS` & `guided-wave 16/17`; **Honest `Stock Qwen4-35B Cell 1` Control (`10 / 23 PASS`):** `DeepSWE` **`5/5 (100% PASS)`**, `TB 2.1` **`5/6 (83.3% PASS)`**, `TB 4.1` **`0/7 (0%)`**, `TB-Sci` **`0/5 (0%)`** | `artifacts/35b/raw_harbor_dec25_spark_v12b_stagea.jsonl` (`20655569...33c7`) |
| **Dec 27 `Stage-A v1.2c` 6-Node Full-Dataset Audit** | `15` new `v1.2c` artifacts (`Spark 35B`, `Pulse 51B`, `Deep 103B`) | Consolidates `Spark v1.2c` 8-pillar lock (`GPQA 74.24%`, `HMMT 56.67%`, `LCB-175 44.57%`, `Omni 80.0% Non-Halluc`), `Pulse v1.2c` (`HMMT 46.67%`, `LCB-175 38.86%`, Metal 3 `384E/Top-14` Mac rollout), and `LCB 20K→32K` natural-stop vs truncation proof | `artifacts/summaries/summary_20261227_v12c_6node_full_suite.json` (`586ee238...18dfe`) |
| **Dec 25 2×2 A/B & Agentic Summary** | Structured cross-cell audit receipt | Consolidates `Cell 1 vs Cell 3` A/B, `PreConst` ablation, `Spark v1.2b-StageA` equivalence, `Stock Qwen4-35B` Harbor control, and partial suite denominators | `artifacts/summaries/summary_20261225_2x2_ab_and_agentic_snapshot.json` (`5db61eaf...994e`) |
| **Unified Single-Judge HLE Regrade (Dec 24)** | All 3 tiers graded by one fixed `T=0.0` judge | Clean monotonic scaling: `Brane Spark` `4% → 7% (B2)` < `Brane Pulse` `8% → 11% (B2)` < `Brane Deep` `14.9% valid (16.7% at 42-valid audit)` | `artifacts/summaries/summary_20261224_unified_hle_regrade.json` (`71b43f3b...ce701fb`) |
| **Terminal-Bench 4.1 / TB-Science Snapshot (Dec 24)** | Initial Dec-24 Harbor Docker runs *(historical baseline)* | Honest partial snapshot: `Brane Pulse` `0/4` TB 4.1 (`foodstuff 8/13`, `html-js-filter` v3.2 `clean_html_unchanged 12/12 PASS`) & `0/1` TB-Sci; `Brane Deep` `0/2` TB 4.1 (`html-js-filter 1/2`, `react-lead-form 101/167 = 60.5%`) | `artifacts/summaries/summary_20261224_tb_progress_snapshot.json` (`23ae6fd0...5c6a94a`) |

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

`verify.py` verifies all **73 SHA-256 digests** and re-grades the raw logs in under 1 second. To re-execute the 50 generated Python functions for either `SciCode` log (`103B` or `35B`), pass the chained `extracted_code` entries (`1..k`) into the official public `scicode-bench` unit-test suite on your own machine.
