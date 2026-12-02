import os
from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
import yt_dlp

app = FastAPI()

@app.get("/")
def health_check():
    return {"status": "yt-dlp service running"}

@app.get("/info")
def get_info(url: str):
    ydl_opts = {"quiet": True, "no_warnings": True}
    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(url, download=False)
            return {"title": info.get("title"), "duration": info.get("duration")}
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))
