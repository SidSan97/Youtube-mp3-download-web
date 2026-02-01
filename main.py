import os
import re
from urllib.parse import quote, unquote, urlparse

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel
from pytube.exceptions import PytubeError, VideoUnavailable

from services.PytubeService import PytubeService

app = FastAPI()

app.mount("/css", StaticFiles(directory="resources/css"), name="css")
app.mount("/js", StaticFiles(directory="resources/js"), name="js")

DOWNLOADS_DIR = "Downloads"

# Padrões de URL válidos do YouTube
YOUTUBE_PATTERNS = [
    r"(?:https?://)?(?:www\.)?youtube\.com/watch\?v=[\w-]+",
    r"(?:https?://)?(?:www\.)?youtube\.com/embed/[\w-]+",
    r"(?:https?://)?(?:www\.)?youtube\.com/v/[\w-]+",
    r"(?:https?://)?youtu\.be/[\w-]+",
]


def is_valid_youtube_url(url: str) -> bool:
    """Verifica se a URL é um link válido do YouTube."""
    if not url or not url.strip():
        return False
    url = url.strip()
    try:
        parsed = urlparse(url)
        if parsed.scheme and parsed.scheme not in ("http", "https"):
            return False
    except Exception:
        return False
    return any(re.search(pattern, url) for pattern in YOUTUBE_PATTERNS)


class DownloadRequest(BaseModel):
    url: str


@app.get("/")
def read_root():
    return FileResponse("resources/views/index.html")


@app.post("/download")
def download_video(request: DownloadRequest):
    url = request.url.strip()
    if not is_valid_youtube_url(url):
        raise HTTPException(
            status_code=400,
            detail="URL inválida. Cole um link do YouTube (ex: youtube.com/watch?v=... ou youtu.be/...)",
        )

    pytube_service = PytubeService()
    try:
        file_path = pytube_service.download_video(url)
    except VideoUnavailable:
        raise HTTPException(
            status_code=404,
            detail="Vídeo indisponível. O vídeo pode ter sido removido ou ser privado.",
        )
    except PytubeError as e:
        raise HTTPException(
            status_code=400,
            detail=f"Erro ao acessar o YouTube: {str(e)}",
        )
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Erro ao processar o vídeo: {str(e)}",
        )

    filename = os.path.basename(file_path)
    download_url = f"/file?filename={quote(filename)}"
    return {
        "message": "Download concluído com sucesso",
        "download_url": download_url,
        "filename": filename,
    }


@app.get("/file")
def get_file(filename: str):
    filename = unquote(filename)
    if ".." in filename or "/" in filename or "\\" in filename:
        raise HTTPException(status_code=400, detail="Nome de arquivo inválido")
    file_path = os.path.join(DOWNLOADS_DIR, filename)
    if not os.path.exists(file_path):
        raise HTTPException(status_code=404, detail="Arquivo não encontrado")
    return FileResponse(
        file_path,
        filename=filename,
        media_type="audio/mpeg",
    )
