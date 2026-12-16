import requests
from config import settings
from models.auth import GetTokenRequest, GetTokenResponse


def test_auth_positive():
    payload = GetTokenRequest(
        username=settings.admin_username, password=settings.admin_password
    )
    response = requests.post(
        f"{settings.base_url}/auth", json=payload.model_dump(), timeout=settings.timeout
    )
    assert response.status_code == 200
    GetTokenResponse.model_validate(response.json())


def test_auth_negative_wrong_password():
    payload = GetTokenRequest(
        username=settings.admin_username, password="wrong_password"
    )
    response = requests.post(
        f"{settings.base_url}/auth", json=payload.model_dump(), timeout=settings.timeout
    )
    assert response.status_code == 200
    assert response.json().get("reason") == "Bad credentials"
