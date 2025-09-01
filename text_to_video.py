#!/usr/bin/env python3
import os, sys, subprocess
from pathlib import Path
from dotenv import load_dotenv
load_dotenv()

ROOT = Path(__file__).resolve().parent
SCRIPTS = ROOT / "scripts"

print("[MAIN] update datasets")
subprocess.run([sys.executable, str(SCRIPTS / "auto_update.py")], check=False)

print("[MAIN] run train manager")
subprocess.run([sys.executable, str(SCRIPTS / "train_manager.py")], check=False)

print("[MAIN] generate final demo")
subprocess.run([sys.executable, str(SCRIPTS / "generate_final.py")], check=False)
