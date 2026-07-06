from sqlalchemy import Column, Integer, String, Text, DateTime
from sqlalchemy.sql import func
from app.database import Base


class URL(Base):
    __tablename__ = "urls"

    id = Column(Integer, primary_key=True)
    original_url = Column(Text, nullable=False)
    short_code = Column(String(10), nullable=False, unique=True, index=True)
    short_url = Column(Text, nullable=False)
    created_at = Column(DateTime, nullable=False, server_default=func.now())
    
