from django.db import models
from .movie_model import Movie

class Session(models.Model):
    movie = models.ForeignKey(Movie, on_delete=models.CASCADE, related_name="sessions")
    show_time = models.DateTimeField()
    room = models.CharField(max_length=50)
    available_seats = models.IntegerField()

    def __str__(self):
        return f"{self.movie.title} - {self.show_time}"