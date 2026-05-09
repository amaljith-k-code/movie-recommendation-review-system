import csv
import json
import requests
from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from critic.models import Cinema


TMDB_TOKEN = "eyJhbGciOiJIUzI1NiJ9.eyJhdWQiOiJmNWJiM2Q4YWJkMjI4OTBhZjE2Njg2MzVhYjgzZWYyOCIsIm5iZiI6MTc3ODA1NDgyMi41MzUsInN1YiI6IjY5ZmFmNmE2MzE2ZTA0ZWE1MmI5YTlhNSIsInNjb3BlcyI6WyJhcGlfcmVhZCJdLCJ2ZXJzaW9uIjoxfQ.Y-5lYkHfaGflONFHPRQSE2hqnYuU2pOf2uZ1i8TyhZw"


class Command(BaseCommand):
    help = "Import TMDB movies from CSV with posters"

    def get_poster_url(self, movie_id):
        url = f"https://api.themoviedb.org/3/movie/{movie_id}"

        headers = {
            "Authorization": f"Bearer {TMDB_TOKEN}",
            "accept": "application/json"
        }

        try:
            response = requests.get(url, headers=headers, timeout=10)

            if response.status_code != 200:
                return ""

            data = response.json()
            poster_path = data.get("poster_path")

            if poster_path:
                return f"https://image.tmdb.org/t/p/w500{poster_path}"

            return ""

        except Exception:
            return ""

    def handle(self, *args, **kwargs):
        file_path = "tmdb_5000_movies.csv"

        user = User.objects.first()

        if not user:
            self.stdout.write(self.style.ERROR("Please create one user first"))
            return

        with open(file_path, newline="", encoding="utf-8") as file:
            reader = csv.DictReader(file)

            count = 0

            for row in reader:
                movie_id = row.get("id")
                title = row.get("title", "Unknown Movie")
                overview = row.get("overview", "No description")
                release_date = row.get("release_date", "")

                year = 2024
                if release_date:
                    try:
                        year = int(release_date.split("-")[0])
                    except:
                        year = 2024

                genre = "Drama"

                try:
                    genres_data = json.loads(row.get("genres", "[]"))
                    if genres_data:
                        genre = genres_data[0].get("name", "Drama")
                except:
                    genre = "Drama"

                allowed_genres = [
                    "Action",
                    "Adventure",
                    "Comedy",
                    "Drama",
                    "Fantasy",
                    "Historical",
                    "Horror",
                    "Mystery",
                ]

                if genre not in allowed_genres:
                    genre = "Drama"

                poster_url = ""

                if movie_id:
                    poster_url = self.get_poster_url(movie_id)

                Cinema.objects.create(
                    tmdb_id=movie_id,
                    user=user,
                    name=title,
                    description=overview,
                    year=year,
                    review="No review yet",
                    genre=genre,
                    img="web/default.jpg",
                    poster_url=poster_url,
                )

                count += 1
                self.stdout.write(f"Imported {count}: {title}")

        self.stdout.write(
            self.style.SUCCESS(f"{count} movies imported successfully with posters")
        )