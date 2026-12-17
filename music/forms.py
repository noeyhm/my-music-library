from django import forms

from .models import Music


class MusicForm(forms.ModelForm):
    class Meta:
        model = Music
        fields = [
            "title",
            "artist",
            "album",
            "genre",
            "release_year",
            "rating",
            "memo",
        ]
        labels = {
            "title": "곡 제목",
            "artist": "아티스트",
            "album": "앨범",
            "genre": "장르",
            "release_year": "발매년도",
            "rating": "평점",
            "memo": "메모",
        }
        widgets = {
            "title": forms.TextInput(attrs={"placeholder": "예: 나침반"}),
            "artist": forms.TextInput(attrs={"placeholder": "예: 한로로"}),
            "album": forms.TextInput(attrs={"placeholder": "예: 싱글"}),
            "genre": forms.TextInput(attrs={"placeholder": "예: 인디음악"}),
            "release_year": forms.NumberInput(attrs={"min": 1000, "max": 9999}),
            "rating": forms.NumberInput(attrs={"min": 0, "max": 5}),
            "memo": forms.Textarea(
                attrs={"rows": 3, "placeholder": "음악에 대한 메모를 남겨주세요."}
            ),
        }
