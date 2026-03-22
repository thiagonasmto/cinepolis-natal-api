import pytest
from django.urls import reverse

@pytest.mark.django_db
def test_login_success(api_client, user):
    url = reverse("token_obtain_pair")

    response = api_client.post(url, {
        "username": "test",
        "password": "123456"
    })

    assert response.status_code == 200
    assert "access" in response.data
    assert "refresh" in response.data


@pytest.mark.django_db
def test_login_invalid(api_client):
    url = reverse("token_obtain_pair")

    response = api_client.post(url, {
        "username": "wrong",
        "password": "wrong"
    })

    assert response.status_code == 401