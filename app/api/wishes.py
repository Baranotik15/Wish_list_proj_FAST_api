from fastapi import APIRouter, Depends, UploadFile, File, Form, HTTPException, Response
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from app.db.database import AsyncSessionLocal
from app.models.wish import Wish
from app.schemas.wish import WishOut
import os
import uuid


router = APIRouter()


async def get_db():
    async with AsyncSessionLocal() as session:
        yield session


@router.get("/", response_model=list[WishOut])
async def get_wishes(db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(Wish))
    return result.scalars().all()


@router.get("/{wish_id}", response_model=WishOut)
async def get_wish(wish_id: int, db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(Wish).where(Wish.id == wish_id))
    wish = result.scalar_one_or_none()
    if not wish:
        raise HTTPException(status_code=404, detail="Wish not found")
    return wish


@router.post("/", response_model=WishOut)
async def post_wish(
    title: str = Form(...),
    description: str | None = Form(None),
    price: int | None = Form(None),
    link: str | None = Form(None),
    image: UploadFile = File(...),
    db: AsyncSession = Depends(get_db)
):
    filename = f"{uuid.uuid4()}_{image.filename}"
    file_path = f"static/img/{filename}"

    with open(file_path, "wb") as f:
        f.write(await image.read())

    wish = Wish(
        title=title,
        link=link,
        description=description,
        price=price,
        image_path=file_path
    )

    db.add(wish)
    await db.commit()
    await db.refresh(wish)
    return wish


@router.patch("/{wish_id}", response_model=WishOut)
async def update_wish(
    wish_id: int,
    title: str | None = Form(None),
    description: str | None = Form(None),
    price: int | None = Form(None),
    link: str | None = Form(None),
    image: UploadFile | None = File(None),
    db: AsyncSession = Depends(get_db)
):
    result = await db.execute(select(Wish).where(Wish.id == wish_id))
    wish = result.scalar_one_or_none()
    if not wish:
        raise HTTPException(status_code=404, detail="Wish not found")

    if title is not None:
        wish.title = title
    if description is not None:
        wish.description = description
    if price is not None:
        wish.price = price
    if link is not None:
        wish.link = link

    if image is not None:
        if os.path.exists(wish.image_path):
            os.remove(wish.image_path)

        filename = f"{uuid.uuid4()}_{image.filename}"
        new_path = f"static/img/{filename}"

        with open(new_path, "wb") as f:
            f.write(await image.read())

        wish.image_path = new_path

    await db.commit()
    await db.refresh(wish)
    return wish


from sqlalchemy import delete

@router.delete("/{wish_id}", status_code=204)
async def delete_wish(wish_id: int, db: AsyncSession = Depends(get_db)):

    result = await db.execute(select(Wish.image_path).where(Wish.id == wish_id))
    image_path = result.scalar_one_or_none()

    if not image_path:
        raise HTTPException(status_code=404, detail="Wish not found")

    if os.path.exists(image_path):
        os.remove(image_path)

    await db.execute(delete(Wish).where(Wish.id == wish_id))
    await db.commit()
