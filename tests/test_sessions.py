import pytest
from django.urls import reverse

@pytest.mark.django_db
def test_list_sessions(auth_client, session, movie):
    url = reverse("movie-sessions", kwargs={"movie_id": movie.id})

    response = auth_client.get(url)

    assert response.status_code == 200

    sessions = response.data["results"]
    assert any(s["available_seats"] == session.available_seats for s in sessions)