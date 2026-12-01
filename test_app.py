from app import app, calculate_total


def test_home_page():
    client = app.test_client()
    response = client.get("/")
    assert response.status_code == 200


def test_total():
    assert calculate_total([100, 200, 50]) == 350
