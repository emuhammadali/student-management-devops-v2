import pytest

from app.main import create_app


@pytest.fixture()
def client(tmp_path):
    app = create_app({"TESTING": True, "SECRET_KEY": "test", "DATABASE": str(tmp_path / "students.db")})
    return app.test_client()


def add_student(client, name="Ali Khan", email="ali@example.com", course="DevOps", semester="7"):
    return client.post("/students", data={"name": name, "email": email, "course": course, "semester": semester}, follow_redirects=True)


def test_add_and_view_student(client):
    response = add_student(client)
    assert response.status_code == 200
    assert b"Ali Khan" in response.data and b"ali@example.com" in response.data


def test_update_student(client):
    add_student(client)
    response = client.post("/students/1/update", data={"name": "Ali Updated", "email": "ali@example.com", "course": "Cloud", "semester": "8"}, follow_redirects=True)
    assert response.status_code == 200
    assert b"Ali Updated" in response.data and b"Cloud" in response.data


def test_delete_student(client):
    add_student(client)
    response = client.post("/students/1/delete", follow_redirects=True)
    assert response.status_code == 200
    assert b"No students added yet" in response.data


def test_duplicate_email_is_rejected(client):
    add_student(client)
    response = add_student(client, name="Sara", email="ali@example.com")
    assert b"Email already exists" in response.data
