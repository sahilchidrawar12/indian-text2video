#!/usr/bin/env python3
import os, sys, subprocess, time, json, shutil
from pathlib import Path
ROOT=Path(__file__).resolve().parent.parent
SCRIPTS=ROOT/"scripts"
MODELS=ROOT/"models"/"versions"
BEST=ROOT/"models"/"best"
MODELS.mkdir(parents=True, exist_ok=True)
patience=int(os.environ.get("TRAIN_MANAGER_PATIENCE","2"))
min_delta=float(os.environ.get("TRAIN_MANAGER_MIN_DELTA","0.005"))
max_rounds=int(os.environ.get("TRAIN_MANAGER_MAX_ROUNDS","6"))
best_score=-999
patience_count=0
round_idx=0
from scripts.evaluator import evaluate_model
from scripts.push_to_hf import publish_folder
HF_USER=os.environ.get("HF_USERNAME","your-hf-username")
while round_idx<max_rounds and patience_count<patience:
    round_idx+=1
    print("=== Round",round_idx,"===")
    rc=os.system(f"{sys.executable} {SCRIPTS/'finetune.py'}")
    if rc!=0:
        print("finetune failed"); break
    # find latest
    versions=sorted([d for d in MODELS.iterdir() if d.is_dir()])
    latest=versions[-1]
    print("latest:",latest)
    # publish
    try:
        publish_folder(str(latest), f"indian-text2video-v{round_idx}", repo_type="model")
    except Exception as e:
        print("publish failed",e)
    score=evaluate_model(str(latest))
    if score>=best_score+min_delta:
        print("improved",score,">",best_score)
        best_score=score
        patience_count=0
        if BEST.exists(): shutil.rmtree(BEST)
        shutil.copytree(latest, BEST)
        publish_folder(str(BEST), "indian-text2video-best", repo_type="model")
    else:
        patience_count+=1
        print("no improve",patience_count,"/",patience)
    time.sleep(3)
print("manager done. best_score",best_score)
