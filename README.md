# Brane Evaluation Artifacts (`brane-ailab`)

Unedited full-population evaluation logs and a standalone zero-dependency SHA-256 verifier (`python3 verify.py`) for **Brane-Spark-35B-v1.2c** (`35B` total / `3B` active MoE, NVFP4 + native Vision, single 32GB+ local GPU), derived from `Qwen4-35B-A3B`.

> **Repository Hygiene & Methodological Policy (Updated 2026-12-28)**
> - Active flagship artifacts (`artifacts/spark-35b-v1.2c/`) contain **100% completed full-population `Pass@1` runs ONLY** — zero cherry-picked single tasks, zero partial/mid-run scores in headline tables, and zero mismatched token-budget subtractions.
> - **Strict No-Agent vs. Agentic Separation**: Single-shot `vLLM` API evaluations (Section 1A, where no agent loop or `pi` is used) are separated from multi-turn workspace/harness ablations (Section 1B).
> - **Exact Benchmark Identity (`Business Bench — Desk`)**: Multi-turn office & document deliverables in Section 1B evaluate the public **Business Bench — Desk** benchmark (`erphq/business-bench`, `scoring/frozen-v7` + LibreOffice `bench-recalc` workbook formula evaluation, `187` tasks total = `36` Document & Scanned PDF split + `151` Office, Spreadsheet & Operations split), and are never conflated with proprietary Artificial Analysis `AA-Briefcase` or `GDPval` benchmarks.
> - **External Scores as Reference Only**: Published **Artificial Analysis v5.0.2 (Dec 2026)** public figures use external prompts, token caps, and judges; they are shown strictly for orientation and are never substituted as local `Cell A` baselines to compute model or harness deltas.
> - All historical, pre-`v1.2c`, `103B`/`51B` research preview, `AIME`, `Maj@3`, and early truncated logs are archived unchanged in [`archive/legacy/`](archive/legacy/).

## Brane Model Lineup

| Model | Total / Active Params | Target Local Hardware | Release Status |
| :--- | :---: | :--- | :---: |
| **Brane Spark (`v1.2c`)** | **`35B` / `3B`** | **Single 32GB+ GPU / Workstation** | **Available Now** |
| **Brane Pulse** | `51B` / `5.2B` | Single 64GB–96GB Local Node | *Coming Soon* |
| **Brane Deep** | `103B` / `9B` | Single 128GB Local Node | *Coming Soon* |

## 1A. Direct Single-Shot API Benchmarks (`vLLM` Only · No Agent / No `pi`)

Every **Brane Spark** figure below is evaluated directly against the raw `vLLM` `/v1/chat/completions` API (`Pass@1`, **zero agent loop, zero `pi`, zero external harness**) and verified byte-for-byte via `python3 verify.py`.

