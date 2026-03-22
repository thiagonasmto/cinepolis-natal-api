from rest_framework import generics
from drf_spectacular.utils import extend_schema

from ..serializers.auth_serializers import RegisterSerializer

from django.contrib.auth.models import User

@extend_schema(
    summary="Registrar user",
    description="Create a new user account"
)
class RegisterView(generics.CreateAPIView):
    queryset = User.objects.all()
    serializer_class = RegisterSerializer