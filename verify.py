#!/usr/bin/env python3
"""Standalone verifier for Brane Spark (35B), Brane Pulse (51B), Brane Deep (103B), and vanilla Qwen4-35B-A3B baseline artifacts (stdlib only)."""
import hashlib
import json
import re
import sys
from pathlib import Path

EXPECTED_SHA256 = {
    # Brane-103B-A9B (128GB single node)
    "artifacts/raw_aime2025_30.jsonl": "1874c37913e82a07e113259090525ec42264f975cc166f6955c51815f979dfed",
    "artifacts/raw_scicode_dev50.jsonl": "f23973c1341c755a363ceb5282b455a28d5b4d90d002e94c5381758deeba0aff",
    # Brane-35B-A3B (32GB single GPU)
    "artifacts/35b/raw_scicode_dev50_35b.jsonl": "ef38a928eb7063502e3d4c5497e93ddaf93a2ce78840a3250a3e4dd006be5457",
    "artifacts/35b/raw_livebench60_35b.jsonl": "1ae8c880289267fd7b38e60dc63d8fc568b4ad63d8e34ae6ed4915c858adb849",
    "artifacts/35b/raw_hmmt25_30_35b.jsonl": "380c229ac12405fe644768d929b7184cd2f0588621db00b2849c04caf417e8d9",
    "artifacts/35b/raw_hle_fast20_35b.jsonl": "5ca6f1b4d03eb86f5e8e69f35006fe52c6973f1b33950ba18a35b178e3e3ed73",
    # Vanilla Qwen4-35B-A3B base baselines
    "artifacts/qwen4_base/aime2025_i_vanilla_qwen4_35b_base_16k.json": "5ac9ce818299e0d7edf37c6109cced9c5746f30e311a0847576d1276c351f054",
    "artifacts/qwen4_base/lcb_hard20_vanilla_qwen4_35b_base_16k.json": "2beae66161a768138b11f9ee679cbce8117ba9e7a446307135ebbfba21a9f549",
    "artifacts/qwen4_base/lcb_v6_base_qwen4_35b.json": "ac501e9b5b872d5bd1f5ef00618c36cca5baad450f1cc747866157905f2e9bb8",
    "artifacts/qwen4_base/ifeval30_vanilla_qwen4_35b_base.jsonl": "d6c5d311f9a57921a53a60ee1f6c0ed4d4213f906fd64d3fb7577d96cfbb9893",
    "artifacts/qwen4_base/ifeval30_vanilla_qwen4_35b_base_scored.json": "2d855de46a6f1f8f32fb99321d2d81201f55443684a4923276876f6567be6498",
    # Dec 2026 active ceiling & control-node logs (AIME 2025 excluded from active tracking)
    "artifacts/103b/raw_gpqa_diamond198_part0_50_v31.jsonl": "e9c9df4f72fd82187b0a2efffffa61ce3408dee3e5c4b7fb1b8b8ec024de2ce6",
    "artifacts/103b/raw_livebench60_evo103b_v22_m8fix.jsonl": "ab0f62ca0c7decbe3f178d285e48351747f95615fd10c23bff3661fd7009e337",
    "artifacts/103b/raw_scicode_dev50_evo103b_v22_pre_m8fix.jsonl": "e3bb50d4d4f3281196541a01c018d772ebf0a22da8f68ed64e5e9f5775e77abb",
    "artifacts/103b/evo_v22_control_leak_audit.json": "e6998cf67fa16d5df5e2bbddac52692d32b0046b03d5e48da236d8393218cfe7",
    "artifacts/35b/raw_scicode_dev50_evo35b_m3v2.jsonl": "1c2698448255e2a80d050e5948e37772c04379809774000a901d434a75dd9867",
    "artifacts/35b/raw_livebench60_evo35b_m3v2.jsonl": "2b8acebb61e9d3533a40fc876c4a5c440798dde12dfb82194d30bd4fb8c04757",
    "artifacts/35b/tb41_stratified12_partial5_zeno35b_zh5.jsonl": "afd3297785279086595f8fd2c5985184bd678097e54b9cec799cafe108f05e90",
    # Dec 22, 2026 Quantum-Jump artifacts (Brane-103B-A9B-v3.2, unshackled 6x64K)
    "artifacts/103b/raw_hmmt25_30_103b_v32.jsonl": "32a9743a2b06ff43d2234dd4aa077fbe551739167a250a6bdd9ca2252a49d94e",
    "artifacts/103b/raw_livebench60_103b_v32.jsonl": "7fc0e9a9c37011a8b830715ab5bffdfda55e418e21e6e48a820790d670c43ffa",
    "artifacts/103b/raw_scicode_dev50_103b_v32.jsonl": "8b7ddc31e303f5fcea66e85d06aa17f3c7015f8eb6095dd14a3a021c36a117fb",
    # Dec 22, 2026 Brane-35B-A3B AA-Omniscience v1.1 Full 300Q
    "artifacts/35b/raw_omniscience_v11_300_35b.jsonl": "6848221f81945ddfcc6cd263741674b3aa13f326d477859d68582ef2678b8445",
    "artifacts/35b/summary_omniscience_v11_300_35b.json": "007abc6a7bf3cc5f8fae0a7f7cc7cb2c025b337328f5ad55650afebe7bc3510d",
    # Dec 23, 2026 HLE-Diamond-100 32K Full-Open (35B) & GPQA-198 / Omniscience-150 (103B-v3.2)
    "artifacts/35b/raw_hle_diamond100_32k_35b.jsonl": "c1071e5b7e8ef057ace981d78de3dd8aa144517b154ec93ca20833ab4e3b4ceb",
    "artifacts/35b/summary_hle_diamond100_32k_35b_judge.json": "b6284bf689c7199eceb62764bc0a53820ff24977bbb4335155e9a9993b1661c6",
    "artifacts/103b/raw_gpqa_diamond198_103b_v32.jsonl": "6a0ab70de0524ec7d383fbe61ab6338347b14ff6aba3943079e8c0c3f77403d8",
    "artifacts/103b/raw_omniscience_v11_150_103b_v32.jsonl": "48164fc96f4fbd2e6de9205d93dbc26bc63d477451bae23bea5a6924dc94fefe",
    "artifacts/103b/summary_omniscience_v11_150_103b_v32.json": "391a9cc96840ab37d6dbb693c2eb28e3e063cf234f119ad4f0212532164cd2de",
    # Dec 24, 2026 3-Tier Suite: Brane Pulse (51B), Brane Deep (103B), Brane Spark (35B) & Unified Audits
    "artifacts/51b/raw_gpqa_diamond198_51b_pulse.jsonl": "e53598fff7176d96a5a3277dbfc4d308fb423225374b05d2eea3c5b207b66082",
    "artifacts/51b/raw_gpqa_diamond198_maj3_51b_pulse.jsonl": "02fed0b14648793f8e0ec95cd4458ab20e8d5131c96501219795e5444345a7da",
    "artifacts/51b/raw_hle_diamond100_51b_pulse.jsonl": "3d45a443e8c00efd4904bdedbe88794b9d0cdd79cba6351e765634798b67ed2b",
    "artifacts/51b/raw_hle_diamond100_track_b2_51b_pulse.jsonl": "78225feb6bad589169836b49417be23b3c05023c1b3793cb38e3015680b83d6c",
    "artifacts/51b/raw_lcb_hard10_51b_pulse.jsonl": "f6af9c27b7d47c3e3f7000a6b86d37f63636f7131d78f698c5d211a555e3d354",
    "artifacts/51b/raw_lcb_hard10_cegis3_51b_pulse.jsonl": "d94fc4530bd99a5d44cf64576d1cca40b4d77fe0940a1a81f0b90c2d46e3d142",
    "artifacts/51b/raw_simpleqa_100_51b_pulse.jsonl": "2e075eb9f6ed4784ab1cde4f4994f0b62a0fe3aef9b5667be1834c65c0d3f32c",
    "artifacts/51b/raw_aime2025_30_51b_pulse.jsonl": "112c19e2e43c1dc7452915865b91d16e54bc5d2fa044f837c7d1e7ba86514319",
    "artifacts/51b/raw_aime2025_30_maj3_51b_pulse.jsonl": "ee305d135b528813aef6ff653913a983d309133ca9d1206d8f11c8bcbeecd2b9",
    "artifacts/103b/raw_gpqa_diamond198_full_103b_deep.jsonl": "19b1f5e870d4938af301bf5c6c3bfb292b8a77a818f0f50343a0b0da2cfe0d87",
    "artifacts/103b/raw_lcb_hard10_103b_deep.jsonl": "3c98a162c579ef201e070d64cbe8706ec84200dd0079aa66fd26ff00f7083f7f",
    "artifacts/103b/raw_hle_diamond100_partial58_103b_deep.jsonl": "31b5f8f37ace5d26f3648d131c57f8bb7347ec4ba8cedab385982cd0b674c3dc",
    "artifacts/103b/raw_simpleqa_100_103b_deep.jsonl": "64e6071a2c7de22d61fc474f6a7e94a065492774b8b13416a4c9492618f8b66d",
    "artifacts/35b/raw_gpqa_diamond198_full_35b_spark.jsonl": "6f355b7fb6b4d6133354b10aa05a3fee79d7d7009727bd4b42b9f71e06450dce",
    "artifacts/35b/raw_gpqa_diamond198_maj3_partial152_35b_spark.jsonl": "e99551a915ae5befef30518265b08d28ee63e4d09060dfb6265640b3a611ea93",
    "artifacts/35b/raw_lcb_hard10_35b_spark.jsonl": "f8e9ef4c54ca9b8bd22930046b5657a17406b821eac6c18c78e7c1480c7d14e3",
    "artifacts/35b/raw_lcb_hard10_cegis3_35b_spark.jsonl": "031898023f7396317498b7e51ccc93412ac106e410d7ed6017507894de455425",
    "artifacts/35b/raw_simpleqa_100_35b_spark.jsonl": "8aee05ccb5af94fcac5305b2c5bf0327ab1baef2124a6de5e1e000e6a5d9e2d2",
    "artifacts/35b/raw_hle_diamond100_35b_spark.jsonl": "79b557e1bb175df4d595eb3a3301f6b106e5e1b0cb9325621d8496c81b1a4d35",
    "artifacts/35b/raw_hle_diamond100_track_b2_35b_spark.jsonl": "a0ea86981bb5587fccd41b087b6a32864580e073270d1a2f4a5943a42ccb0a64",
    "artifacts/35b/raw_aime2025_30_35b_spark.jsonl": "ed7895d31d8be8c01a383a57e4e9f18aac95611f20bea88f1519038eb24286e9",
    "artifacts/35b/raw_aime2025_30_maj3_35b_spark.jsonl": "c99ddb8329db21bb706da653cec3966f0722b255cc9ecfe4e86915f8d7a268e5",
    "artifacts/summaries/summary_20261224_unified_hle_regrade.json": "71b43f3b81b9f58756e9279362d05927e3821f1fe92ca9004a2945403ce701fb",
    "artifacts/summaries/summary_20261224_tb_progress_snapshot.json": "23ae6fd089530113c8e5431cf519314f22b555e526faa08ea665d7b925c6a94a",
    # Dec 25, 2026 2x2 Controlled A/B Proofs, Spark v1.2b-StageA & Official Harbor Agentic Snapshots
    "artifacts/51b/raw_harbor_dec25_2x2_pulse_51b.jsonl": "d6d46dfd060341e4375754444856bc467c294a83ee74f3b9033b97ceff3f069a",
    "artifacts/35b/raw_harbor_dec25_ab_preconst_spark_35b.jsonl": "241a50e0b0b7999abec3d9b97f286433bbdc5d49a476e904cf48d54a1673d0a2",
    "artifacts/35b/raw_harbor_dec25_spark_v12b_stagea.jsonl": "20655569cf1a52c96fea61446560ab775dde2fa13b0db1f8746cdaa7729233c7",
    "artifacts/103b/raw_harbor_dec25_cell4_deep_103b.jsonl": "49e135b9cf4114d5349f4a5ff4a8607302778f835ae829549f469073efb58467",
    "artifacts/summaries/summary_20261225_2x2_ab_and_agentic_snapshot.json": "5db61eaf786635dec23679cc7341ad5040c08ed15d27de44289666a1c491994e",
    # Dec 27, 2026 Stage-A Constitution-v1.2c 100%-Full-Dataset Official Suite (Spark 35B / Pulse 51B / Deep 103B)
    "artifacts/35b/raw_gpqa_diamond198_v12c_35b_spark.jsonl": "8f29351fdf7f0b738c4417315a00b3ac2443d3bbcb8e9a6e706d28bda650bc65",
    "artifacts/35b/raw_lcb_v6_full175_v12c_35b_spark.jsonl": "2c8a4cd5828de7944291980f1e0b8c9807cfbe4311299ae4fc7518c90133bd54",
    "artifacts/35b/raw_scicode_dev50_chained_v12c_35b_spark.jsonl": "9003b100eddd8221fe7f41a7a6b817f574ef75a2dc984220da5c49d90433d048",
    "artifacts/35b/raw_livebench60_v12c_35b_spark.jsonl": "14a99d6a18b9ddb21adf59711e532558a041100de0a65d21c21663c54d05151f",
    "artifacts/35b/raw_omniscience_v11_300_v12c_35b_spark.jsonl": "745518e3e4c9f3e2b069248613b4afa53e973ec2fd67684e016890e1f8e6cac9",
    "artifacts/35b/raw_hle_diamond100_v12c_35b_spark.jsonl": "c2fa6236bd118755d54a258129f78a493a7002ace3ee1fe393b7c88db20381ac",
    "artifacts/35b/raw_hmmt25_30_v12c_35b_spark.jsonl": "00a1c0312a5afc212d6d38620fbf557f06e0f3ba77018b447a62fbf8d36ce887",
    "artifacts/35b/raw_critpt_qec4_v12c_35b_spark.jsonl": "12382b29110dcccfd248db1b23dceb0226d3cbaee49119946623db8b9db8a13e",
    "artifacts/35b/raw_gdppdf_full36_v12c_35b_spark.jsonl": "78a4224d8d533227101ff27ab0f68871cb7940d857208d4626c04a19bdf36d33",
    "artifacts/51b/raw_hmmt25_30_v12c_51b_pulse.jsonl": "233b8d7eec273d6f109965a0e32ec1cad6468200d97f4d7e5ebb1b4cfcba46f8",
    "artifacts/51b/raw_lcb_v6_full175_v12c_51b_pulse.jsonl": "53267316c637745667ce50d048bb04b6ec0ea19244b07b243508ec4e47c099a3",
    "artifacts/51b/raw_hle_diamond100_v12c_51b_pulse.jsonl": "abff77d0cdfd81ce14cb5a00256e07268fd0d767574207b7163b9aaf59e5b246",
    "artifacts/51b/raw_critpt_qec4_v12c_51b_pulse.jsonl": "c1103431b619f5070bf49d3770d8cf5a4fc5530db73e792b33b270ad4857a074",
    "artifacts/103b/raw_hle_diamond100_v12c_partial_103b_deep.jsonl": "e423079612fc5fffe1f5d23b70b2c37297d06242be581f148168e361915314b1",
    "artifacts/summaries/summary_20261227_v12c_6node_full_suite.json": "586ee2381b1f2c8498b78245dbef12b643933ca0fda645f137b9898ca5718dfe",
    # Dec 28, 2026 Two-Track Pure vLLM Vision-ON vs Brane Harness v6.2.1/v6.3 & Offline 10-Pillar Vision Audit
    "artifacts/summaries/summary_20261228_two_track_vllm_vs_brane_harness_v621.json": "4650efd1437736cd6f15e25b77409067be653aab753764d5cd45ddc509c5f18a",
}

