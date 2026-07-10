from app.db.db import engine, SessionLocal
from app.db import models
from app.db.crud import create_book, create_category, get_category_all, get_book_all, get_category_by_title


def init_db():
    models.Base.metadata.create_all(bind=engine)

    db = SessionLocal()

    # categories
    categories = ['comedy','science']
    for i in categories:
        if(get_category_by_title(db, i)):
            print(f"category {i} exists")
        else: 
            create_category(db,i)
    
    books = {
        "comedy":[{"title": "book1",
                   "description": "some desc",
                   "price": 105,
                   "url": "https://book1.unknown",
                   "category_id":1
                   },{
                   "title": "book2",
                   "description": "another desc",
                   "price": 203,
                   "url": "broken url",
                   "category_id":1
                   }],
        "science":[{"title": "cool book",
                   "description": "very cool book",
                   "price": 10,
                   "url": "no url",
                   "category_id":2
                   },{
                   "title": "mine book",
                   "description": "be honest not my book",
                   "price": 1,
                   "url": "asd",
                   "category_id":2
                   }],
    }
    for cat,book_data in books.items():
        category = db.query(models.Category).filter(models.Category.title == cat).first()
        if not category:
            continue
        print(f'cat name {category}, cat id : {category.id}')
        for i in book_data:
            book = create_book(db,
                title=i["title"],
                desc=i["description"],
                price=i["price"],
                url=i["url"],
                cat_id=category.id
            )
            print(f"book {book.title} with id: {book.id} created")

    all_cat = get_category_all(db)
    all_books = get_book_all(db)
    print(f'amount of cat: {len(all_cat)}')
    print(f'amount of books: {len(all_books)}')

    db.close()

if __name__ == "__main__":
    init_db()
