from pydantic import BaseModel
from typing import Optional


class WishOut(BaseModel):
    id: int
    title: str
    link: Optional[str]
    description: Optional[str]
    price: Optional[int]
    image_path: str

    class Config:
        from_attributes = True


class WishCreate(BaseModel):
    title: str
    link: Optional[str] = None
    description: Optional[str] = None
    price: Optional[int] = None


class WishUpdate(BaseModel):
    title: Optional[str] = None
    link: Optional[str] = None
    description: Optional[str] = None
    price: Optional[int] = None
