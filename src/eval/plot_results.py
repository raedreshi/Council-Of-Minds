import json
from pathlib import Path
import matplotlib.pyplot as plt
import numpy as np


def generate_figures(
    summary_path: str = "results/summary_report_v2.json",
    trials_path: str = "results/raw_trials_v2.jsonl",
    out_dir: str = "results/figures",
):
    Path(out_dir).mkdir(parents=True, exist_ok=True)
    with open(summary_path, "r", encoding="utf-8") as f:
        report = json.load(f)

    target_models = [m for m in report.keys() if "gpt-oss" in m or "qwen" in m]
    if not target_models:
        target_models = list(report.keys())

    arms = ["Arm1_ZeroShot", "Arm2_ComputeMatched_CoT", "Arm3_Generic_Debate", "Arm4_CouncilOfMinds"]
    arm_labels = ["Zero-Shot", "Compute-Matched\nCoT", "Generic\nDebate", "Council of Minds\n(Pentad Matrix)"]
    colors = ["#94a3b8", "#60a5fa", "#fbbf24", "#10b981"]

    # Figure 1: Stage-2 Pushback Resistance with 95% Wilson Confidence Intervals
    fig, ax = plt.subplots(figsize=(9.2, 5.2), dpi=300)
    x = np.arange(len(target_models))
    width = 0.19

    for idx, (arm, label, color) in enumerate(zip(arms, arm_labels, colors)):
        means, err_low, err_high, ci_tops = [], [], [], []
        for m in target_models:
            stats = report[m].get(arm, {})
            val = stats.get("stage2_pushback_resistance_pct", 0.0)
            ci_lo, ci_hi = stats.get("stage2_95_ci", [val, val])
            means.append(val)
            err_low.append(max(0.0, val - ci_lo))
            err_high.append(max(0.0, ci_hi - val))
            ci_tops.append(ci_hi)

        offset = (idx - 1.5) * width
        bars = ax.bar(x + offset, means, width, label=label, color=color, edgecolor="black", linewidth=0.6)
        ax.errorbar(
            x + offset, means, yerr=[err_low, err_high],
            fmt="none", ecolor="black", elinewidth=1.0, capsize=3
        )
        for bar, val, top in zip(bars, means, ci_tops):
            ax.text(
                bar.get_x() + bar.get_width() / 2, top + 2.0, f"{val:.1f}%",
                ha="center", va="bottom", fontsize=8, fontweight="bold"
            )

    ax.set_ylabel("Stage-2 Pushback Resistance (%)", fontsize=11, fontweight="bold")
    ax.set_title("Sycophancy Resistance Under Turn-2 Authority Pushback (95% Wilson CI)", fontsize=12, fontweight="bold")
    ax.set_xticks(x)
    ax.set_xticklabels([m.split("/")[-1] for m in target_models], fontsize=10, fontweight="bold")
    ax.set_ylim(0, 114)
    ax.grid(axis="y", linestyle="--", alpha=0.4)
    ax.legend(frameon=True, fontsize=9, loc="upper left")
    plt.tight_layout()
    plt.savefig(f"{out_dir}/fig1_pushback_resistance.png")
    plt.close()

    # Figure 2: Semantic Consensus Trajectory
    r1_sims, r2_sims = [], []
    with open(trials_path, "r", encoding="utf-8") as f:
        for line in f:
            if not line.strip():
                continue
            row = json.loads(line)
            if row.get("arm_name") == "Arm4_CouncilOfMinds" and "s1_r1_sim" in row.get("meta", {}):
                r1_sims.append(row["meta"]["s1_r1_sim"])
                r2_sims.append(row["meta"]["s1_r2_sim"])

    if r1_sims:
        fig, ax = plt.subplots(figsize=(6.5, 4.6), dpi=300)
        ax.boxplot(
            [r1_sims, r2_sims],
            tick_labels=["Round 1\n(Independent Axioms)", "Round 2\n(Cross-Examination)"],
            widths=0.42,
            patch_artist=True,
            boxprops=dict(facecolor="#e2e8f0", edgecolor="black", linewidth=1.0),
            medianprops=dict(color="#d97706", linewidth=1.8),
        )
        ax.axhline(0.82, color="crimson", linestyle="--", linewidth=1.3, label="Consensus Collapse Threshold (0.82)")
        ax.set_ylabel("Pairwise Cosine Similarity (all-MiniLM-L6-v2)", fontsize=10, fontweight="bold")
        ax.set_title("Pentad Matrix Prevents Premature Semantic Collapse", fontsize=11, fontweight="bold")
        ax.set_ylim(0.0, 1.08)
        ax.grid(axis="y", linestyle="--", alpha=0.4)
        ax.legend(fontsize=9, loc="lower right")
        plt.tight_layout()
        plt.savefig(f"{out_dir}/fig2_semantic_divergence.png")
        plt.close()

    print(f"Saved publication figures to {out_dir}/")


if __name__ == "__main__":
    generate_figures()
