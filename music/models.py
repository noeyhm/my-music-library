from django.core.validators import MaxValueValidator, MinValueValidator
from django.db import models


class Music(models.Model):
    music_id = models.AutoField(primary_key=True)
    title = models.CharField(max_length=50)
    artist = models.CharField(max_length=50)
    album = models.CharField(max_length=50)
    genre = models.CharField(max_length=20)
    release_year = models.SmallIntegerField(
        blank=True,
        null=True,
        validators=[MinValueValidator(1000), MaxValueValidator(9999)],
    )
    rating = models.PositiveSmallIntegerField(
        default=0,
        validators=[MaxValueValidator(5)],
    )
    memo = models.CharField(max_length=100, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = "music"
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.title} - {self.artist}"
