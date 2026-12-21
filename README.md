# Brane Single-Node Raw Evaluation Artifacts (`brane-ailab`)

Unedited raw model outputs and a zero-dependency standalone SHA-256 + answer verifier for **Brane-35B-A3B** (`35B` total / `3B` active sparse MoE, running on a single **32GB GPU**) and **Brane-103B-A9B** (`103B` total / `9B` active sparse MoE, running on a single **128GB unified-memory node**), both refined from `Qwen4-35B-A3B`.

## Scope & Honest Framing

- **What this repository proves:** Every metric below is backed by unedited, zero-oracle raw generation logs (`prompt`, full `<think>` reasoning trace, extracted answer or Python code, token count, and latency) committed byte-for-byte with SHA-256 integrity checks.
- **Note on Artificial Analysis v5.1:** Official AA v5.1 composite scores include proprietary office and agentic suites (`AA-Briefcase`, `FrontierCode-AA`, etc.) that third parties cannot reproduce locally. Any composite index projections discussed alongside these benchmarks are local proxy estimates anchored to vanilla `Qwen4-35B-A3B` (`24` on AA v5.1) across reproducible public pillars—not official AA v5.1 leaderboard certifications.

## 1. Brane-103B-A9B (`103B` / `A9B`, Single 128GB Local Node)

| Benchmark | Protocol | Final Score | Key Breakdown | Raw Artifact & SHA-256 |
| :--- | :--- | :--- | :--- | :--- |
| **AIME 2025 (Full 30)** | `AIME I + II`, zero-tool | **22 / 30 (73.33%)** | `11/15` AIME I, `11/15` AIME II (`22/27 = 81.48%` on natural `stop`) | `artifacts/raw_aime2025_30.jsonl` (`1874c379...9dfed`) |
| **SciCode (Dev-50)** | Zero-oracle chained AST | **7 / 15 (46.67%)** main | **24 / 49 (48.98%)** evaluated substeps (`0` cuts; `51.4` upstream GT TLE) | `artifacts/raw_scicode_dev50.jsonl` (`f23973c1...a0aff`) |

## 2. Brane-35B-A3B (`35B` / `A3B`, Single 32GB Local GPU)

| Benchmark | Protocol | Final Score | Key Breakdown | Raw Artifact & SHA-256 |
| :--- | :--- | :--- | :--- | :--- |
| **SciCode (Dev-50)** | Zero-oracle chained AST | **30 / 49 (61.22%)** substeps | **6 / 15 (40.00%)** full main problems (`0` cuts, only `4` runtime errors) | `artifacts/35b/raw_scicode_dev50_35b.jsonl` (`ef38a928...e5457`) |
| **LiveBench (60)** | `Reasoning 30 + Math 30` | **34 / 60 (56.67%)** | **Reasoning `27 / 30` (90.00%)**, Math `7 / 30` (`23.33%`), `0` cuts | `artifacts/35b/raw_livebench60_35b.jsonl` (`1ae8c880...db849`) |
| **HMMT Feb 2025 (30)** | Full 30, zero-tool | **9 / 30 (30.00%)** | `11 / 30 (36.67%)` when normalizing `\dfrac` to `\frac` | `artifacts/35b/raw_hmmt25_30_35b.jsonl` (`380c229a...7e8d9`) |
| **HLE-Fast-20 (20)** | 20-item slice, zero-tool | **2 / 20 (10.00%)** | `0` context cuts | `artifacts/35b/raw_hle_fast20_35b.jsonl` (`5ca6f1b4...3ed73`) |

## Quick Verification (Zero External Dependencies)

```bash
python3 verify.py
```

`verify.py` verifies all 6 SHA-256 digests and re-grades `AIME 2025 (30)`, `LiveBench (60)`, `HMMT Feb 2025 (30)`, and `HLE-Fast-20 (20)` directly from raw model outputs in under 1 second. To re-execute the 50 generated Python functions for either `SciCode` log (`103B` or `35B`), pass the chained `extracted_code` entries (`1..k`) into the official public `scicode-bench` unit-test suite on your own machine.
