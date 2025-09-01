#!/usr/bin/env python3
import os, sys
from huggingface_hub import HfApi, upload_folder, create_repo
HF_TOKEN=os.environ.get("HF_TOKEN")
HF_USER=os.environ.get("HF_USERNAME")
api = HfApi(token=HF_TOKEN)
def publish_folder(local_folder, repo_name, repo_type="model"):
    repo_id=f"{HF_USER}/{repo_name}"
    try:
        api.create_repo(repo_id=repo_id, token=HF_TOKEN, repo_type=repo_type, exist_ok=True)
    except Exception:
        pass
    upload_folder(repo_id=repo_id, repo_type=repo_type, folder_path=local_folder, token=HF_TOKEN)
    print("uploaded", local_folder, "to", repo_id)
if __name__=="__main__":
    publish_folder(sys.argv[1], sys.argv[2], repo_type=sys.argv[3] if len(sys.argv)>3 else "model")
