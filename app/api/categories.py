from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List

from app.db.db import get_db
from app.db import crud
from app import schemas

router = APIRouter(prefix="/categories", tags=["categories"])

@router.get("/", response_model=List[schemas.Category])
def get_categories(db: Session = Depends(get_db)):
    return crud.get_category_all(db)

@router.get("/{category_id}", response_model=schemas.Category)
def get_category_by_id(category_id: int, db: Session = Depends(get_db)):
    category = crud.get_category_by_id(db,category_id)
    if category is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="category not found")
    return category

@router.post("/", response_model=schemas.Category, status_code=status.HTTP_201_CREATED)
def create_category(category: schemas.CategoryCreate, db: Session = Depends(get_db)):
    db_category = crud.create_category(db, **category.model_dump())
    return db_category

@router.put("/{category_id}", response_model=schemas.Category)
def update_category(category_id:int, cat_update:schemas.CategoryUpdate, db: Session = Depends(get_db)):
    cat_upd = cat_update.model_dump()
    cat_upd["id"] = category_id
    cat = crud.update_category(db, **cat_upd)
    if cat is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="category not found")
    return cat

@router.delete("/{category_id}", response_model=schemas.Category)
def delete_category(category_id:int, db: Session = Depends(get_db)):
    success = crud.delete_category(db,category_id)
    if not success:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="category not found")
    return None




