from sqlalchemy import Column, Integer, String
from app.db.database import Base


class Wish(Base):
    __tablename__ = "wishes"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, nullable=False)
    link = Column(String, nullable=True)
    image_path = Column(String, nullable=False)
