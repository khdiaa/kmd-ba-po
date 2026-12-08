"""Validate skills/ba-po/manifest.json against the files on disk. Stdlib only."""
import json
import re
import sys
from pathlib import Path

KINDS = {"skill", "domain", "doc", "story", "option", "standard", "template"}
STAGES = {"ba", "validation", "requirements", "stories", "options"}
DOC_TYPES = {"BRD", "FRD", "PRD", "SRS"}


def load_manifest(root: Path) -> dict:
    return json.loads((Path(root) / "manifest.json").read_text(encoding="utf-8"))


def parse_frontmatter(text: str) -> dict:
    """Minimal `---` block parser: `key: value` lines, folded `>`/`|` blocks."""
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        return {}
    out, key = {}, None
    for ln in lines[1:]:
        if ln.strip() == "---":
            break
        m = re.match(r"^([A-Za-z_][\w-]*):\s*(.*)$", ln)
        if m and not ln.startswith((" ", "\t")):
            key, val = m.group(1), m.group(2).strip()
            if val in (">", "|", ">-", "|-"):
                val = ""
            out[key] = val.strip("\"'")
        elif key and ln.strip():
            out[key] = (out[key] + " " + ln.strip()).strip()
    return out


def validate(root: Path) -> list:
    root = Path(root)
    errors = []
    try:
        manifest = load_manifest(root)
    except (OSError, ValueError) as exc:
        return [f"manifest.json unreadable: {exc}"]
    if manifest.get("version") != 1:
        errors.append("manifest version must be 1")
    seen, listed = set(), set()
    for it in manifest.get("items", []):
        iid = it.get("id", "<missing id>")
        if iid in seen:
            errors.append(f"duplicate id: {iid}")
        seen.add(iid)
        if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", str(iid)):
            errors.append(f"id not kebab-case: {iid}")
        if it.get("kind") not in KINDS:
            errors.append(f"{iid}: bad kind {it.get('kind')!r}")
        st = it.get("stages") or []
        if not st or not set(st) <= STAGES:
            errors.append(f"{iid}: bad stages {st!r}")
        if it.get("kind") == "doc" and it.get("doc_type") not in DOC_TYPES:
            errors.append(f"{iid}: doc needs doc_type in {sorted(DOC_TYPES)}")
        path = root / it.get("path", "")
        listed.add(path.resolve())
        if not path.is_file():
            errors.append(f"{iid}: missing file {it.get('path')}")
        elif path.suffix == ".md" and it.get("kind") != "template":
            fm = parse_frontmatter(path.read_text(encoding="utf-8"))
            if "name" not in fm or not fm.get("description"):
                errors.append(f"{iid}: frontmatter needs name and description ({it.get('path')})")
    lib = root / "library"
    if lib.is_dir():
        for p in lib.rglob("*"):
            if p.is_file() and p.resolve() not in listed:
                errors.append(f"orphan library file: {p.relative_to(root).as_posix()}")
    return errors


if __name__ == "__main__":
    errs = validate(Path(sys.argv[1] if len(sys.argv) > 1 else "skills/ba-po"))
    for e in errs:
        print(e)
    sys.exit(1 if errs else 0)
