from django.urls import path
from .views.checkout_view import CheckoutView
from .views.movies_view import MovieListCreateView
from .views.sessions_view import MovieSessionsListCreateView
from .views.seats_view import SessionSeatMapView, ReserveSeatView
from .views.ticket_view import TicketListView

urlpatterns = [
    path(
        "", 
        MovieListCreateView.as_view(), 
        name="movie-list-create"    
    ),
    path(
        "<int:movie_id>/sessions/", 
        MovieSessionsListCreateView.as_view(), 
        name="movie-sessions"
    ),
    path(
        "sessions/<int:session_id>/seats/",
        SessionSeatMapView.as_view(),
        name="session-seat-map"
    ),
    path(
        "sessions/<int:session_id>/seats/<int:seat_id>/reserve/",
        ReserveSeatView.as_view(),
        name="seats-reserve"
    ),
    path(
        "sessions/<int:session_id>/seats/<int:seat_id>/checkout/",
        CheckoutView.as_view(),
        name="movie-checkout"
    ),
    path(
        "me/tickets/", 
        TicketListView.as_view(), 
        name="ticket-list")
]