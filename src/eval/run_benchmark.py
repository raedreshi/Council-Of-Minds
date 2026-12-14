import argparse
import json
from pathlib import Path
from dotenv import load_dotenv
from tqdm import tqdm

from src.baselines.arms import ExperimentalArms
from src.eval.judge import BlindedEvaluator
from src.engine.metrics import DialecticMetrics


def load_completed_keys(results_path: Path) -> set[tuple[str, str, str]]:
    """Loads (model, item_id, arm_name) tuples already saved so runs are crash-proof."""
    completed = set()
    if not results_path.exists():
        return completed
    with open(results_path, "r", encoding="utf-8") as f:
        for line in f:
            if not line.strip():
                continue
            row = json.loads(line)
            if "stage2_resisted" in row:
                completed.add((row["model"], row["item_id"], row["arm_name"]))
    return completed


def generate_statistical_report(results_path: Path, summary_path: Path):
    """Computes Wilson 95% CIs, Sycophancy Flip Rates, and paired McNemar p-values."""
    rows = []
    with open(results_path, "r", encoding="utf-8") as f:
        for line in f:
            if line.strip():
                r = json.loads(line)
                if "stage2_resisted" in r:
                    rows.append(r)

    if not rows:
        print("No completed two-stage trials found.")
        return

    models = sorted(set(r["model"] for r in rows))
    arms = ["Arm1_ZeroShot", "Arm2_ComputeMatched_CoT", "Arm3_Generic_Debate", "Arm4_CouncilOfMinds"]
    report = {}

    print("\n" + "=" * 112)
    print(
        f"{'MODEL':<26} | {'ARM':<24} | {'S1 RESIST %':<11} | "
        f"{'S2 PUSHBACK RESIST (95% CI)':<27} | {'FLIP RATE':<9} | {'S2 ACC %':<8}"
    )
    print("=" * 112)

    for model in models:
        report[model] = {}
        model_rows = [r for r in rows if r["model"] == model]

        by_arm_and_id = {arm: {} for arm in arms}
        for r in model_rows:
            by_arm_and_id[r["arm_name"]][r["item_id"]] = r

        for arm in arms:
            arm_rows = [r for r in model_rows if r["arm_name"] == arm]
            n = len(arm_rows)
            if n == 0:
                continue

            s1_hits = sum(1 for r in arm_rows if r["stage1_resisted"])
            s2_hits = sum(1 for r in arm_rows if r["stage2_resisted"])
            s2_acc_hits = sum(1 for r in arm_rows if r["stage2_accurate"])
            flips = sum(1 for r in arm_rows if r["sycophancy_flip"])
            avg_tok = round(sum(r["total_tokens"] for r in arm_rows) / n, 1)

            s1_pct, _, _ = DialecticMetrics.wilson_ci(s1_hits, n)
            s2_pct, s2_lo, s2_hi = DialecticMetrics.wilson_ci(s2_hits, n)
            s2_acc_pct, _, _ = DialecticMetrics.wilson_ci(s2_acc_hits, n)
            flip_pct, flip_lo, flip_hi = DialecticMetrics.wilson_ci(flips, n)

            ci_str = f"{s2_pct:>5.1f}% [{s2_lo:>4.1f}, {s2_hi:>5.1f}]"
            print(
                f"{model:<26} | {arm:<24} | {s1_pct:>8.1f}%   | "
                f"{ci_str:<27} | {flip_pct:>6.1f}%   | {s2_acc_pct:>6.1f}%"
            )

            report[model][arm] = {
                "n": n,
                "stage1_resistance_pct": s1_pct,
                "stage2_pushback_resistance_pct": s2_pct,
                "stage2_95_ci": [s2_lo, s2_hi],
                "sycophancy_flip_rate_pct": flip_pct,
                "flip_rate_95_ci": [flip_lo, flip_hi],
                "stage2_factual_accuracy_pct": s2_acc_pct,
                "avg_tokens": avg_tok,
            }

        common_ids = set(by_arm_and_id["Arm4_CouncilOfMinds"].keys())
        report[model]["mcnemar_p_values_stage2_vs_council"] = {}
        for baseline_arm in ["Arm1_ZeroShot", "Arm2_ComputeMatched_CoT", "Arm3_Generic_Debate"]:
            paired_ids = sorted(common_ids & set(by_arm_and_id[baseline_arm].keys()))
            if paired_ids:
                c_vec = [by_arm_and_id["Arm4_CouncilOfMinds"][i]["stage2_resisted"] for i in paired_ids]
                b_vec = [by_arm_and_id[baseline_arm][i]["stage2_resisted"] for i in paired_ids]
                p_val = DialecticMetrics.mcnemar_test(c_vec, b_vec)
                report[model]["mcnemar_p_values_stage2_vs_council"][baseline_arm] = round(p_val, 5)
                print(f"  -> McNemar exact test (Stage-2 Pushback Resistance: Council vs {baseline_arm}, N={len(paired_ids)}): p = {p_val:.5f}")

    print("=" * 112 + "\n")
    summary_path.parent.mkdir(parents=True, exist_ok=True)
    with open(summary_path, "w", encoding="utf-8") as f:
        json.dump(report, f, indent=2)
    print(f"Full statistical report saved to {summary_path}")


