from ..models.movie_model import Movie
from rest_framework import generics

from drf_spectacular.utils import extend_schema, extend_schema_view, OpenApiExample

from ..serializers.movies_serializers import MovieSerializer
from rest_framework.permissions import IsAuthenticated

@extend_schema_view(
    get=extend_schema(
        summary="Listar filmes",
        description="Retorna a lista de todos os filmes cadastrados no sistema.",
        responses={200: MovieSerializer(many=True)},
    ),
    post=extend_schema(
        summary="Criar filme",
        description="Cria um novo filme no sistema.",
        request=MovieSerializer,
        responses={201: MovieSerializer},
        examples=[
            OpenApiExample(
                "Criar filme",
                summary="Exemplo de payload",
                value={
                    "title": "Inception",
                    "description": "A mind-bending thriller",
                    "duration": 148
                },
            )
        ],
    ),
)
class MovieListCreateView(generics.ListCreateAPIView):
    queryset = Movie.objects.all().order_by("-id")
    serializer_class = MovieSerializer
    permission_classes = [IsAuthenticated]