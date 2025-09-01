#!/usr/bin/env python3
print("Prototype test - ensure environment is OK")
import sys, torch
print("python",sys.version)
print("torch",torch.__version__)
print("cuda",torch.cuda.is_available(),"mps",torch.backends.mps.is_available())
