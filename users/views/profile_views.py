from rest_framework.permissions import IsAuthenticated
from rest_framework.generics import GenericAPIView
from rest_framework.response import Response

from drf_spectacular.utils import extend_schema, OpenApiResponse

from ..serializers.profile_serializers import ProfileSerializer

@extend_schema(
    summary="Perfil do usuário autenticado",
    description=(
        "Retorna informações básicas do usuário autenticado.\n\n"
        "Este endpoint não recebe parâmetros e utiliza o token de autenticação "
        "para identificar o usuário."
    ),
    responses={
        200: ProfileSerializer,
        401: OpenApiResponse(description="Não autenticado"),
    },
)
class ProfileView(GenericAPIView):

    permission_classes = [IsAuthenticated]
    serializer_class = ProfileSerializer

    def get(self, request):
        return Response({
            "user": request.user.username
        })