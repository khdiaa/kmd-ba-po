import sys
from pathlib import Path

# Tools ship inside the skill folder so plugin and plain-copy installs both carry them.
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "skills" / "ba-po"))