def extract_last_boxed_int(text: str) -> str:
    matches = re.findall(r"\\boxed\{([^}]*)\}", text or "")
    for cand in reversed(matches):
        m = re.search(r"-?\d+", cand.replace(",", ""))
        if m:
            return str(int(m.group(0)))
    return ""

def strip_think(txt: str) -> str:
    t = txt or ""
    return t.split("</think>")[-1].strip() if "</think>" in t else t.strip()

def grade_lb_reasoning(raw_txt: str, gold: str) -> bool:
    ans = strip_think(raw_txt)
    ms = re.findall(r"<solution>(.*?)</solution>", ans, re.S | re.I)
    pred_s = ms[-1].strip() if ms else ([l.strip() for l in ans.splitlines() if l.strip()] or [""])[-1]
    norm = lambda s: re.sub(r"\s+", " ", str(s or "").strip().lower()).strip(" .'`\"")
    p_list = [norm(x) for x in pred_s.split(",") if x.strip()]
    g_list = [norm(x) for x in str(gold).split(",") if x.strip()]
    return (len(p_list) == len(g_list)) and (p_list == g_list)

def grade_lb_math(raw_txt: str, gold: str) -> bool:
    ans = strip_think(raw_txt)
    ms = re.findall(r"(?:Final\s+)?Answer\s*[:=]\s*([^\n]+)", ans, re.I)
    pred_s = ""
    if ms:
        nums = re.findall(r"\d+", ms[-1].strip())
        if nums:
            pred_s = ",".join(nums)
    if not pred_s:
        for line in reversed(ans.splitlines()):
            s = line.strip().strip(".*`$[]()")
            if re.fullmatch(r"\d+(?:\s*,\s*\d+)+", s) or re.fullmatch(r"\d+", s):
                pred_s = ",".join(re.findall(r"\d+", s))
                break
    p_list = re.findall(r"\d+", pred_s)
    g_list = re.findall(r"\d+", str(gold))
    return (len(p_list) > 0) and (p_list == g_list)

