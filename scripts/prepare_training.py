#!/usr/bin/env python3
# prepare_training.py - basic preprocess: copy images to datasets/processed and dedupe by hash
import os, shutil
from pathlib import Path
from PIL import Image
import imagehash
ROOT = Path(__file__).resolve().parent.parent
RAW = ROOT / "datasets" / "raw"
PROC = ROOT / "datasets" / "processed"
PROC.mkdir(parents=True, exist_ok=True)
hashes=set()
count=0
for p in RAW.rglob("*"):
    if p.suffix.lower() not in [".jpg",".jpeg",".png"]: continue
    try:
        im=Image.open(p).convert("RGB")
        ph=str(imagehash.phash(im))
        if ph in hashes: continue
        hashes.add(ph)
        im=im.resize((512,512))
        out=PROC/p.name
        im.save(out)
        count+=1
    except Exception as e:
        print("skip",p,e)
print("processed",count,"images")
