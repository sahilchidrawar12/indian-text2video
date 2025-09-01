#!/usr/bin/env python3
from fastapi import FastAPI, Form, UploadFile, File
import uvicorn, os, json, uuid
from pathlib import Path
ROOT=Path(__file__).resolve().parent.parent
REV=ROOT/"reviews"; REV.mkdir(exist_ok=True)
API_KEY=os.environ.get("HR_API_KEY","secret")
app=FastAPI()
@app.post("/submit")
async def submit(prompt: str = Form(...), model_version: str = Form(...), image: UploadFile = File(...), key: str = Form(...)):
    if key!=API_KEY: return {"error":"unauth"}
    rid=uuid.uuid4().hex
    d=REV/rid; d.mkdir()
    with open(d/"meta.json","w") as f: json.dump({"prompt":prompt,"model":model_version},f)
    with open(d/"img.bin","wb") as f: f.write(await image.read())
    return {"id":rid}
@app.post("/decision")
async def decision(id: str = Form(...), decision: str = Form(...), key: str = Form(...)):
    if key!=API_KEY: return {"error":"unauth"}
    d=REV/id
    with open(d/"decision.json","w") as f: json.dump({"decision":decision},f)
    return {"ok":True}
if __name__=="__main__":
    uvicorn.run(app, host="0.0.0.0", port=8700)
