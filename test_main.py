from fastapi.testclient import TestClient
from maint import app


client = TestClient(app)


#test home API
def Test_home():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {"message": "Help Tushar"}


# Test add_numbers API
def test_add():
    response = client.get("/add?a=5&b=5")
    assert response.status_code == 200
    assert response.json() == {"result": 10}