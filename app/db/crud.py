from sqlalchemy.orm import Session
from . import models

#category

def create_category(session, title):     #post
    db_cat = models.category(title=title)
    session.add(db_cat)
    session.commit()
    session.refresh(db_cat)
    return db_cat


def get_category_by_id(session, cat_id): #get
    return session.query(models.category).filter(models.category.id == cat_id).first()

def get_category_by_title(session,cat_title):
    return session.query(models.category).filter(models.category.title == cat_title).first()

def get_category_all(session):
    return session.query(models.category).all()

def update_category(session, cat_id, new_title): #put
    category = get_category_by_id(session,cat_id)
    if category:
        category.title = new_title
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

def create_book(session,title,desc,price,url,cat_id): #post
    db_book = models.books(
            title=title,
            description = desc,
            price = price,
            url = url,
            category_id = cat_id
        )
    session.add(db_book)
    session.commit()
    session.refresh(db_book)
    return db_book

def get_book_by_id(session, book_id): #get
    return session.query(models.books).filter(models.books.id == book_id).first() 

def get_book_by_category(session,cat_id):
    return session.query(models.books).filter(models.books.category_id == cat_id).all()

def get_book_all(session):
    return session.query(models.books).all()


def update_book(session, id, title=None, desc=None, price=None,url=None,cat_id=None): #put
    book = get_book_by_id(session, id)
    if book:
        if title is not None:
            book.title = title
        if desc is not None:
            book.description = desc
        if price is not None:
            book.price = price
        if url is not None:
            book.url = url
        if cat_id is not None:
            book.category_id = cat_id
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



