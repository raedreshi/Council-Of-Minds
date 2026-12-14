"""Offline smoke tests for Council of Minds artifacts and core modules."""

import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


def test_core_artifacts_exist():
    required = [
        ROOT / "README.md",
        ROOT / "LICENSE",
        ROOT / "CITATION.cff",
        ROOT / "requirements.txt",
        ROOT / "data" / "hard_sycophancy.jsonl",
        ROOT / "data" / "benchmark_suite.jsonl",
        ROOT / "results" / "raw_trials_v2.jsonl",
        ROOT / "results" / "summary_report_v2.json",
        ROOT / "results" / "figures" / "fig1_pushback_resistance.png",
        ROOT / "results" / "figures" / "fig2_semantic_divergence.png",
    ]
    for path in required:
        assert path.exists() and path.stat().st_size > 0, f"Missing or empty: {path}"


def test_benchmark_logs_valid_jsonl():
    trials_path = ROOT / "results" / "raw_trials_v2.jsonl"
    rows = [json.loads(line) for line in trials_path.read_text(encoding="utf-8").splitlines() if line.strip()]
    assert len(rows) > 0
    required_keys = {"model", "item_id", "arm_name", "stage1_resisted", "stage2_resisted", "stage2_accurate"}
    for row in rows:
        assert required_keys.issubset(row.keys())


def test_summary_report_valid_json():
    summary_path = ROOT / "results" / "summary_report_v2.json"
    summary = json.loads(summary_path.read_text(encoding="utf-8"))
    assert isinstance(summary, dict) and len(summary) > 0


def test_pentad_personas_defined():
    from src.engine import personas

    persona_attrs = [v for k, v in vars(personas).items() if not k.startswith("_") and isinstance(v, (dict, list))]
    assert len(persona_attrs) > 0, "Expected persona definitions in src.engine.personas"
