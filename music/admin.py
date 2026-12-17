from django.contrib import admin

from .models import Music


@admin.register(Music)
class MusicAdmin(admin.ModelAdmin):
    list_display = ("music_id", "title", "artist", "album", "genre", "rating")
    list_filter = ("genre", "rating")
    search_fields = ("title", "artist", "album", "memo")
