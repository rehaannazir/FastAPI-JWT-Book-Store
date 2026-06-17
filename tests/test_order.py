from fastapi.testclient import TestClient
from project.main import app

client = TestClient(app)


def test_post_order ():

    order = {
        "user_name" : "Rehan Nazir",
        "book_name" : "Atomic Habits",
    }

    response = client.post("/orders/", json=order)

    assert response.status_code in [201,401]
    # assert response.json()["user_name"] == "Rehan Nazir"

def test_get_order ():

    order = {
        "user_name" : "Atomic Habits",
        "book_name" : "Neon Sigh",
    }

    response = client.post("/orders/", json=order)
    get_response = client.get("/orders/") 

    assert get_response.status_code in [200,401]


def test_get_one_order ():

    book = {
        "user_name" : "Atomic Habits",
        "book_name" : "James Clear",
    }

    response = client.post("/orders/", json=book)
    get_response = client.get("/orders/1")

    assert get_response.status_code in [200,401]

def test_put_order ():

    order = {
        "user_name" : "Lamarak",
        "book_name" : "Jeo Jeo"
    }

    order_2 = {
        "user_name" : "Robert Kiyosaki",
        "book_name" : "Malhotra"
    }


    response = client.post("/orders/", json=order)
    put_response = client.put("/orders/1", json=order_2)

    assert put_response.status_code in [200,401]
    # assert put_response.json()["user_name"] == "Robert Kiyosaki"


def test_patch_order ():

    order = {
        "user_name" : "NOMAAN",
        "book_name" : "Chagliaat"
    }

    order_2 = {
        "user_name" : "Jiaaan",
    }


    response = client.post("/orders/", json=order)
    patch_response = client.patch("/orders/1", json=order_2)

    assert patch_response.status_code in[200, 201,401]
    # assert patch_response.json()["user_name"] == "Jiaaan"
