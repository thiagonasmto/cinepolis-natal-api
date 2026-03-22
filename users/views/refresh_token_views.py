from rest_framework_simplejwt.views import TokenRefreshView
from drf_spectacular.utils import extend_schema, OpenApiExample

@extend_schema(
    summary="Renovar token",
    description="Gera um novo access token a partir de um refresh token válido.",
    request={
        "application/json": {
            "type": "object",
            "properties": {
                "refresh": {"type": "string"},
            },
            "required": ["refresh"],
        }
    },
    responses={
        200: {
            "type": "object",
            "properties": {
                "access": {"type": "string"},
            },
        }
    },
    examples=[
        OpenApiExample(
            "Refresh",
            summary="Exemplo de refresh",
            value={
                "refresh": "jwt-refresh-token"
            },
        ),
        OpenApiExample(
            "Resposta",
            summary="Novo access token",
            value={
                "access": "new-jwt-access-token"
            },
        ),
    ],
)
class CustomTokenRefreshView(TokenRefreshView):
    pass