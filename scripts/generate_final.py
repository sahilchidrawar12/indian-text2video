#!/usr/bin/env python3
# generate_final.py - loads best model or base and creates short demo video (prototype)
import os, sys
from pathlib import Path
import torch, imageio, numpy as np
from diffusers import StableDiffusionPipeline
ROOT=Path(__file__).resolve().parent.parent
BEST=ROOT/"models"/"best"
device="cpu"
if torch.backends.mps.is_available(): device="mps"
elif torch.cuda.is_available(): device="cuda"
model_to_load=str(BEST) if BEST.exists() else "runwayml/stable-diffusion-v1-5"
print("loading",model_to_load,"on",device)
pipe=StableDiffusionPipeline.from_pretrained(model_to_load, torch_dtype=torch.float32)
pipe=pipe.to(device)
prompt="A joyful modern Indian wedding in cinematic style"
frames=[]
for i in range(8):
    out=pipe(prompt, guidance_scale=7.5)
    frames.append(np.array(out.images[0]))
outpath=ROOT/"outputs"/"final_demo.mp4"
imageio.mimwrite(str(outpath), frames, fps=6, codec="libx264")
print("wrote demo",outpath)
