from rest_framework import generics
from rest_framework.permissions import IsAuthenticated

from django.utils import timezone
from drf_spectacular.utils import extend_schema, OpenApiParameter, OpenApiExample

from ..models.ticket_model import Ticket
from ..serializers.ticket_serializer import TicketSerializer

@extend_schema(
    summary="Listar ingressos do usuário autenticado",
    description=(
        "Retorna os ingressos do usuário autenticado.\n\n"
        "- `active`: ingressos para sessões futuras\n"
        "- `history`: ingressos para sessões passadas\n"
        "- sem parâmetro: retorna todos"
    ),
    parameters=[
        OpenApiParameter(
            name="type",
            description="Filtra os ingressos por tipo",
            required=False,
            type=str,
            enum=["active", "history"],
        )
    ],
    examples=[
        OpenApiExample(
            "Ingressos ativos",
            summary="Buscar ingressos futuros",
            value={"type": "active"},
        ),
        OpenApiExample(
            "Histórico",
            summary="Buscar ingressos passados",
            value={"type": "history"},
        ),
    ],
    responses={200: TicketSerializer(many=True)},
)
class TicketListView(generics.ListAPIView):
    serializer_class = TicketSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        user = self.request.user
        now = timezone.now()
        ticket_type = self.request.query_params.get("type")

        queryset = Ticket.objects.filter(user=user).select_related(
            "session", "session__movie", "seat"
        )

        if ticket_type == "active":
            return queryset.filter(session__show_time__gte=now)

        if ticket_type == "history":
            return queryset.filter(session__show_time__lt=now)

        return queryset