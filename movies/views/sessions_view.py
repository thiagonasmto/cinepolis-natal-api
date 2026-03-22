from rest_framework import generics
from rest_framework.permissions import IsAuthenticated

from drf_spectacular.utils import extend_schema, extend_schema_view, OpenApiParameter, OpenApiExample

from ..models.seat_model import Seat
from ..models.session_model import Session

from ..serializers.sessions_serializer import SessionSerializer

@extend_schema_view(
    get=extend_schema(
        summary="Listar sessões de um filme",
        description="Retorna todas as sessões associadas a um filme específico.",
        parameters=[
            OpenApiParameter(
                name="movie_id",
                description="ID do filme",
                required=True,
                type=int,
                location=OpenApiParameter.PATH,
            )
        ],
        responses={200: SessionSerializer(many=True)},
    ),
    post=extend_schema(
        summary="Criar sessão para um filme",
        description=(
            "Cria uma nova sessão para o filme informado.\n\n"
            "Após a criação, os assentos são gerados automaticamente com base em:\n"
            "- `available_seats`\n"
            "- distribuição em fileiras (A–E)"
        ),
        parameters=[
            OpenApiParameter(
                name="movie_id",
                description="ID do filme",
                required=True,
                type=int,
                location=OpenApiParameter.PATH,
            )
        ],
        request=SessionSerializer,
        responses={201: SessionSerializer},
        examples=[
            OpenApiExample(
                "Criar sessão",
                summary="Exemplo de payload",
                value={
                    "show_time": "2026-03-20T20:00:00Z",
                    "available_seats": 50
                },
            )
        ],
    ),
)
class MovieSessionsListCreateView(generics.ListCreateAPIView):
    serializer_class = SessionSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        movie_id = self.kwargs["movie_id"]
        return Session.objects.filter(movie_id=movie_id).order_by("show_time")

    def perform_create(self, serializer):
        movie_id = self.kwargs["movie_id"]
        session = serializer.save(movie_id=movie_id)

        self._create_seats(session)

    def _create_seats(self, session):
        rows = ["A", "B", "C", "D", "E"]
        seats_per_row = session.available_seats // len(rows)

        seats = []

        for row in rows:
            for number in range(1, seats_per_row + 1):
                seats.append(
                    Seat(
                        session=session,
                        row=row,
                        number=number
                    )
                )

        Seat.objects.bulk_create(seats)