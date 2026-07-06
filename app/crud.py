from sqlalchemy.orm import Session
from app.models import URL
from app.utils import generate_short_code
from app.config import settings

def create_short_url(db: Session, original_url: str) -> URL:
    short_code = generate_short_code()
    while db.query(URL).filter(URL.short_code == short_code).first():
        short_code = generate_short_code()

    short_url = f"{settings.base_url}/{short_code}"
    url = URL(short_code=short_code, original_url=original_url, short_url=short_url)
    db.add(url)
    db.commit()
    db.refresh(url)
    return url


def get_original_url(db: Session, short_code: str) -> URL | None:
    return db.query(URL).filter(URL.short_code == short_code).first()
