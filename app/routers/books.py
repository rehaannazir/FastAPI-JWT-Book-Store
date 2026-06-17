import shutil
from fastapi import APIRouter, status, Depends, HTTPException, BackgroundTasks, UploadFile, File
from app.models import getBook, createBook, updateBook, Book
from sqlmodel import Session, select
from app.database import get_session
from app.logger import logger

router = APIRouter(
    prefix="/books",
    tags = ["Books"]
)

def write_log(message : str):

    with open("book_summary.txt", "a") as file:

        file.write(message)

@router.post("/", response_model=getBook, status_code=status.HTTP_201_CREATED)
def create_book(book : createBook, background_task : BackgroundTasks ,session : Session = Depends(get_session)):

    try:
        new_book = Book(
            name = book.name,
            author = book.author,
            price = book.price
        )

        session.add(new_book)
        session.commit()
        session.refresh(new_book)

        logger.info(f"Book is created successfully, Named: {book.name}")

        background_task.add_task(write_log, f"New book is created successfully! Named: {book.name} \n")

        return new_book

    except Exception as e:

        logger.error(f"There is some error in created that book. Error : {e}")

        raise HTTPException(
            status_code = status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="There is some internal error in creating that book"
        )


@router.get("/",  response_model=list[getBook], status_code=status.HTTP_200_OK)
def get_books(session : Session = Depends(get_session)):

    try:

        item = select(Book)
        books = session.exec(item).all()

        if not books:

            logger.warning("Currently books are unavailable!")

            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Books are not available."
            )
        
        logger.info(f"All books are fetched successfully")

        return books
    
    except Exception as e:

        logger.error(f"There is some internal in fetching books : {e}")

        raise HTTPException(
            status_code = status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="There is some internal error in fetching books"
        )
    
@router.get("/{book_id}",  response_model=getBook, status_code=status.HTTP_200_OK)
def get_books(book_id : int, session : Session = Depends(get_session)):

    try:

        book = session.get(Book,book_id)

        if not book:

            logger.warning("No such book is present")

            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="No such book found."
            )
        
        logger.info(f"Book fetched successfully, Named: {book.name}")

        return book
    
    except Exception as e:

        logger.error(f"There is some internal in fetching book : {e}")

        raise HTTPException(
            status_code = status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="There is some internal error in fetching book"
        )

@router.put("/{book_id}", response_model=getBook, status_code=status.HTTP_200_OK)
def update_book(
    book: createBook,
    book_id: int,
    background_task: BackgroundTasks,
    session: Session = Depends(get_session)
):

    try:
        fetch_book = session.get(Book, book_id)

        if not fetch_book:
            logger.warning("No such book is found")

            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="No such book found."
            )

        input_book = book.model_dump()

        input_book.pop("id", None)

        for key, val in input_book.items():
            setattr(fetch_book, key, val)

        session.add(fetch_book)
        session.commit()
        session.refresh(fetch_book)

        logger.info(f"Book replaced successfully, Named: {fetch_book.name}")

        background_task.add_task(
            write_log,
            f"Book replaced successfully: {fetch_book.name}\n"
        )

        return fetch_book

    except HTTPException:
        raise

    except Exception as e:
        logger.error(f"Internal error in replacing book: {e}")

        raise HTTPException(
            status_code=500,
            detail="Internal error in replacing book"
        )

@router.patch("/{book_id}",  response_model=getBook, status_code=status.HTTP_200_OK)
def get_books(book : updateBook, book_id : int, background_task : BackgroundTasks ,session : Session = Depends(get_session)):

    try:

        fetch_book = session.get(Book,book_id)

        if not fetch_book:

            logger.warning("No such book is present")

            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="No such book found."
            )
        
        input_book = book.model_dump(exclude_unset=True)

        input_book.pop("id" , None)

        for  key,val in input_book.items():

            setattr(fetch_book,key,val)
        
        session.add(fetch_book)
        session.commit()
        session.refresh(fetch_book)
        
        logger.info(f"Book updated successfully, Named: {book.name}")

        background_task.add_task(write_log, f"Book is updated successfully! Named: {fetch_book.name} \n")

        return fetch_book
    
    except Exception as e:

        logger.error(f"There is some internal in updaing book : {e}")

        raise HTTPException(
            status_code = status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="There is some internal error in fetching book"
        )
import os
import shutil
from fastapi import UploadFile, File, BackgroundTasks, HTTPException, status

os.makedirs("uploaded_files", exist_ok=True)


@router.post("/upload-file", status_code=status.HTTP_201_CREATED)
def upload_files(
    background_task: BackgroundTasks,
    file: UploadFile = File(...)
):

    try:
        file_path = f"uploaded_files/{file.filename}"

        with open(file_path, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)

        logger.info(f"New file uploaded successfully: {file.filename}")

        background_task.add_task(
            write_log,
            f"File uploaded successfully: {file.filename}\n"
        )

        return {
            "message": "File uploaded successfully",
            "file_name": file.filename,
            "file_path": file_path
        }

    except Exception as e:

        logger.error(f"Upload error: {e}")

        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="There is some internal server error in uploading file"
        )