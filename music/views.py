from django.contrib import messages
from django.db.models import Q
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST

from .forms import MusicForm
from .models import Music


def music_list(request):
    query = request.GET.get("q", "").strip()
    genre = request.GET.get("genre", "").strip()

    music_items = Music.objects.all()
    if query:
        music_items = music_items.filter(
            Q(title__icontains=query)
            | Q(artist__icontains=query)
            | Q(album__icontains=query)
            | Q(memo__icontains=query)
        )
    if genre:
        music_items = music_items.filter(genre__iexact=genre)

    genres = Music.objects.values_list("genre", flat=True).distinct().order_by("genre")
    return render(
        request,
        "music/list.html",
        {
            "music_items": music_items,
            "genres": genres,
            "query": query,
            "selected_genre": genre,
        },
    )


def music_detail(request, music_id):
    music = get_object_or_404(Music, pk=music_id)
    return render(request, "music/detail.html", {"music": music})


def music_create(request):
    if request.method == "POST":
        form = MusicForm(request.POST)
        if form.is_valid():
            music = form.save()
            messages.success(request, "음악이 추가되었습니다.")
            return redirect("music:detail", music_id=music.pk)
    else:
        form = MusicForm()

    return render(request, "music/form.html", {"form": form, "is_create": True})


def music_update(request, music_id):
    music = get_object_or_404(Music, pk=music_id)
    if request.method == "POST":
        form = MusicForm(request.POST, instance=music)
        if form.is_valid():
            music = form.save()
            messages.success(request, "음악 정보가 수정되었습니다.")
            return redirect("music:detail", music_id=music.pk)
    else:
        form = MusicForm(instance=music)

    return render(
        request,
        "music/form.html",
        {"form": form, "music": music, "is_create": False},
    )


@require_POST
def music_delete(request, music_id):
    music = get_object_or_404(Music, pk=music_id)
    music.delete()
    messages.success(request, "음악이 삭제되었습니다.")
    return redirect("music:list")
