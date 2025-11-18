from pydantic import ValidationError
from app.schemas import UserCreate, UserRead

def test_user_create_valid():
    user = UserCreate(
        username="alice",
        email="alice@example.com",
        password="strongpassword"
    )
    assert user.username == "alice"
    assert user.email == "alice@example.com"

def test_user_create_invalid_email():
    with pytest.raises(ValidationError):
        UserCreate(
            username="bob",
            email="not-an-email",
            password="strongpassword"
        )
