import pytest
from django.contrib.auth.models import User
from rest_framework.test import APIClient

from movies.models.movie_model import Movie
from movies.models.session_model import Session
from movies.models.seat_model import Seat

@pytest.fixture
def api_client():
    return APIClient()


@pytest.fixture
def user(db):
    return User.objects.create_user(
        username="test",
        password="123456"
    )


@pytest.fixture
def auth_client(api_client, user):
    api_client.force_authenticate(user=user)
    return api_client


@pytest.fixture
def movie(db):
    return Movie.objects.create(
        title="Test Movie",
        description="desc",
        release_year=2022
    )


@pytest.fixture
def session(db, movie):
    return Session.objects.create(
        movie=movie,
        show_time="2030-01-01T20:00:00Z",
        available_seats=50
    )


@pytest.fixture
def seat(db, session):
    return Seat.objects.create(
        session=session,
        row="A",
        number=1,
    )