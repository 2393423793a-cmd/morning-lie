import os
from pathlib import Path

ENTRY = "I won't check my phone in bed today, I tell myself, one eye open, thumb already scrolling past the same three apps."

out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out.mkdir(parents=True, exist_ok=True)
(out / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
