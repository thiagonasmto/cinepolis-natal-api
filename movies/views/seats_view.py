from rest_framework import generics, status
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated

from drf_spectacular.utils import extend_schema, OpenApiParameter, OpenApiExample, OpenApiResponse

from ..models.seat_model import Seat
from services.seat_lock_service import SeatLockService
from ..serializers.seats_serializers import SeatSerializer

@extend_schema(
    summary="Mapa de assentos da sessão",
    description="Retorna todos os assentos de uma sessão específica, incluindo status (livre, ocupado, bloqueado).",
    parameters=[
        OpenApiParameter(
            name="session_id",
            description="ID da sessão",
            required=True,
            type=int,
            location=OpenApiParameter.PATH,
        )
    ],
    responses={200: SeatSerializer(many=True)},
)
class SessionSeatMapView(generics.ListAPIView):
    serializer_class = SeatSerializer

    def get_queryset(self):
        session_id = self.kwargs["session_id"]
        return Seat.objects.filter(session_id=session_id)

@extend_schema(
    summary="Reservar (lock) um assento",
    description=(
        "Realiza o lock de um assento para o usuário autenticado.\n\n"
        "Regras:\n"
        "- Um assento só pode ser bloqueado por um usuário por vez\n"
        "- Se já estiver bloqueado, retorna erro 409\n"
        "- O lock é temporário (controlado pelo serviço)"
    ),
    parameters=[
        OpenApiParameter(
            name="session_id",
            description="ID da sessão",
            required=True,
            type=int,
            location=OpenApiParameter.PATH,
        ),
        OpenApiParameter(
            name="seat_id",
            description="ID do assento",
            required=True,
            type=int,
            location=OpenApiParameter.PATH,
        ),
    ],
    responses={
        200: OpenApiResponse(
            description="Assento bloqueado com sucesso",
            response=None,
        ),
        409: OpenApiResponse(
            description="Assento já está bloqueado",
        ),
        404: OpenApiResponse(
            description="Assento não encontrado na sessão",
        ),
    },
    examples=[
        OpenApiExample(
            "Sucesso",
            summary="Lock realizado",
            value={
                "message": "Seat locked successfully",
                "seat_id": 10
            },
        ),
        OpenApiExample(
            "Conflito",
            summary="Assento já bloqueado",
            value={
                "error": "Seat already locked"
            },
        ),
    ],
)    
class ReserveSeatView(generics.GenericAPIView):
    permission_classes = [IsAuthenticated]
    serializer_class = SeatSerializer

    def post(self, request, *args, **kwargs):
        session_id = self.kwargs["session_id"]
        seat_id = self.kwargs["seat_id"]
        user_id = request.user.id

        seat = generics.get_object_or_404(
            Seat,
            id=seat_id,
            session_id=session_id
        )

        success = SeatLockService.lock_seat(
            session_id=session_id,
            seat_id=seat_id,
            user_id=user_id
        )

        if not success:
            return Response(
                {"error": "Seat already locked"},
                status=status.HTTP_409_CONFLICT
            )

        return Response(
            {
                "message": "Seat locked successfully",
                "seat_id": seat.id
            },
            status=status.HTTP_200_OK
        )