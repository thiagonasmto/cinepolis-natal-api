import pytest
from django.urls import reverse

@pytest.mark.django_db
def test_checkout_success(auth_client, seat, session, user):
    from services.seat_lock_service import SeatLockService

    # lock antes
    SeatLockService.lock_seat(session.id, seat.id, user.id)

    url = reverse("movie-checkout", kwargs={
        "session_id": session.id,
        "seat_id": seat.id
    })

    response = auth_client.post(url)

    assert response.status_code == 200
    assert response.data["status"] == "PURCHASED"


@pytest.mark.django_db
def test_checkout_without_lock(auth_client, seat, session):
    url = reverse("movie-checkout", kwargs={
        "session_id": session.id,
        "seat_id": seat.id
    })

    response = auth_client.post(url)

    assert response.status_code == 403


@pytest.mark.django_db
def test_checkout_already_purchased(auth_client, seat, session, user):
    from services.seat_lock_service import SeatLockService

    seat.status = "PURCHASED"
    seat.save()

    SeatLockService.lock_seat(session.id, seat.id, user.id)

    url = reverse("movie-checkout", kwargs={
        "session_id": session.id,
        "seat_id": seat.id
    })

    response = auth_client.post(url)

    assert response.status_code == 400