from django.core.validators import MaxValueValidator, MinValueValidator
from django.db import migrations, models


def add_sample_music(apps, schema_editor):
    Music = apps.get_model("music", "Music")
    Music.objects.bulk_create(
        [
            Music(
                title="나침반",
                artist="한로로",
                album="싱글",
                genre="인디음악",
                release_year=2024,
                rating=5,
            ),
            Music(
                title="Guitarist",
                artist="도경수",
                album="미니",
                genre="댄스",
                release_year=2026,
                rating=5,
            ),
            Music(
                title="Day 1",
                artist="레드벨벳",
                album="정규",
                genre="댄스",
                release_year=2015,
                rating=5,
            ),
            Music(
                title="태양처럼",
                artist="DAY6",
                album="미니",
                genre="댄스",
                release_year=2015,
                rating=5,
            ),
            Music(
                title="미래에서 온 내가 내 사랑을 막으려한다",
                artist="히미츠",
                album="정규",
                genre="인디음악",
                release_year=2026,
                rating=5,
                memo="베이스 어려움",
            ),
        ]
    )


class Migration(migrations.Migration):
    initial = True

    dependencies = []

    operations = [
        migrations.CreateModel(
            name="Music",
            fields=[
                ("music_id", models.AutoField(primary_key=True, serialize=False)),
                ("title", models.CharField(max_length=50)),
                ("artist", models.CharField(max_length=50)),
                ("album", models.CharField(max_length=50)),
                ("genre", models.CharField(max_length=20)),
                (
                    "release_year",
                    models.SmallIntegerField(
                        blank=True,
                        null=True,
                        validators=[
                            MinValueValidator(1000),
                            MaxValueValidator(9999),
                        ],
                    ),
                ),
                (
                    "rating",
                    models.PositiveSmallIntegerField(
                        default=0,
                        validators=[MaxValueValidator(5)],
                    ),
                ),
                ("memo", models.CharField(blank=True, max_length=100)),
                ("created_at", models.DateTimeField(auto_now_add=True)),
                ("updated_at", models.DateTimeField(auto_now=True)),
            ],
            options={
                "db_table": "music",
                "ordering": ["-created_at"],
            },
        ),
        migrations.RunPython(add_sample_music, migrations.RunPython.noop),
    ]
