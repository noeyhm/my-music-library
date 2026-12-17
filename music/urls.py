from django.urls import path

from . import views


app_name = "music"

urlpatterns = [
    path("", views.music_list, name="list"),
    path("create/", views.music_create, name="create"),
    path("<int:music_id>/", views.music_detail, name="detail"),
    path("<int:music_id>/edit/", views.music_update, name="update"),
    path("<int:music_id>/delete/", views.music_delete, name="delete"),
]
