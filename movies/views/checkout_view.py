from django.db import transaction
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from rest_framework import status

from drf_spectacular.utils import extend_schema, OpenApiParameter, OpenApiExample, OpenApiResponse

from ..models.seat_model import Seat
from ..models.ticket_model import Ticket
from services.seat_lock_service import SeatLockService

@extend_schema(
    summary="Finalizar compra (checkout)",
    description=(
        "Finaliza a compra de um assento previamente bloqueado pelo usuário.\n\n"
        "Regras:\n"
        "- O usuário deve possuir o lock do assento\n"
        "- O assento não pode já estar comprado\n"
        "- A operação é transacional (atomic)\n"
        "- Utiliza `select_for_update` para evitar concorrência\n\n"
        "Fluxo:\n"
        "1. Valida existência do assento\n"
        "2. Verifica se já foi comprado\n"
        "3. Valida ownership do lock\n"
        "4. Marca como PURCHASED\n"
        "5. Cria o ticket\n"
        "6. Libera o lock"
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
        200: OpenApiResponse(description="Compra realizada com sucesso"),
        400: OpenApiResponse(description="Assento já comprado"),
        403: OpenApiResponse(description="Usuário não possui o lock"),
        404: OpenApiResponse(description="Assento não encontrado"),
    },
    examples=[
        OpenApiExample(
            "Sucesso",
            summary="Compra concluída",
            value={
                "ticket_id": "uuid",
                "seat": "A10",
                "status": "PURCHASED"
            },
        ),
        OpenApiExample(
            "Sem lock",
            summary="Usuário não possui o lock",
            value={
                "error": "You do not hold the lock for this seat"
            },
        ),
        OpenApiExample(
            "Já comprado",
            summary="Assento já vendido",
            value={
                "error": "Seat already purchased"
            },
        ),
    ],
)
class CheckoutView(APIView):
    permission_classes = [IsAuthenticated]

    @transaction.atomic
    def post(self, request, session_id, seat_id):
        user = request.user

        try:
            seat = Seat.objects.select_for_update().get(
                id=seat_id,
                session_id=session_id
            )
        except Seat.DoesNotExist:
            return Response({"error": "Seat not found"}, status=404)

        if seat.status == "PURCHASED":
            return Response(
                {"error": "Seat already purchased"},
                status=status.HTTP_400_BAD_REQUEST
            )

        lock_owner = SeatLockService.get_lock_owner(session_id, seat_id)

        if not lock_owner or str(lock_owner) != str(user.id):
            return Response(
                {"error": "You do not hold the lock for this seat"},
                status=status.HTTP_403_FORBIDDEN
            )

        seat.status = "PURCHASED"
        seat.save()

        ticket = Ticket.objects.create(
            user=user,
            session_id=session_id,
            seat=seat
        )

        SeatLockService.unlock_seat(session_id, seat_id)

        return Response({
            "ticket_id": str(ticket.id),
            "seat": f"{seat.row}{seat.number}",
            "status": "PURCHASED"
        })