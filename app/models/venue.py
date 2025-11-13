from sqlalchemy import Column, Integer, String, Float, JSON, Text
from .base import Base

class Venue(Base):
    __tablename__ = "venues"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True, nullable=False)
    type = Column(String)
    cuisine = Column(String)
    avg_check = Column(String)
    atmosphere = Column(String)
    location = Column(String)
    address = Column(Text)
    rating = Column(Float, default=0.0)
    photo_url = Column(Text, nullable=True)
    map_url = Column(Text, nullable=True)
    tags = Column(JSON, default=list)