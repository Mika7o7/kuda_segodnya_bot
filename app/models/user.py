from sqlalchemy import Column, BigInteger, JSON, DateTime
from datetime import datetime
from .base import Base


class User(Base):
    __tablename__ = "users"

    id = Column(BigInteger, primary_key=True, index=True)
    preferences = Column(JSON, default=dict)
    history = Column(JSON, default=list)
    created_at = Column(DateTime, default=datetime.utcnow)

