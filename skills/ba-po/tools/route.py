"""Deterministic request router for KMD BA-PO. Stdlib only.

Usage: python route.py "<request text>" [--has requirements,ba,stories] [--manifest PATH]
Prints a JSON routing decision; the orchestrator confirms or overrides it.
"""
import argparse
import json
import re
import sys
from pathlib import Path

PIPELINE = ["ba", "validation", "requirements", "stories"]
DOC_PATTERNS = [
    ("SRS", r"\bsrs\b|software requirements specification"),
    ("BRD", r"\bbrd\b|business requirements"),
    ("FRD", r"\bfrd\b|functional requirements"),
    ("PRD", r"\bprd\b|product requirements"),
]
ACTION = r"\b(write|create|draft|make|generate|produce|build|validate|review|check|prepare|need|want)\b"
VALIDATE = r"\b(validate|review|check|audit|verify)\b"
STORIES = r"\bstor(y|ies)\b"
ABSENT_DEFAULT_DOC = "BRD"


def _has(text: str, phrase: str) -> bool:
    return re.search(r"(?<![\w-])" + re.escape(phrase) + r"(?![\w-])", text) is not None


def _matched(text: str, items, kind: str):
    return [i for i in items if i["kind"] == kind and any(_has(text, t) for t in i.get("triggers", []))]


def route(text: str, manifest: dict, has_artifacts: dict = None) -> dict:
    has_artifacts = has_artifacts or {}
    low = text.lower()
    items = manifest["items"]

    doc_type = next((d for d, pat in DOC_PATTERNS if re.search(pat, low)), None)
    domains = [i["id"] for i in _matched(low, items, "domain")]
    options = [i["id"] for i in _matched(low, items, "option")]
    wants_stories = re.search(STORIES, low) is not None
    any_artifact = any(has_artifacts.values())

    assumed = False
    if low.strip().endswith("?") and not re.search(ACTION, low):
        category, start, stages = "question", "answer", []
    elif options and doc_type is None and not wants_stories:
        category, start, stages = "single-deliverable", "options", ["options"]
    elif has_artifacts.get("requirements") and wants_stories:
        category, start, stages = "stories-only", "stories", ["stories"]
    elif any_artifact and re.search(VALIDATE, low):
        category, start, stages = "validate-existing", "validation", ["validation"]
    else:
        category, start, stages = "new-initiative", "ba", list(PIPELINE)
        if doc_type is None:
            doc_type, assumed = ABSENT_DEFAULT_DOC, True

    skills = {}
    for stage in stages:
        picked = []
        for it in items:
            if stage not in it["stages"]:
                continue
            k = it["kind"]
            if k == "domain" and it["id"] not in domains:
                continue
            if k == "doc" and it["doc_type"] != doc_type:
                continue
            if k == "option" and it["id"] not in options:
                continue
            picked.append(it["id"])
        skills[stage] = picked

    return {
        "category": category,
        "start_stage": start,
        "doc_type": doc_type,
        "assumed_doc_type": assumed,
        "domains": domains,
        "options": options,
        "skills": skills,
    }


def _default_manifest() -> Path:
    here = Path(__file__).resolve().parent
    for cand in (here.parent / "manifest.json", here.parent / "skills" / "ba-po" / "manifest.json"):
        if cand.is_file():
            return cand
    raise SystemExit("manifest.json not found")


def main(argv=None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("text")
    ap.add_argument("--has", default="", help="comma list of existing artifacts: ba,validation,requirements,stories")
    ap.add_argument("--manifest")
    a = ap.parse_args(argv)
    manifest = json.loads(Path(a.manifest or _default_manifest()).read_text(encoding="utf-8"))
    has = {k.strip(): True for k in a.has.split(",") if k.strip()}
    print(json.dumps(route(a.text, manifest, has), indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
