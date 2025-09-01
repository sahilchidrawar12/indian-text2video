#!/usr/bin/env python3
# auto_update.py - search HF datasets and download new ones (simple)
import os, json, requests, time
from huggingface_hub import snapshot_download

ROOT = os.path.dirname(os.path.dirname(__file__))
DATADIR = os.path.join(ROOT, "datasets", "raw")
CATALOG = os.path.join(ROOT, "datasets", "catalog.json")
os.makedirs(DATADIR, exist_ok=True)
if not os.path.exists(CATALOG):
    with open(CATALOG, "w") as f:
        json.dump({"datasets":[]}, f)

queries = [
 "indian faces","indian festivals","indian clothing","bollywood","indian wedding","india street"
]

def hf_search(q):
    r = requests.get(f"https://huggingface.co/api/datasets?search={q}")
    if r.status_code!=200:
        return []
    return r.json()

with open(CATALOG) as f:
    catalog = json.load(f)

found = []
for q in queries:
    try:
        items = hf_search(q)
        for d in items:
            did = d.get("id")
            if not did: continue
            if did in [x.get("id") for x in catalog["datasets"]]:
                continue
            try:
                print("Downloading", did)
                path = snapshot_download(repo_id=did, repo_type="dataset", local_dir=DATADIR)
                catalog["datasets"].append({"id": did, "path": path, "fetched_at": time.time()})
                with open(CATALOG,"w") as f:
                    json.dump(catalog,f,indent=2)
            except Exception as e:
                print("download failed",did,e)
    except Exception as e:
        print("search failed", q, e)

print("done")
