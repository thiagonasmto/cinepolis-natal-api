import pytest
from django.urls import reverse

@pytest.mark.django_db
def test_list_movies(auth_client, movie):
    url = reverse("movie-list-create")

    response = auth_client.get(url)

    assert response.status_code == 200

    movies = response.data["results"]
    assert any(m["title"] == movie.title for m in movies)


@pytest.mark.django_db
def test_create_movie(auth_client):
    url = reverse("movie-list-create")

    response = auth_client.post(url, {
        "title": "New Movie",
        "description": "desc",
        "release_year": 2022
    })

    assert response.status_code == 201
    assert response.data["title"] == "New Movie"