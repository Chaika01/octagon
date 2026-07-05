from app.db.db import SessionLocal
from app.db.crud import get_category_all, get_book_all



def show_db():

    db = SessionLocal()
    categories = get_category_all(db)
    print("\nTable of Categories:")
    for cat in categories:
        print(f"id= {cat.id}, title= {cat.title}")
    
    books = get_book_all(db)
    print("\nTable of Books:")
    for book in books:
        print(f"id= {book.id}, title= {book.title}, price= {book.price}, description= {book.description}, url= {book.url}, category_id= {book.category_id}")
    print()
if __name__ == "__main__":
    show_db()
