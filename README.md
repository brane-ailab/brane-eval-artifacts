# Brane Single-Node (128GB) Raw Evaluation Artifacts (`brann-ailab`)

Unedited raw model outputs and standalone SHA-256 verification script for **Brane-103B-A9B** (`103B` total / `9B` active sparse MoE, refined and expanded from `Qwen4-35B-A3B`) running locally on a single 128GB unified-memory node.

## Scope & Honest Framing

- **What this repository proves:** Every metric below is backed by unedited, zero-oracle raw generation logs (`prompt`, full `<think>` reasoning trace, extracted answer or Python implementation, token count, and per-item latency) committed byte-for-byte with pre-published SHA-256 digests.
- **Note on Artificial Analysis v5.1:** Official AA v5.1 composite scores incorporate proprietary office and agentic suites (`AA-Briefcase`, `FrontierCode-AA`, etc.) that third parties cannot reproduce locally. Composite projections discussed alongside these runs are local proxy estimates anchored to vanilla `Qwen4-35B-A3B` (`24` on AA v5.1) across reproducible public benchmarks—not official AA v5.1 leaderboard certifications.

## Verified Single-Node Results Included Here

| Benchmark | Protocol | Final Score | Key Breakdown | Raw Artifact SHA-256 |
| :--- | :--- | :--- | :--- | :--- |
| **AIME 2025 (Full 30)** | `AIME I + II`, zero-shot | **22 / 30 (73.33%)** | `11/15` AIME I, `11/15` AIME II (`22/27 = 81.48%` on natural `stop`) | `1874c37913e82a07e113259090525ec42264f975cc166f6955c51815f979dfed` |
| **SciCode (Dev-50)** | Zero-oracle chained AST | **7 / 15 (46.67%)** main | **24 / 49 (48.98%)** evaluated substeps (`0` context cuts; `51.4` upstream GT TLE) | `f23973c1341c755a363ceb5282b455a28d5b4d90d002e94c5381758deeba0aff` |

## Quick Verification (Zero Dependencies)

```bash
python3 verify.py
```

To independently re-execute every generated Python implementation in `artifacts/raw_scicode_dev50.jsonl` against the official `SciCode` test suite, feed each problem's chained `extracted_code` entries (`1..k`) directly into the public `scicode-bench` AST unit-test runner on your own machine.
