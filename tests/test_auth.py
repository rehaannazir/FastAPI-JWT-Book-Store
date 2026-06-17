from project.main import app
from fastapi.testclient import TestClient

client = TestClient(app)

def test_user_register():

    user = {
        "username" : "Rimasda Nazir",
        "passward" : "siasdsayer"
    }

    response = client.post("/auth/register/", json=user)

    assert response.status_code == 201


def test_user_login():

    user = {
        "username" : "Rimasda Nazir",
        "passward" : "siasdsayer"
    }


    response_2 = client.post("/auth/login/", json=user)
    
    assert response_2.status_code == 200