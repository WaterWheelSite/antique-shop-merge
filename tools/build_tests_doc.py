#!/usr/bin/env python3
"""Inject test case table, per-requirement coverage and traceability scaffold helpers."""
from __future__ import annotations

import re
from pathlib import Path

import spec_tests as ST

ROOT = Path(__file__).resolve().parents[1]
DOC = ROOT / ".docs" / "gameplan" / "test-notes.md"


def cell(x) -> str:
    return str(x).replace("|", "\\|").replace("\n", " ").strip()


def main() -> None:
    rows = ["| TC ID | REQ ID(s) | Entity IDs | Area | Preconditions | Steps | Expected result | Type | Priority | Platform(s) |",
            "|---|---|---|---|---|---|---|---|---|---|"]
    for x in ST.T:
        rows.append("| " + " | ".join(cell(v) for v in [
            f"`{x['id']}`", ", ".join(f"`{r}`" for r in x["reqs"]), x["entities"], x["area"], x["pre"], x["steps"],
            x["expected"], x["type"], x["priority"], x["platforms"]]) + " |")
    cov = ["| Requirement | Test case(s) | Count |", "|---|---|---|"]
    for n in range(1, 42):
        rid = f"REQ-{n:03d}"
        ids = [x["id"] for x in ST.T if rid in x["reqs"]]
        cov.append(f"| `{rid}` | " + (", ".join(f"`{i}`" for i in ids) if ids else "**MISSING**") + f" | {len(ids)} |")
    text = DOC.read_text(encoding="utf-8")
    text = text.replace("<!-- TEST_TABLE -->", "\n".join(rows))
    text = text.replace("<!-- TEST_COVERAGE -->", "\n".join(cov))
    assert "<!-- TEST" not in text
    DOC.write_text(text, encoding="utf-8")
    missing = [f"REQ-{n:03d}" for n in range(1, 42) if not any(f"REQ-{n:03d}" in x["reqs"] for x in ST.T)]
    print("tests injected:", len(ST.T), "missing requirements:", missing)


if __name__ == "__main__":
    main()
