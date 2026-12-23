from __future__ import annotations
from collections.abc import Mapping, Sequence
from copy import deepcopy
import hashlib
import json
import math
from numbers import Real
from pathlib import Path
from tempfile import NamedTemporaryFile
from typing import Any
from autoresearch.artifacts import (
    list_artifacts,
    register_artifact,
    resolve_artifact,
    verify_artifact,
)
from autoresearch.candidates import load_candidates, update_candidate
from autoresearch.contracts import JsonObject
from autoresearch.governance import read_approved_gate
from autoresearch.io import read_json, read_jsonl
from autoresearch.project import ProjectLayout, load_research_state
from autoresearch.workflow import (
    bind_evaluation_cycle_checkpoint,
    promote_current_best,
    promote_provisional_best,
    resolve_evaluation_cycle_checkpoint,
    set_active_evaluation_spec,
    validate_evaluation_cycle_checkpoint,
    validate_active_evaluation_spec,
)

from .spec import (
    HARD_GATES,
    _normalize_evaluation_spec,
)

def evaluate_hard_gates(
    spec: Mapping[str, Any], report: Mapping[str, Any]
) -> list[str]:
    normalized = _normalize_evaluation_spec(spec)
    if normalized["hard_gates"] != [name for name, _ in HARD_GATES]:
        raise ValueError("EvaluationSpec hard gates must use the required order")
    if not isinstance(report, Mapping):
        raise ValueError("evaluation report must be an object")
    return _gate_failures(normalized, report)


def _gate_failures(spec: Mapping[str, Any], report: Mapping[str, Any]) -> list[str]:
    failures = [
        f"{name} failed"
        for name, field in HARD_GATES
        if report.get(field) is not True
    ]

    controls = spec.get("evaluator_controls")
    if not controls:
        return failures

    rows = report.get("evaluator_controls")
    expected = {"clean": None, **controls}
    if not isinstance(rows, Mapping) or set(rows) != set(expected):
        return failures + ["evaluator control set does not match locked contract"]
    for name, reason in expected.items():
        row = rows[name]
        outcome = "accept" if reason is None else "reject"
        if (
            not isinstance(row, Mapping)
            or row.get("outcome") not in ("accept", "reject")
            or not isinstance(row.get("evidence"), str)
            or not row["evidence"].strip()
        ):
            failures.append(f"evaluator control {name} unverified")
        elif row["outcome"] != outcome or row.get("reason") != reason:
            failures.append(f"evaluator control {name} failed")
    return failures


def _first_hard_gate_failure(
    spec: Mapping[str, Any], report: Mapping[str, Any]
) -> str | None:
    failures = _gate_failures(spec, report)
    return failures[0] if failures else None