| Single-Shot Benchmark (Full Split & Unit) | **Brane Spark (`vLLM` Direct `Pass@1`)** | External Reference Only *(AA v5.0.2 Public · Diff. Protocol)* | Verified Raw Artifact & SHA-256 |
| :--- | :---: | :--- | :--- |
| **GPQA Diamond** *(N=198, Physics 87.2%)* | **74.24%** *(147/198)* | Qwen4-35B: 74.2%* · DeepSeek V4.1: 88.4% | `raw_gpqa_diamond198_v12c_35b_spark.jsonl` (`8f29351fdf7f`) |
| **AA-Omniscience — Non-Hallucination** *(N=300)* | **80.00%** *(240/300)* | Qwen4-35B: ~19%** · GLM-5.3: 61.1% · DS V4.1: 35.8% | `raw_omniscience_v11_300_v12c_35b_spark.jsonl` (`745518e3e4c9`) |
| **AA-Omniscience — Net Score** *(Correct − Incorrect)* | **-4.00%** *(48C / 60I / 192A)* | Qwen4-35B: -62.1% · DeepSeek V4.1: -12.4% | `raw_omniscience_v11_300_v12c_35b_spark.jsonl` (`745518e3e4c9`) |
| **HMMT Feb 2025** *(N=30, Olympiad Math)* | **60.00%** *(18/30)* | — | `raw_hmmt25_30_v12c_35b_spark.jsonl` (`4f535ed1b87e`) |
| **SciCode — Chained Substeps** *(49 Evaluated)* | **59.18%** *(29/49)* | *(AA reports Main-Problem unit below)* | `raw_scicode_dev50_chained_v12c_35b_spark.jsonl` (`9003b100eddd`) |
| **SciCode — Main Problems** *(15 Main, Chained)* | **40.00%** *(6/15)* | Qwen4-35B: 38.0% · DeepSeek V4.1: 46.5% | `raw_scicode_dev50_chained_v12c_35b_spark.jsonl` (`9003b100eddd`) |
| **LiveCodeBench v6** *(N=175, 22K–32K Budget)* | **44.57%** *(78/175)* | Qwen4-35B: 36.6%† · DeepSeek V4.1: 49.5% | `raw_lcb_v6_full175_v12c_35b_spark.jsonl` (`2c8a4cd5828d`) |
| **LiveBench** *(N=60: Reason 19/30 · Math 6/30)* | **41.67%** *(25/60)* | Qwen4-35B: 48.5% · DeepSeek V4.1: 68.2% | `raw_livebench60_v12c_35b_spark.jsonl` (`14a99d6a18b9`) |
| **HLE-Diamond (Text-100 Subset)** *(N=100)* | **9.00%** *(9/100)* | Qwen4-35B: 11.1%‡ *(Full 2,500 Multimodal)* | `raw_hle_diamond100_v12c_35b_spark.jsonl` (`c5651c35f1de`) |

## 1B. Controlled Agentic & Multimodal Workspace Ablation *(Same Model · Same Environment)*

Multi-turn workspace and tool-use evaluations are isolated below on **Business Bench — Desk** (`erphq/business-bench`, official `scoring/frozen-v7` + LibreOffice `bench-recalc` workbook formula evaluation) so that **inference-time verification harness effects** are measured strictly against the **same model weights under the identical serving backend** (`Spark vLLM`, Native 27-layer Vision ON, `T=0.0, presence_penalty=0.15`), rather than subtracted against external public baselines.

| Business Bench — Desk Suite (`erphq/business-bench`) | Baseline Agent *(vLLM + Standard Loop, No Critic)* | **+ Brane Harness** *(+ Clean-Room Critic v5)* | Controlled Harness Effect *(Same Weights)* | Verified Raw Artifact & SHA-256 |
| :--- | :---: | :---: | :---: | :--- |
| **Business Bench — Desk (Doc & Scan Split, N=36 of 187) — Strict Task Pass** *(25/36 Scanned)* | **55.56%** *(20/36)* | **58.33%** *(21/36)* | **+2.78%p** *(0 false-veto regressions)* | `raw_business_bench_desk_doc36_v12c_35b_spark_vision_cleanroom.json` (`0cf16f3d299f`) |
| **Business Bench — Desk (Doc & Scan Split, N=36 of 187) — Rubric Check Pass** *(266 Frozen-v7 Checks)* | **76.32%** *(203/266)* | **80.08%** *(213/266)* | **+3.76%p** *(+10 net rubric checks)* | `raw_business_bench_desk_doc36_v12c_35b_spark_vision_cleanroom.json` (`0cf16f3d299f`) |
| **Business Bench — Desk (Office & Ops Split, N=151 of 187) — Strict Task Pass** | **38.41%** *(58/151)* | **47.68%** *(72/151)* | **+9.27%p** *(0 false-veto regressions)* | `raw_business_bench_desk_ops151_v12c_35b_spark_vision_cleanroom.json` (`fb308f138351`) |
| **Business Bench — Desk (Office & Ops Split, N=151 of 187) — Rubric Check Pass** *(1001 Frozen-v7 Checks)* | **65.63%** *(657/1001)* | **73.33%** *(734/1001)* | **+7.69%p** *(+77 net rubric checks)* | `raw_business_bench_desk_ops151_v12c_35b_spark_vision_cleanroom.json` (`fb308f138351`) |
| **Business Bench — Desk (Full Track Total, N=187/187) — Strict Task Pass** | **41.71%** *(78/187)* | **49.73%** *(93/187)* | **+8.02%p** *(0 false-veto regressions)* | Combined `doc36` + `ops151` (`187/187`) |
| **Business Bench — Desk (Full Track Total, N=187/187) — Rubric Check Pass** *(1267 Frozen-v7 Checks)* | **67.88%** *(860/1267)* | **74.74%** *(947/1267)* | **+6.87%p** *(+87 net rubric checks)* | Combined `doc36` + `ops151` (`187/187`) |

