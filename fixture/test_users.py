import pytest

@pytest.fixture
def users():
    return {
        "name": "vikram",
        "email" : "vikram@example.com",

    }

def test_user(users):
    assert users["name"] == "vikram"

def test_email(users):
    assert users["email"] == "vikram@example.com"

def test_is_user_exist(users):
    assert users is not None 