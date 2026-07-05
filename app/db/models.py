from sqlalchemy import Column, Integer, String, Float, ForeignKey
from sqlalchemy.orm import Relationship
from .db import Base


class books(Base):
    __tablename__ = 'books'

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, nullable=False)
    description = Column(String, nullable=True)
    price = Column(Float, nullable=False)
    url = Column(String, nullable=True)
    category_id = Column(Integer, ForeignKey('categories.id'), nullable=False)
    
    category = Relationship("category", back_populates="books")

class category(Base):
    __tablename__ = 'categories'

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, nullable=False, unique=True)
    
    books = Relationship("books", back_populates='category')

