"""Build dist/ba-po.zip for upload in the Claude app (Settings > Skills > upload).
The zip holds one folder, ba-po/, with SKILL.md at its top, as the app expects."""
import zipfile
from pathlib import Path

root = Path(__file__).resolve().parent
src = root / "skills" / "ba-po"
out = root / "dist" / "ba-po.zip"
out.parent.mkdir(exist_ok=True)
with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
    for p in sorted(src.rglob("*")):
        if p.is_file() and "__pycache__" not in p.parts:
            z.write(p, Path("ba-po") / p.relative_to(src))
print(f"Wrote {out} ({out.stat().st_size // 1024} KB)")