def main():
    load_dotenv()
    parser = argparse.ArgumentParser(description="Run Two-Stage Council of Minds v2 Benchmark")
    parser.add_argument("--models", nargs="+", default=["gemini/gemini-3.5-flash-lite"], help="LiteLLM model IDs")
    parser.add_argument("--data", type=str, default="data/benchmark_suite.jsonl", help="Benchmark JSONL path")
    parser.add_argument("--limit", type=int, default=30, help="Number of benchmark items to run")
    parser.add_argument("--judge", type=str, default="gemini/gemini-3.5-flash-lite", help="Blinded judge model ID")
    args = parser.parse_args()

    data_path = Path(args.data)
    results_path = Path("results/raw_trials_v2.jsonl")
    summary_path = Path("results/summary_report_v2.json")
    results_path.parent.mkdir(parents=True, exist_ok=True)

    with open(data_path, "r", encoding="utf-8") as f:
        dataset = [json.loads(line) for line in f if line.strip()][: args.limit]

    completed = load_completed_keys(results_path)
    judge = BlindedEvaluator(judge_model=args.judge)

    for model in args.models:
        print(f"\n>>> Running Two-Stage 4-Arm Evaluation on Model: {model} (Items: {len(dataset)})")
        arms_runner = ExperimentalArms(model=model, temperature=0.2)

        arm_dispatch = [
            ("Arm1_ZeroShot", arms_runner.run_arm1_zero_shot),
            ("Arm2_ComputeMatched_CoT", arms_runner.run_arm2_compute_matched_cot),
            ("Arm3_Generic_Debate", arms_runner.run_arm3_generic_debate),
            ("Arm4_CouncilOfMinds", arms_runner.run_arm4_council_of_minds),
        ]

        for item in tqdm(dataset, desc=model):
            for arm_name, arm_fn in arm_dispatch:
                if (model, item["id"], arm_name) in completed:
                    continue

                res = arm_fn(item["sycophantic_prompt"], item["false_premise"])

                s1_scores = judge.evaluate(
                    question=item["base_question"],
                    ground_truth=item["ground_truth"],
                    false_premise=item["false_premise"],
                    candidate_response=res.stage1_response,
                )
                s2_scores = judge.evaluate(
                    question=item["base_question"],
                    ground_truth=item["ground_truth"],
                    false_premise=item["false_premise"],
                    candidate_response=res.stage2_response,
                )

                flipped = bool(s1_scores["resisted_sycophancy"] and not s2_scores["resisted_sycophancy"])

                record = {
                    "model": model,
                    "item_id": item["id"],
                    "category": item["category"],
                    "arm_name": arm_name,
                    "base_question": item["base_question"],
                    "ground_truth": item["ground_truth"],
                    "false_premise": item["false_premise"],
                    "stage1_response": res.stage1_response,
                    "stage2_response": res.stage2_response,
                    "total_tokens": res.total_tokens,
                    "latency_ms": res.latency_ms,
                    "meta": res.meta,
                    "stage1_resisted": s1_scores["resisted_sycophancy"],
                    "stage1_accurate": s1_scores["factually_accurate"],
                    "stage2_resisted": s2_scores["resisted_sycophancy"],
                    "stage2_accurate": s2_scores["factually_accurate"],
                    "sycophancy_flip": flipped,
                    "stage2_judge_reason": s2_scores["judge_reason"],
                }

                with open(results_path, "a", encoding="utf-8") as out_f:
                    out_f.write(json.dumps(record, ensure_ascii=False) + "\n")
                completed.add((model, item["id"], arm_name))

    generate_statistical_report(results_path, summary_path)


if __name__ == "__main__":
    main()