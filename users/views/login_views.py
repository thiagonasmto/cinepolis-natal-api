from rest_framework_simplejwt.views import TokenObtainPairView
from drf_spectacular.utils import extend_schema, OpenApiExample

@extend_schema(
    summary="Autenticação (login)",
    description="Autentica o usuário e retorna access e refresh tokens JWT.",
    request={
        "application/json": {
            "type": "object",
            "properties": {
                "username": {"type": "string"},
                "password": {"type": "string"},
            },
            "required": ["username", "password"],
        }
    },
    responses={
        200: {
            "type": "object",
            "properties": {
                "access": {"type": "string"},
                "refresh": {"type": "string"},
            },
        }
    },
    examples=[
        OpenApiExample(
            "Login",
            summary="Exemplo de login",
            value={
                "username": "user",
                "password": "123456"
            },
        ),
        OpenApiExample(
            "Resposta",
            summary="Tokens retornados",
            value={
                "access": "jwt-access-token",
                "refresh": "jwt-refresh-token"
            },
        ),
    ],
)
class CustomTokenObtainPairView(TokenObtainPairView):
    pass