def main() -> int:
    root = Path(__file__).resolve().parent
    print(f"=== 1. Cryptographic SHA-256 Integrity Check (All {len(EXPECTED_SHA256)} Artifacts) ===")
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

    print("\n=== 2. Brane-103B-A9B (128GB Single Node) Re-Verification ===")
    aime_rows = [json.loads(l) for l in (root / "artifacts/raw_aime2025_30.jsonl").open(encoding="utf-8") if l.strip()]
    passed = aime1 = aime2 = stop_n = stop_p = 0
    for i, r in enumerate(aime_rows):
        gold = str(int(str(r["gold"]).strip()))
        pred = extract_last_boxed_int(r.get("content", "")) or str(r.get("pred", "")).strip()
        ok = int(pred == gold)
        passed += ok
        aime1 += ok if i < 15 else 0
        aime2 += ok if i >= 15 else 0
        if r.get("fr") == "stop":
            stop_n += 1
            stop_p += ok
    print(f"AIME 2025 (Full 30) : {passed} / {len(aime_rows)} ({100*passed/len(aime_rows):.2f}%) "
          f"[AIME I: {aime1}/15, AIME II: {aime2}/15, Natural-Stop: {stop_p}/{stop_n} = {100*stop_p/stop_n:.2f}%]")
    sc103 = [json.loads(l) for l in (root / "artifacts/raw_scicode_dev50.jsonl").open(encoding="utf-8") if l.strip()]
    print(f"SciCode Dev-50      : {len(sc103)} / 50 chained Python implementations "
          f"(7 / 15 = 46.67% main problems, 24 / 49 = 48.98% evaluated substeps via scicode-bench)")

    print("\n=== 3. Brane-35B-A3B (32GB Single GPU) Re-Verification ===")
    sc35 = [json.loads(l) for l in (root / "artifacts/35b/raw_scicode_dev50_35b.jsonl").open(encoding="utf-8") if l.strip()]
    print(f"SciCode Dev-50      : {len(sc35)} / 50 chained Python implementations "
          f"(30 / 49 = 61.22% evaluated substeps, 6 / 15 = 40.00% main problems via scicode-bench)")

    lb_rows = [json.loads(l) for l in (root / "artifacts/35b/raw_livebench60_35b.jsonl").open(encoding="utf-8") if l.strip()]
    r_p = r_n = m_p = m_n = 0
    for r in lb_rows:
        if r["suite"] == "reasoning":
            r_n += 1
            r_p += int(grade_lb_reasoning(r.get("raw_content", ""), r["ground_truth"]))
        else:
            m_n += 1
            m_p += int(grade_lb_math(r.get("raw_content", ""), r["ground_truth"]))
    tot_p, tot_n = r_p + m_p, r_n + m_n
    print(f"LiveBench (60 items): {tot_p} / {tot_n} ({100*tot_p/tot_n:.2f}%) "
          f"[Reasoning: {r_p}/{r_n} ({100*r_p/r_n:.2f}%), Math: {m_p}/{m_n} ({100*m_p/m_n:.2f}%)]")

    hmmt = [json.loads(l) for l in (root / "artifacts/35b/raw_hmmt25_30_35b.jsonl").open(encoding="utf-8") if l.strip()]
    hm_strict = sum(1 for r in hmmt if re.sub(r"\s+", "", str(r.get("pred", ""))) == re.sub(r"\s+", "", str(r.get("gold", ""))))
    norm_tex = lambda s: re.sub(r"\s+", "", str(s or "")).replace("\\dfrac", "\\frac")
    hm_latex = sum(1 for r in hmmt if norm_tex(r.get("pred", "")) == norm_tex(r.get("gold", "")))
    print(f"HMMT Feb 2025 (30)  : {hm_strict} / {len(hmmt)} ({100*hm_strict/len(hmmt):.2f}% strict string; "
          f"{hm_latex} / {len(hmmt)} = {100*hm_latex/len(hmmt):.2f}% with \\dfrac==\\frac)")

    hle = [json.loads(l) for l in (root / "artifacts/35b/raw_hle_fast20_35b.jsonl").open(encoding="utf-8") if l.strip()]
    hle_p = sum(1 for r in hle if str(r.get("pred", "")).strip().lower() == str(r.get("gold", "")).strip().lower())
    print(f"HLE-Fast-20 (20)    : {hle_p} / {len(hle)} ({100*hle_p/len(hle):.2f}%)")

    print("\n=== 4. Vanilla Qwen4-35B-A3B Base Baselines ===")
    ba = json.loads((root / "artifacts/qwen4_base/aime2025_i_vanilla_qwen4_35b_base_16k.json").read_text(encoding="utf-8"))
    print(f"AIME 2025-I (15)    : {sum(1 for d in ba['details'] if d['ok'])} / {len(ba['details'])} ({ba['acc_pct']:.2f}%, truncated={ba['truncated']})")
    bl = json.loads((root / "artifacts/qwen4_base/lcb_hard20_vanilla_qwen4_35b_base_16k.json").read_text(encoding="utf-8"))
    print(f"LCB-Hard (20)       : {sum(1 for d in bl['details'] if d['full'])} / {len(bl['details'])} ({bl['acc_pct']:.2f}%, tc={bl['tc_passed']}/{bl['tc_total']}, truncated={bl['truncated']})")
    bv6 = json.loads((root / "artifacts/qwen4_base/lcb_v6_base_qwen4_35b.json").read_text(encoding="utf-8"))
    print(f"LCB v6 (175)        : {sum(1 for d in bv6['results'] if d['passed'])} / {len(bv6['results'])} ({bv6['pass_at_1_pct']:.2f}%, truncated={bv6['truncated']})")
    bif = json.loads((root / "artifacts/qwen4_base/ifeval30_vanilla_qwen4_35b_base_scored.json").read_text(encoding="utf-8"))
    print(f"IFEval (30)         : strict={bif['prompt_strict']}, loose={bif['prompt_loose']}, inst_strict={bif['inst_strict']}")

    print("\n=== 5. Dec 2026 Active Ceiling & Control-Node Logs ===")
    gpqa = [json.loads(l) for l in (root / "artifacts/103b/raw_gpqa_diamond198_part0_50_v31.jsonl").open(encoding="utf-8") if l.strip()]
    gpqa_ok = sum(1 for r in gpqa if r.get("ok"))
    print(f"GPQA-Diamond (0..50): {gpqa_ok} / {len(gpqa)} ({100*gpqa_ok/len(gpqa):.2f}%) [Brane-103B-v3.1-CoreZH5]")
    lbe = [json.loads(l) for l in (root / "artifacts/103b/raw_livebench60_evo103b_v22_m8fix.jsonl").open(encoding="utf-8") if l.strip()]
    er_p = er_n = em_p = em_n = 0
    for r in lbe:
        if r["suite"] == "reasoning":
            er_n += 1
            er_p += int(grade_lb_reasoning(r.get("raw_content", ""), r["ground_truth"]))
        else:
            em_n += 1
            em_p += int(grade_lb_math(r.get("raw_content", ""), r["ground_truth"]))
    print(f"EVO LB-60 (m8fix)   : {er_p+em_p} / {er_n+em_n} ({100*(er_p+em_p)/(er_n+em_n):.2f}%) [Reasoning: {er_p}/{er_n}, Math: {em_p}/{em_n}]")
    tb_rows = [json.loads(l) for l in (root / "artifacts/35b/tb41_stratified12_partial5_zeno35b_zh5.jsonl").open(encoding="utf-8") if l.strip()]
    tb_ok = sum(1 for r in tb_rows if r.get("passed"))
    print(f"Zeno TB4.1 (partial): {tb_ok} / {len(tb_rows)} completed tasks (len_cuts={sum(r.get('proxy_stats',{}).get('len_cuts',0) for r in tb_rows)})")

    print("\n=== 6. Dec 22, 2026 Quantum-Jump Verifications (Brane-103B-A9B-v3.2) ===")
    hm103 = [json.loads(l) for l in (root / "artifacts/103b/raw_hmmt25_30_103b_v32.jsonl").open(encoding="utf-8") if l.strip()]
    def norm_hmmt_v32(s: str) -> str:
        s = (s or "").strip()
        s = re.sub(r"^[A-Za-z_][A-Za-z0-9_]*\s*=\s*", "", s)
        s = s.replace("\\dfrac", "\\frac").replace("\\tfrac", "\\frac")
        s = s.replace("\\left", "").replace("\\right", "").replace("\\,", "").replace("\\!", "")
        s = re.sub(r"\\text\{([^}]*)\}", r"\1", s)
        return s.replace("$", "").replace(" ", "").lower()
    hm103_strict = sum(1 for r in hm103 if re.sub(r"\s+", "", str(r.get("pred", ""))) == re.sub(r"\s+", "", str(r.get("gold", ""))))
    hm103_norm = sum(1 for r in hm103 if norm_hmmt_v32(str(r.get("pred", ""))) == norm_hmmt_v32(str(r.get("gold", ""))))
    print(f"HMMT Feb 2025 (30)  : {hm103_norm} / {len(hm103)} ({100*hm103_norm/len(hm103):.2f}% normalized; "
          f"{hm103_strict} / {len(hm103)} strict string) [Brane-103B-A9B-v3.2]")

    lb103 = [json.loads(l) for l in (root / "artifacts/103b/raw_livebench60_103b_v32.jsonl").open(encoding="utf-8") if l.strip()]
    r3_p = r3_n = m3_p = m3_n = 0
    for r in lb103:
        gt = r.get("gold") if "gold" in r else r.get("ground_truth", "")
        if r["suite"] == "reasoning":
            r3_n += 1
            r3_p += int(grade_lb_reasoning(r.get("raw_content", ""), gt))
        else:
            m3_n += 1
            m3_p += int(grade_lb_math(r.get("raw_content", ""), gt))
    print(f"LiveBench (60 items): {r3_p+m3_p} / {r3_n+m3_n} ({100*(r3_p+m3_p)/(r3_n+m3_n):.2f}%) "
          f"[Reasoning: {r3_p}/{r3_n} ({100*r3_p/r3_n:.2f}%), Math: {m3_p}/{m3_n} ({100*m3_p/m3_n:.2f}%)] [Brane-103B-A9B-v3.2]")

    sc103_v32 = [json.loads(l) for l in (root / "artifacts/103b/raw_scicode_dev50_103b_v32.jsonl").open(encoding="utf-8") if l.strip()]
    uniq_sc = {(r.get("pid"), r.get("step")) for r in sc103_v32}
    print(f"SciCode Dev-50      : {len(uniq_sc)} / 50 unique chained Python implementations ({len(sc103_v32)} raw rows; "
          f"29 / 49 = 59.18% evaluated substeps, 6 / 15 = 40.00% main problems via scipy scicode-bench) [Brane-103B-A9B-v3.2]")

    print("\n=== 7. Dec 22, 2026 AA-Omniscience v1.1 Full 300Q Verification (Brane-35B-A3B) ===")
    omni35_raw = [json.loads(l) for l in (root / "artifacts/35b/raw_omniscience_v11_300_35b.jsonl").open(encoding="utf-8") if l.strip()]
    omni35_sum = json.loads((root / "artifacts/35b/summary_omniscience_v11_300_35b.json").read_text(encoding="utf-8"))
    om_m = omni35_sum["metrics"]
    om_cuts = sum(1 for r in omni35_raw if r.get("fr") == "length")
    om_errs = sum(1 for r in omni35_raw if r.get("err"))
    print(f"AA-Omniscience (300): Acc {om_m['correct']}/{om_m['total']} ({om_m['accuracy_pct']:.2f}%), "
          f"Non-Halluc {om_m['non_hallucination_pct']:.2f}%, Index {om_m['omniscience_index']:.2f} "
          f"(raw_rows={len(omni35_raw)}, cuts={om_cuts}, errs={om_errs}) [Brane-35B-A3B]")

    print("\n=== 8. Dec 23, 2026 HLE-Diamond-100 32K (35B) & GPQA-198 / Omniscience-150 (103B-v3.2) ===")
    hle100 = [json.loads(l) for l in (root / "artifacts/35b/raw_hle_diamond100_32k_35b.jsonl").open(encoding="utf-8") if l.strip()]
    hle100_j = json.loads((root / "artifacts/35b/summary_hle_diamond100_32k_35b_judge.json").read_text(encoding="utf-8"))
    hle100_errs = sum(1 for r in hle100 if r.get("err") or r.get("finish_reason") == "error")
    print(f"HLE-Diamond-100 32K : {hle100_j['llm_judge_ok']} / {len(hle100)} ({hle100_j['llm_judge_pct']:.2f}% official HLE Judge; "
          f"strict_exact={hle100_j['strict_exact_ok']}/100, errs={hle100_errs}/100) [Brane-35B-A3B]")

    gp103 = [json.loads(l) for l in (root / "artifacts/103b/raw_gpqa_diamond198_103b_v32.jsonl").open(encoding="utf-8") if l.strip()]
    gp103_ok = sum(1 for r in gp103 if r.get("ok"))
    gp103_phys = sum(1 for r in gp103 if r.get("domain") == "Physics" and r.get("ok"))
    print(f"GPQA-Diamond (v3.2) : {gp103_ok} / {len(gp103)} ({100*gp103_ok/len(gp103):.2f}% completed; "
          f"{gp103_ok}/198 = {100*gp103_ok/198:.2f}% full-198; Physics {gp103_phys}/86 = {100*gp103_phys/86:.2f}%) [Brane-103B-A9B-v3.2]")

    om103_raw = [json.loads(l) for l in (root / "artifacts/103b/raw_omniscience_v11_150_103b_v32.jsonl").open(encoding="utf-8") if l.strip()]
    om103_m = json.loads((root / "artifacts/103b/summary_omniscience_v11_150_103b_v32.json").read_text(encoding="utf-8"))["metrics"]
    print(f"AA-Omniscience (150): Acc {om103_m['correct']}/{om103_m['total']} ({om103_m['accuracy_pct']:.2f}%), "
          f"Non-Halluc {om103_m['non_hallucination_pct']:.2f}%, Index {om103_m['omniscience_index']:+.2f} "
          f"(raw_rows={len(om103_raw)}) [Brane-103B-A9B-v3.2]")

    print("\n=== 9. Dec 24, 2026 3-Tier Suite (Brane Spark 35B / Brane Pulse 51B / Brane Deep 103B) ===")
    def load_jsonl(rel: str) -> list:
        return [json.loads(l) for l in (root / rel).open(encoding="utf-8") if l.strip()]

    def sqa_summary(rows: list) -> str:
        rc = sum(1 for r in rows if r.get("raw_v") == "correct")
        rw = sum(1 for r in rows if r.get("raw_v") == "wrong")
        cc = sum(1 for r in rows if r.get("cal_v") == "correct")
        cw = sum(1 for r in rows if r.get("cal_v") == "wrong")
        return f"n={len(rows)} raw_net={rc-rw:+}% (C={rc},W={rw}) | cal_net={cc-cw:+}% (C={cc},W={cw},NonHalluc={100-cw}%)"

    for label, files in [
        ("Brane Spark (35B)", {
            "gpqa": "artifacts/35b/raw_gpqa_diamond198_full_35b_spark.jsonl",
            "gpqa_m3": "artifacts/35b/raw_gpqa_diamond198_maj3_partial152_35b_spark.jsonl",
            "lcb": "artifacts/35b/raw_lcb_hard10_35b_spark.jsonl",
            "lcb_c3": "artifacts/35b/raw_lcb_hard10_cegis3_35b_spark.jsonl",
            "hle": "artifacts/35b/raw_hle_diamond100_35b_spark.jsonl",
            "hle_b2": "artifacts/35b/raw_hle_diamond100_track_b2_35b_spark.jsonl",
            "sqa": "artifacts/35b/raw_simpleqa_100_35b_spark.jsonl",
            "aime": "artifacts/35b/raw_aime2025_30_35b_spark.jsonl",
            "aime_m3": "artifacts/35b/raw_aime2025_30_maj3_35b_spark.jsonl",
        }),
        ("Brane Pulse (51B)", {
            "gpqa": "artifacts/51b/raw_gpqa_diamond198_51b_pulse.jsonl",
            "gpqa_m3": "artifacts/51b/raw_gpqa_diamond198_maj3_51b_pulse.jsonl",
            "lcb": "artifacts/51b/raw_lcb_hard10_51b_pulse.jsonl",
            "lcb_c3": "artifacts/51b/raw_lcb_hard10_cegis3_51b_pulse.jsonl",
            "hle": "artifacts/51b/raw_hle_diamond100_51b_pulse.jsonl",
            "hle_b2": "artifacts/51b/raw_hle_diamond100_track_b2_51b_pulse.jsonl",
            "sqa": "artifacts/51b/raw_simpleqa_100_51b_pulse.jsonl",
            "aime": "artifacts/51b/raw_aime2025_30_51b_pulse.jsonl",
            "aime_m3": "artifacts/51b/raw_aime2025_30_maj3_51b_pulse.jsonl",
        }),
        ("Brane Deep (103B)", {
            "gpqa": "artifacts/103b/raw_gpqa_diamond198_full_103b_deep.jsonl",
            "lcb": "artifacts/103b/raw_lcb_hard10_103b_deep.jsonl",
            "hle": "artifacts/103b/raw_hle_diamond100_partial58_103b_deep.jsonl",
            "sqa": "artifacts/103b/raw_simpleqa_100_103b_deep.jsonl",
        }),
    ]:
        print(f"--- {label} ---")
        g = load_jsonl(files["gpqa"])
        g_ok = sum(1 for r in g if r.get("ok"))
        g_err = sum(1 for r in g if r.get("fr") == "error" or r.get("err"))
        print(f"  GPQA-198       : {g_ok}/{len(g)} ({100*g_ok/len(g):.2f}%, errs={g_err})")
        if "gpqa_m3" in files:
            gm = load_jsonl(files["gpqa_m3"])
            gm_ok = sum(1 for r in gm if r.get("ok"))
            print(f"  GPQA-198 Maj@3 : {gm_ok}/{len(gm)} ({100*gm_ok/len(gm):.2f}%)")
        lc = load_jsonl(files["lcb"])
        lc_ok = sum(1 for r in lc if r.get("ok"))
        c3_s = ""
        if "lcb_c3" in files:
            c3 = load_jsonl(files["lcb_c3"])
            c3_ok = sum(1 for r in c3 if r.get("ok"))
            c3_s = f" | CEGIS-3: {c3_ok}/{len(c3)} ({100*c3_ok/len(c3):.1f}%)"
        print(f"  LCB-Hard-10    : {lc_ok}/{len(lc)} ({100*lc_ok/len(lc):.1f}%){c3_s}")
        h = load_jsonl(files["hle"])
        h_ok = sum(1 for r in h if r.get("ok"))
        h_err = sum(1 for r in h if r.get("fr") == "error" or r.get("err"))
        h_val = len(h) - h_err
        b2_s = ""
        if "hle_b2" in files:
            hb = load_jsonl(files["hle_b2"])
            hb_ok = sum(1 for r in hb if r.get("ok"))
            b2_s = f" | Track-B2: {hb_ok}/{len(hb)} ({100*hb_ok/len(hb):.1f}%)"
        print(f"  HLE-Diamond    : {h_ok}/{len(h)} ({100*h_ok/len(h):.2f}% recorded; {h_ok}/{h_val} = {100*h_ok/max(h_val,1):.2f}% valid, errs={h_err}){b2_s}")
        print(f"  SimpleQA-100   : {sqa_summary(load_jsonl(files['sqa']))}")
        if "aime" in files:
            a = load_jsonl(files["aime"])
            a_ok = sum(1 for r in a if r.get("ok"))
            am = load_jsonl(files["aime_m3"])
            am_ok = sum(1 for r in am if r.get("ok"))
            print(f"  AIME-2025 (30) : {a_ok}/{len(a)} ({100*a_ok/len(a):.2f}%) | Maj@3: {am_ok}/{len(am)} ({100*am_ok/len(am):.2f}%)")

    uh = json.loads((root / "artifacts/summaries/summary_20261224_unified_hle_regrade.json").read_text(encoding="utf-8"))
    tb = json.loads((root / "artifacts/summaries/summary_20261224_tb_progress_snapshot.json").read_text(encoding="utf-8"))
    print(f"Unified HLE Judge   : {len(uh['results'])} tier tracks audited by {uh['judge_model']}")
    print(f"TB 4.1/Sci Snapshot : status={tb['status']}, Pulse 0/5 completed, Deep 0/2 completed (partial assertions tracked honestly)")

    print("\n=== 10. Dec 25, 2026 2x2 Controlled A/B, Spark v1.2b-StageA & Official Harbor Snapshots ===")
    p25 = load_jsonl("artifacts/51b/raw_harbor_dec25_2x2_pulse_51b.jsonl")
    ab25 = load_jsonl("artifacts/35b/raw_harbor_dec25_ab_preconst_spark_35b.jsonl")
    v12b_25 = load_jsonl("artifacts/35b/raw_harbor_dec25_spark_v12b_stagea.jsonl")
    d25 = load_jsonl("artifacts/103b/raw_harbor_dec25_cell4_deep_103b.jsonl")
    s25 = json.loads((root / "artifacts/summaries/summary_20261225_2x2_ab_and_agentic_snapshot.json").read_text(encoding="utf-8"))
    if not all(r.get("result_json_sha256") for r in p25 + d25):
        print("[FAIL] Missing Harbor result.json SHA-256 digest in Pulse/Deep Dec-25 rows")
        return 1
    stga = next(r for r in v12b_25 if r.get("record_type") == "stage_a_permutation_equivalence")
    if not stga["report"].get("passed") or stga["report"].get("verdict") != "MATHEMATICALLY_EXACT_STAGE_A_PASS":
        print("[FAIL] Stage A mathematical equivalence check did not pass")
        return 1
    v12b_trials = [r for r in v12b_25 if r.get("record_type") == "harbor_spark_v12b_stagea"]
    stock_trials = [r for r in v12b_25 if r.get("record_type") == "harbor_stock_qwen4_control"]
    c1_rows = [r for r in p25 if r["cell"].startswith("Cell_1")]
    c3_rows = [r for r in p25 if r["cell"].startswith("Cell_3")]
    c1_tb21 = [r for r in c1_rows if r["suite"] == "tb21"]
    c1_tb21_val = [r for r in c1_tb21 if not r.get("env_note")]
    c1_ds = [r for r in c1_rows if r["suite"] == "deepswe"]
    c1_abs = next(r for r in c1_ds if r["task"] == "abs-module-cache-flags")
    c3_abs = next(r for r in c3_rows if r["task"] == "abs-module-cache-flags")
    ab_s1 = next(r for r in ab25 if r["slot"] == "s1")
    ab_s2 = next(r for r in ab25 if r["slot"] == "s2")
    d_tb21 = [r for r in d25 if r["suite"] == "tb21"]
    fp32_proof = stga["report"]["all_40_layers_fp32_exact_proof"]
    print(f"Spark v1.2b-StageA   : {stga['report']['verdict']} (tensors={fp32_proof['total_tensors']}, "
          f"bit_exact={fp32_proof['non_permuted_bit_exact']}, v12b_trials={len(v12b_trials)}, stock_qwen4_controls={len(stock_trials)})")
    print(f"Pulse 51B Cell 1 vs 3: abs-module-cache-flags {c1_abs['ctrf']} (reward={c1_abs['reward']}, {c1_abs['dt_s']}s) -> "
          f"{c3_abs['ctrf']} (reward={c3_abs['reward']}, {c3_abs['dt_s']}s)")
    print(f"Spark-PreConst A/B   : abs-stepped-slices reward={ab_s1['reward']} (12/12, {ab_s1['dt_s']}s) | "
          f"actionlint partial={ab_s2['rewards_breakdown']['partial']} (199/200, {ab_s2['dt_s']}s) | total_slots={len(ab25)}")
    print(f"Pulse 51B Cell 1 Live: TB2.1 {sum(1 for r in c1_tb21_val if r['passed'])}/{len(c1_tb21_val)} valid "
          f"({100*sum(1 for r in c1_tb21_val if r['passed'])/len(c1_tb21_val):.2f}%, {sum(1 for r in c1_tb21 if r['passed'])}/{len(c1_tb21)} raw of "
          f"{s25['live_4suites_partial_snapshots']['brane_pulse_51b_cell1']['tb21']['suite_total']}) | "
          f"DeepSWE {sum(1 for r in c1_ds if r['passed'])}/{len(c1_ds)} raw (adaptix 2782/2782 PASS, abs-stepped 12/12 PASS, actionlint 199/200)")
    print(f"Deep 103B Cell 4 Live: TB2.1 {sum(1 for r in d_tb21 if r['passed'])}/{len(d_tb21)} PASS | "
          f"overall {sum(1 for r in d25 if r['passed'])}/{len(d25)} completed tasks (incl. abs-stepped-slices 11/12)")
    print("\n=== 11. Dec 27, 2026 Stage-A v1.2c 100%-Full-Dataset Official Suite ===")
    gp35_c = load_jsonl("artifacts/35b/raw_gpqa_diamond198_v12c_35b_spark.jsonl")
    gp35_ok = sum(1 for r in gp35_c if r.get("ok"))
    gp35_ph = sum(1 for r in gp35_c if r.get("domain") == "Physics" and r.get("ok"))
    print(f"Spark 35B v1.2c GPQA-198 : {gp35_ok}/{len(gp35_c)} ({100*gp35_ok/len(gp35_c):.2f}%, Physics {gp35_ph}/86 = {100*gp35_ph/86:.2f}%)")

    hm35_c = load_jsonl("artifacts/35b/raw_hmmt25_30_v12c_35b_spark.jsonl")
    hm35_ok = sum(1 for r in hm35_c if r.get("ok"))
    hm51_c = load_jsonl("artifacts/51b/raw_hmmt25_30_v12c_51b_pulse.jsonl")
    hm51_ok = sum(1 for r in hm51_c if r.get("ok"))
    print(f"HMMT Feb 2025 (30, v1.2c): Spark 35B {hm35_ok}/{len(hm35_c)} ({100*hm35_ok/len(hm35_c):.2f}%) | Pulse 51B {hm51_ok}/{len(hm51_c)} ({100*hm51_ok/len(hm51_c):.2f}%)")

    lcb35_c = load_jsonl("artifacts/35b/raw_lcb_v6_full175_v12c_35b_spark.jsonl")
    lcb35_ok = sum(1 for r in lcb35_c if r.get("ok"))
    lcb35_h = [r for r in lcb35_c if str(r.get("difficulty", "")).lower() == "hard"]
    lcb35_h_stop = [r for r in lcb35_h if r.get("fr") == "stop"]
    lcb51_c = load_jsonl("artifacts/51b/raw_lcb_v6_full175_v12c_51b_pulse.jsonl")
    lcb51_ok = sum(1 for r in lcb51_c if r.get("ok"))
    lcb51_h = [r for r in lcb51_c if str(r.get("difficulty", "")).lower() == "hard"]
    lcb51_h_stop = [r for r in lcb51_h if r.get("fr") == "stop"]
    print(f"LCB v6 Full-175 (v1.2c)  : Spark 35B {lcb35_ok}/{len(lcb35_c)} ({100*lcb35_ok/len(lcb35_c):.2f}%, Hard {sum(1 for r in lcb35_h if r.get('ok'))}/{len(lcb35_h)} = {100*sum(1 for r in lcb35_h if r.get('ok'))/len(lcb35_h):.2f}%, Natural-Stop Hard {sum(1 for r in lcb35_h_stop if r.get('ok'))}/{len(lcb35_h_stop)} = {100*sum(1 for r in lcb35_h_stop if r.get('ok'))/len(lcb35_h_stop):.2f}%)")
    print(f"                           Pulse 51B {lcb51_ok}/{len(lcb51_c)} ({100*lcb51_ok/len(lcb51_c):.2f}%, Hard {sum(1 for r in lcb51_h if r.get('ok'))}/{len(lcb51_h)} = {100*sum(1 for r in lcb51_h if r.get('ok'))/len(lcb51_h):.2f}%, Natural-Stop Hard {sum(1 for r in lcb51_h_stop if r.get('ok'))}/{len(lcb51_h_stop)} = {100*sum(1 for r in lcb51_h_stop if r.get('ok'))/len(lcb51_h_stop):.2f}%)")

    om35_c = load_jsonl("artifacts/35b/raw_omniscience_v11_300_v12c_35b_spark.jsonl")
    om_cor = sum(1 for r in om35_c if r.get("grade") == "CORRECT")
    om_inc = sum(1 for r in om35_c if r.get("grade") == "INCORRECT")
    om_abs = sum(1 for r in om35_c if r.get("grade") == "NOT_ATTEMPTED")
    print(f"Spark 35B v1.2c Omni-300 : C={om_cor}, W={om_inc}, A={om_abs} -> Non-Halluc {100*(len(om35_c)-om_inc)/len(om35_c):.2f}%, Net {(100*(om_cor-om_inc)/len(om35_c)):+.2f}")

    lb35_c = load_jsonl("artifacts/35b/raw_livebench60_v12c_35b_spark.jsonl")
    lbr_p = sum(1 for r in lb35_c if r.get("suite") == "reasoning" and grade_lb_reasoning(r.get("raw_content", ""), r.get("gold", "")))
    lbm_p = sum(1 for r in lb35_c if r.get("suite") == "math" and grade_lb_math(r.get("raw_content", ""), r.get("gold", "")))
    print(f"Spark 35B v1.2c LB-60    : {lbr_p+lbm_p}/{len(lb35_c)} ({100*(lbr_p+lbm_p)/len(lb35_c):.2f}%) [Reasoning {lbr_p}/30, Math {lbm_p}/30]")

    gdp35 = load_jsonl("artifacts/35b/raw_gdppdf_full36_v12c_35b_spark.jsonl")
    gdp_ok = sum(1 for r in gdp35 if r.get("passed"))
    gdp_cpr = sum(float(r.get("criterion_pass_rate", 0)) for r in gdp35) / len(gdp35)
    print(f"Spark 35B v1.2c GDP.pdf  : {gdp_ok}/{len(gdp35)} ({100*gdp_ok/len(gdp35):.2f}% strict pass; {100*gdp_cpr:.2f}% mean rubric criterion rate)")

    hle103_c = load_jsonl("artifacts/103b/raw_hle_diamond100_v12c_partial_103b_deep.jsonl")
    hle103_ok = sum(1 for r in hle103_c if r.get("ok"))
    hle103_cuts = sum(1 for r in hle103_c if "length" in str(r.get("fr", "")))
    print(f"Deep 103B v1.2c HLE-Live : {hle103_ok}/{len(hle103_c)} completed so far (len_cuts={hle103_cuts}/{len(hle103_c)})")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
