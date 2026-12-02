import os
import tempfile
from fastapi import FastAPI, HTTPException, BackgroundTasks
from fastapi.responses import FileResponse
import yt_dlp

app = FastAPI()

COOKIE_PATH = "/etc/secrets/cookies.txt"

@app.get("/")
def health_check():
    return {"status": "yt-dlp service running", "cookies_loaded": os.path.exists(COOKIE_PATH)}

@app.get("/download")
def download_video(url: str, background_tasks: BackgroundTasks):
    temp_dir = tempfile.mkdtemp()
    output_template = os.path.join(temp_dir, "%(title)s.%(ext)s")
    
    ydl_opts = {
        "format": "best[ext=mp4]/best",
        "outtmpl": output_template,
        "quiet": True,
    }
    
    # Render Secret File থাকলে সেটি ব্যবহার করবে
    if os.path.exists(COOKIE_PATH):
        ydl_opts["cookiefile"] = COOKIE_PATH
    
    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(url, download=True)
            filename = ydl.prepare_filename(info)
            
        background_tasks.add_task(os.remove, filename)
        
        return FileResponse(
            path=filename,
            filename=os.path.basename(filename),
            media_type="video/mp4"
        )
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))
