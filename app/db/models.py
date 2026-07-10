from sqlalchemy import Column, Integer, String, Float, ForeignKey
from sqlalchemy.orm import Relationship
from .db import Base


class Books(Base):
    __tablename__ = 'books'

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, nullable=False)
    description = Column(String, nullable=True)
    price = Column(Float, nullable=False)
    url = Column(String, nullable=True)
    category_id = Column(Integer, ForeignKey('categories.id'), nullable=False)
    
    category = Relationship("Category", back_populates="books")

class Category(Base):
    __tablename__ = 'categories'

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, nullable=False, unique=True)
    
    books = Relationship("Books", back_populates='category')

