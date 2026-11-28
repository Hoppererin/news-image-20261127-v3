# news-image-20261127 v3 entry program (Python 3.13, standard library only).
# Copies the pre-rendered entry.png beside this file to /output/entry.png.
# No network. Deterministic: both grader runs write identical bytes.
import os
import shutil
from pathlib import Path

src = Path(__file__).resolve().parent / "entry.png"
out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out_dir.mkdir(parents=True, exist_ok=True)
shutil.copyfile(src, out_dir / "entry.png")
