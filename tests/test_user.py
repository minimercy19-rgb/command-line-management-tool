import pytest
from models.user import User


def test_user_creation():
    user = User("Mercy", "mercy@gmail.com")

    assert user.name == "Mercy"
    assert user.email == "mercy@gmail.com"
    assert user.projects == []


def test_user_has_unique_id():
    user1 = User("Mercy", "mercy@gmail.com")
    user2 = User("Alex", "alex@gmail.com")

    assert user1.id != user2.id


def test_user_rejects_empty_name():
    with pytest.raises(ValueError):
        User("", "mercy@gmail.com")


def test_user_rejects_invalid_email():
    with pytest.raises(ValueError):
        User("Mercy", "invalid-email")


def test_user_to_dict():
    user = User("Mercy", "mercy@gmail.com")

    user_data = user.to_dict()

    assert user_data["name"] == "Mercy"
    assert user_data["email"] == "mercy@gmail.com"
    assert user_data["projects"] == []