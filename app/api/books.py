from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.orm import Session
from typing import List, Optional

from app.db.db import get_db
from app.db import crud
from app import schemas

router = APIRouter(prefix="/books", tags=["books"])

@router.get("/", response_model=List[schemas.Book])
def get_books(category_id: Optional[int] = None, db: Session = Depends(get_db)):
    books = crud.get_books(db, category_id)
    return books

@router.get("/{book_id}", response_model=schemas.Book)
def get_book_by_id(book_id:int, db: Session = Depends(get_db)):
    book = crud.get_book_by_id(db,book_id)
    if book is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Book not found")
    return book

@router.post("/", response_model=schemas.Book, status_code=status.HTTP_201_CREATED)
def create_book(book: schemas.BookCreate, db: Session = Depends(get_db)):
    category = crud.get_category_by_id(db,book.category_id)
    if category is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"Category with id: {book.category_id} not found")
    db_book = crud.create_book(db, **book.model_dump())
    return db_book

@router.put("/{book_id}", response_model=schemas.Book)
def update_book(book_id:int, book_update: schemas.BookUpdate, db: Session = Depends(get_db)):
    db_book = crud.get_book_by_id(db,book_id)
    if db_book is None: 
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Book not found")
    
    if book_update.category_id is not None:
        db_cat = crud.get_category_by_id(db, book_update.category_id)
        if db_cat is None:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"Category with id: {book_update.category_id} not found")
        
    new_book_upd = book_update.model_dump()
    new_book_upd["id"] = book_id
    new_book = crud.update_book(db, **new_book_upd)
    return new_book


@router.delete("/{book_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_book(book_id:int, db: Session = Depends(get_db)):
    success = crud.delete_book(db,book_id)
    if not success:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Book not found") 
    return None

