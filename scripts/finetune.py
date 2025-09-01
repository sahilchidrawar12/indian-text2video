#!/usr/bin/env python3
import os, sys
from pathlib import Path
ROOT=Path(__file__).resolve().parent.parent
VERSIONS=ROOT/"models"/"versions"
VERSIONS.mkdir(parents=True, exist_ok=True)
i=1
while (VERSIONS/f"v{i}").exists():
    i+=1
out=VERSIONS/f"v{i}"
out.mkdir()
print("[FINETUNE] launching training into",out)
# call actual training (placeholder)
rc=os.system(f"{sys.executable} scripts/run_training_script.py --output_dir {out}")
if rc!=0:
    open(out/"FAILED","w").write("training failed")
else:
    print("[FINETUNE] training finished. metadata created.")
