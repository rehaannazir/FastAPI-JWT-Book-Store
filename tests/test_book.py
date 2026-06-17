from fastapi.testclient import TestClient
from project.main import app
import io

client = TestClient(app)


def test_get_main():

    response = client.get("/")

    assert response.status_code == 200

def test_post_book ():

    book = {
        "name" : "Atomic Habits",
        "author" : "James Clear",
        "price" : 850
    }

    response = client.post("/books/", json=book)

    assert response.status_code == 201
    assert response.json()["name"] == "Atomic Habits"

def test_get_book ():

    book = {
        "name" : "Atomic Habits",
        "author" : "James Clear",
        "price" : 850
    }

    response = client.post("/books/", json=book)
    get_response = client.get("/books/")

    assert get_response.status_code == 200


def test_get_one_book ():

    book = {
        "name" : "Atomic Habits",
        "author" : "James Clear",
        "price" : 850
    }

    response = client.post("/books/", json=book)
    get_response = client.get("/books/1")

    assert get_response.status_code == 200

def test_put_book ():

    book = {
        "name" : "Atomic Habits",
        "author" : "James Clear",
        "price" : 850
    }

    book_2 = {
        "name" : "Rich Dad Poor Dad",
        "author" : "Robert Kiyosaki",
        "price" : 1050
    }


    response = client.post("/books/", json=book)
    put_response = client.put("/books/1", json=book_2)

    assert put_response.status_code in [200,201]
    assert put_response.json()["name"] == "Rich Dad Poor Dad"


def test_patch_book ():

    book = {
        "name" : "Atomic Habits",
        "author" : "James Clear",
        "price" : 850
    }

    book_2 = {
        "author" : "Robert Kiyosaki",
    }


    response = client.post("/books/", json=book)
    patch_response = client.patch("/books/1", json=book_2)

    assert patch_response.status_code in [200,201]
    assert patch_response.json()["author"] == "Robert Kiyosaki"

def test_upload_file():

    file_content = b"Hello this is a test file"

    file = {
        "file": ("test.txt", io.BytesIO(file_content), "text/plain")
    }

    response = client.post("/books/upload-file", files=file)

    assert response.status_code == 201
    assert response.json()["file_name"] == "test.txt"