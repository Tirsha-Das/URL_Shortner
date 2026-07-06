from fastapi import APIRouter, Depends, HTTPException
from fastapi.responses import RedirectResponse
from sqlalchemy.orm import Session
from app.database import get_db
from app.schemas import URLRequest, URLResponse
from app.crud import create_short_url, get_original_url
from app.config import settings

router = APIRouter()


@router.get("/health")
def health():
    return {"status": "healthy", "message": "URL Shortener API is running"}


@router.post("/link_shortener", response_model=URLResponse)
def shorten_link(request: URLRequest, db: Session = Depends(get_db)):
    url = create_short_url(db, str(request.url))
    print(f"Created short URL: {url.short_url}")
    return URLResponse(
        original_url=url.original_url,
        short_url=url.short_url,
        short_code=url.short_code,
    )


@router.get("/{short_code}")
def redirect_to_original(short_code: str, db: Session = Depends(get_db)):
    url = get_original_url(db, short_code)
    if not url:
        raise HTTPException(status_code=404, detail="Short URL not found")
    return RedirectResponse(url=url.original_url)