*(Benchmark provenance note: `Business Bench — Desk` comprises `187` desk tasks total with planted ground-truth & executable `frozen-v7` acceptance checks, partitioned without overlap into the `36`-task Document & Scanned PDF split [`25/36` scanned visual inputs] and the `151`-task Office, Spreadsheet & Operations split. It is an open, reproducible benchmark distinct from proprietary Artificial Analysis `AA-Briefcase` / `GDPval` suites.)*

### Methodological & Unit Disclosures
- **`*` Parametric Knowledge Parity (`GPQA` / `SciCode Main`)**: `Brane-Spark-35B-v1.2c` retains the `3B`-active base model's parametric PhD science & main-problem capacity (`GPQA 74.24% = 147/198`; `SciCode Main 40.00%`).
- **`**` `AA-Omniscience` Mathematical Identity & Calibration**: For `Brane-Spark-35B-v1.2c` (`N=300`): `Correct = 48 (16.00%)`, `Incorrect = 60 (20.00%)`, `Abstained = 192 (64.00%)`, yielding `Non-Hallucination = 100% − 20.00% = 80.00%` and `Net = 16.00% − 20.00% = -4.00%`. Given published AA Base recall (`~18.9%`) and Net (`-62.1%`), Base incorrect rate is `~81%` (`Non-Hallucination ≈ 19%`); `Brane Spark` improves reliability primarily through calibrated abstention rather than extra parametric trivia recall.
- **`†` `LiveCodeBench v6` Token-Budget Hygiene**: `raw_lcb_v6_full175_v12c_35b_spark.jsonl` (`78/175 = 44.57%`) ran at 22K–32K Budget. Because an archived local Base log (`archive/legacy/qwen4_base/`) was capped at `4,096` tokens, it is excluded from matched `Cell A` delta claims; published AA v5.0.2 (`36.6%`) is shown solely as external reference.
- **`‡` `HLE-Diamond` Split Scope & Chemical Isomorphism Audit**: Published AA Base `11.1%` is evaluated on the full 2,500-item multimodal HLE set with frontier judge, whereas our committed artifact evaluates the 100-item text-only hard subset (`86` exact short-answer + `14` multiple-choice, `SE ≈ ±3.1%p`), including 1 Weisfeiler-Lehman-verified exact molecular graph SMILES isomorphism (`O1CCN(CCOCCN2CCOCC2)CC1` ≡ `C1CN(CCOCCN2CCOCC2)CCO1`, raw `8/100` exact-string log preserved in `archive/legacy/35b/`).

## 2. Active Full-Population Sweeps (In Progress — Auto-Published Upon 100% Completion)

To prevent cherry-picking or partial-denominator reporting, the following full-suite runs are executing under frozen protocols and are committed with raw logs & SHA-256 digests only upon 100% completion:
- **Section 1A Zero-Truncation Refresh (`HMMT Feb 2025`, `GPQA Diamond`, `LiveBench`, `LiveCodeBench v6`, `HLE-Diamond` at 32K–64K, `pp=0.15`, `T=0.0`)**
- **Terminal-Bench 4.1 & Terminal-Bench Science (frozen `Brane Harness v6.2` full-suite & matched `Cell A` baseline runs)**

## 3. Standalone Cryptographic Verification

```bash
python3 verify.py
```

`verify.py` validates every active file's exact **SHA-256 hash**, **row count**, and **re-computed pass/grade totals** with zero third-party dependencies.

## 4. Archive

Historical `Brane-Deep-103B`, `Brane-Pulse-51B`, `v1.2b`, `M3v2`, `AIME 2025`, `Maj@3`, early 4K-capped base logs, and intermediate snapshots are preserved unchanged in [`archive/legacy/`](archive/legacy/).
