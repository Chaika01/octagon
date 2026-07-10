from sqlalchemy.orm import Session
from . import models
from typing import Optional

#category

def create_category(session, title):     #post
    db_cat = models.Category(title=title)
    session.add(db_cat)
    session.commit()
    session.refresh(db_cat)
    return db_cat


def get_category_by_id(session, cat_id): #get
    return session.query(models.Category).filter(models.Category.id == cat_id).first()

def get_category_by_title(session,cat_title):
    return session.query(models.Category).filter(models.Category.title == cat_title).first()

def get_category_all(session):
    return session.query(models.Category).all()

def update_category(session, id, title): #put
    category = get_category_by_id(session,id)
    if category:
        category.title = title
        session.commit()
        session.refresh(category)
        return category
    return None

def delete_category(session, cat_id): #del
    category = get_category_by_id(session, cat_id)
    if category:
        session.delete(category)
        session.commit()
        return True
    return False


#book

def create_book(session,title,description,price,url,category_id): #post
    db_book = models.Books(
            title=title,
            description = description,
            price = price,
            url = url,
            category_id = category_id
        )
    session.add(db_book)
    session.commit()
    session.refresh(db_book)
    return db_book

def get_book_by_id(session, book_id): #get
    return session.query(models.Books).filter(models.Books.id == book_id).first() 

def get_books(session, cat_id: Optional[int] = None):
    books = session.query(models.Books)
    if cat_id is not None:
        books = books.filter(models.Books.category_id == cat_id)
    return books


def update_book(session, id, title=None, description=None, price=None,url=None,category_id=None): #put
    book = get_book_by_id(session, id)
    if book:
        if title is not None:
            book.title = title
        if description is not None:
            book.description = description
        if price is not None:
            book.price = price
        if url is not None:
            book.url = url
        if category_id is not None:
            book.category_id = category_id
        session.commit()
        session.refresh(book)
        return book
    return None


def delete_book(session, id): #del
    book = get_book_by_id(session, id)
    if(book):
        session.delete(book)
        session.commit()
        return True
    return False



