import pytest
from django.urls import reverse
from services.seat_lock_service import SeatLockService

@pytest.mark.django_db
def test_lock_seat_success(auth_client, seat, session):
    SeatLockService.unlock_seat(session.id, seat.id)

    url = reverse("seats-reserve", kwargs={
        "session_id": session.id,
        "seat_id": seat.id
    })

    response = auth_client.post(url)

    assert response.status_code == 200


@pytest.mark.django_db
def test_lock_seat_conflict(auth_client, seat, session):
    from services.seat_lock_service import SeatLockService

    SeatLockService.lock_seat(session.id, seat.id, 999)

    url = reverse("seats-reserve", kwargs={
        "session_id": session.id,
        "seat_id": seat.id
    })

    response = auth_client.post(url)

    assert response.status_code == 409