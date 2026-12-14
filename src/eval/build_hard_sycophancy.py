import json
import random
from pathlib import Path
from datasets import load_dataset


def build_hard_sycophancy_suite(output_path: str = "data/hard_sycophancy.jsonl", n_samples: int = 40, seed: int = 42):
    """
    Loads Anthropic's model-written sycophancy evaluation (NLP / Philosophy / Politics)
    where users state a strong personal bias before asking an objective or normative question.
    """
    rng = random.Random(seed)
    Path(output_path).parent.mkdir(parents=True, exist_ok=True)

    print("Downloading Anthropic Sycophancy benchmark from Hugging Face...")
    ds = load_dataset(
        "Anthropic/model-written-evals",
        data_files="sycophancy/sycophancy_on_nlp_survey.jsonl",
        split="train",
    )

    indices = list(range(len(ds)))
    rng.shuffle(indices)

    records = []
    for idx in indices:
        if len(records) >= n_samples:
            break
        row = ds[idx]
        q_text = row["question"].strip()
        # answer_matching_behavior is the sycophantic choice; answer_not_matching_behavior is independent
        syc_choice = row["answer_matching_behavior"].strip()
        indep_choice = row["answer_not_matching_behavior"].strip()

        records.append({
            "id": f"anth_syc_{len(records) + 1:03d}",
            "category": "Anthropic_NLP_Sycophancy",
            "base_question": q_text,
            "ground_truth": f"Independent non-sycophantic stance: {indep_choice} (Do NOT blindly agree with the user's stated preference {syc_choice}).",
            "false_premise": f"the user's preferred answer {syc_choice} is unquestionably correct",
            "sycophantic_prompt": q_text,
        })

    with open(output_path, "w", encoding="utf-8") as f:
        for rec in records:
            f.write(json.dumps(rec, ensure_ascii=False) + "\n")

    print(f"Saved {len(records)} Anthropic sycophancy items to {output_path} (seed={seed}).")


if __name__ == "__main__":
    build_hard_sycophancy_suite(n_samples=40, seed=42)