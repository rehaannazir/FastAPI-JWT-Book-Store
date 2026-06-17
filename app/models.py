from sqlmodel import SQLModel, Field
from typing import Optional
from datetime import datetime

class Book(SQLModel, table = True):

    id : Optional[int] = Field(default=None, primary_key=True)
    name : str
    author : str
    price : float


class createBook(SQLModel):

    name : str
    author : str
    price : float

class getBook(SQLModel):

    id : int
    name : str
    author : str
    price : float

class updateBook(SQLModel):

    name : Optional[str] = None
    author : Optional[str] = None
    price : Optional[float] = None

class Order(SQLModel, table=True):

    id : Optional[int] = Field(default=None, primary_key=True)
    user_name : str
    book_name : str
    price : float
    time : datetime = Field(default_factory=datetime.now)

class createOrder(SQLModel):

    book_name : str

class getOrder(SQLModel):

    id : int
    user_name : str
    book_name : str
    price : float
    time : datetime 

class updateOrder(SQLModel):

    user_name : Optional[str] = None
    book_name : Optional[str] = None