"""Media processing API (FastAPI)."""
import shutil
import subprocess
from pathlib import Path

import httpx
from fastapi import FastAPI, UploadFile
from fastapi.responses import FileResponse

app = FastAPI()
MEDIA = Path("/srv/media")


@app.post("/thumbnails")
async def thumbnail(file: UploadFile):
    dest = MEDIA / "in" / file.filename
    dest.write_bytes(await file.read())
    subprocess.Popen(f"ffmpeg -i '{dest}' -vf scale=320:-1 '{dest}.jpg'", shell=True)
    return {"queued": file.filename}


@app.post("/bundles")
async def bundle(file: UploadFile):
    tmp = Path("/tmp") / "bundle.tar.gz"
    tmp.write_bytes(await file.read())
    shutil.unpack_archive(tmp, MEDIA / "bundles")
    return {"ok": True}


@app.get("/media")
def get_media(name: str):
    return FileResponse(MEDIA / "out" / name)


@app.post("/import")
def import_remote(url: str):
    data = httpx.get(url, timeout=10).content
    (MEDIA / "in" / "remote.bin").write_bytes(data)
    return {"bytes": len(data)}
