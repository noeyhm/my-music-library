from django.test import TestCase
from django.urls import reverse

from .models import Music


class MusicCrudTests(TestCase):
    def setUp(self):
        self.music = Music.objects.create(
            title="테스트곡",
            artist="테스트아티스트",
            album="테스트앨범",
            genre="인디음악",
            release_year=2024,
            rating=4,
        )

    def test_list_and_search(self):
        response = self.client.get(reverse("music:list"), {"q": "테스트아티스트"})

        self.assertContains(response, "테스트곡")
        self.assertEqual(response.context["music_items"].count(), 1)

    def test_create_music(self):
        response = self.client.post(
            reverse("music:create"),
            {
                "title": "새 곡",
                "artist": "새 아티스트",
                "album": "새 앨범",
                "genre": "댄스",
                "release_year": "2026",
                "rating": "5",
                "memo": "좋아요",
            },
        )

        created = Music.objects.get(title="새 곡")
        self.assertRedirects(response, reverse("music:detail", args=[created.pk]))

    def test_update_music(self):
        response = self.client.post(
            reverse("music:update", args=[self.music.pk]),
            {
                "title": "수정된 곡",
                "artist": "테스트아티스트",
                "album": "테스트앨범",
                "genre": "댄스",
                "release_year": "2025",
                "rating": "5",
                "memo": "수정",
            },
        )

        self.music.refresh_from_db()
        self.assertRedirects(response, reverse("music:detail", args=[self.music.pk]))
        self.assertEqual(self.music.title, "수정된 곡")
        self.assertEqual(self.music.rating, 5)

    def test_delete_requires_post(self):
        get_response = self.client.get(reverse("music:delete", args=[self.music.pk]))
        self.assertEqual(get_response.status_code, 405)

        post_response = self.client.post(reverse("music:delete", args=[self.music.pk]))
        self.assertRedirects(post_response, reverse("music:list"))
        self.assertFalse(Music.objects.filter(pk=self.music.pk).exists())

    def test_rating_must_be_between_zero_and_five(self):
        response = self.client.post(
            reverse("music:create"),
            {
                "title": "잘못된 평점",
                "artist": "아티스트",
                "album": "앨범",
                "genre": "장르",
                "release_year": "2024",
                "rating": "6",
                "memo": "",
            },
        )

        self.assertEqual(response.status_code, 200)
        self.assertFormError(
            response.context["form"],
            "rating",
            "5 이하의 값을 입력해 주세요.",
        )
        self.assertFalse(Music.objects.filter(title="잘못된 평점").exists())
