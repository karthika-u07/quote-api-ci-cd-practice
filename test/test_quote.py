from rest_framework.test import APIClient

def test_quote():
    client = APIClient()

    response = client.get("/quote/")

    assert response.status_code == 200

    assert response.json()["message"] == "Hello World!"