
import pytest
from app import app, init_db


@pytest.fixture
def client(tmp_path):
    app.config["TESTING"] = True
    app.config["DATABASE"] = str(tmp_path / "test.db")
    init_db()

    with app.test_client() as client:
        yield client


def add_student(client):
    return client.post("/add", data={
        "name": "Ali Ahmed",
        "email": "ali@example.com",
        "department": "Software Engineering"
    }, follow_redirects=True)


def test_homepage(client):
    response = client.get("/")
    assert response.status_code == 200


def test_add_student(client):
    response = add_student(client)
    assert response.status_code == 200
    assert b"Ali Ahmed" in response.data


def test_read_student(client):
    add_student(client)
    response = client.get("/")
    assert b"Ali Ahmed" in response.data


def test_update_student(client):
    add_student(client)

    response = client.post("/update/1", data={
        "name": "Ali Khan",
        "email": "ali@example.com",
        "department": "Computer Science"
    }, follow_redirects=True)

    assert b"Ali Khan" in response.data
    assert b"Computer Science" in response.data


def test_delete_student(client):
    add_student(client)

    response = client.post(
        "/delete/1",
        follow_redirects=True
    )

    assert b"Ali Ahmed" not in response.data

