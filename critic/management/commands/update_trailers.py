import requests
from django.core.management.base import BaseCommand
from critic.models import Cinema


TMDB_TOKEN = "eyJhbGciOiJIUzI1NiJ9.eyJhdWQiOiJmNWJiM2Q4YWJkMjI4OTBhZjE2Njg2MzVhYjgzZWYyOCIsIm5iZiI6MTc3ODA1NDgyMi41MzUsInN1YiI6IjY5ZmFmNmE2MzE2ZTA0ZWE1MmI5YTlhNSIsInNjb3BlcyI6WyJhcGlfcmVhZCJdLCJ2ZXJzaW9uIjoxfQ.Y-5lYkHfaGflONFHPRQSE2hqnYuU2pOf2uZ1i8TyhZw"


class Command(BaseCommand):
    help = "Update trailer links for existing movies using TMDb API"

    def get_trailer_link(self, movie_id):
        url = f"https://api.themoviedb.org/3/movie/{movie_id}/videos"

        headers = {
            "Authorization": f"Bearer {TMDB_TOKEN}",
            "accept": "application/json"
        }

        try:
            response = requests.get(url, headers=headers, timeout=10)

            if response.status_code != 200:
                return ""

            data = response.json()
            videos = data.get("results", [])

            for video in videos:
                if video.get("site") == "YouTube" and video.get("type") == "Trailer":
                    key = video.get("key")
                    if key:
                        return f"https://www.youtube.com/watch?v={key}"

            return ""

        except Exception:
            return ""

    def handle(self, *args, **kwargs):
        movies = Cinema.objects.filter(tmdb_id__isnull=False)

        updated_count = 0
        no_trailer_count = 0
        skipped_count = 0

        for movie in movies:
            if movie.trailer_link:
                skipped_count += 1
                continue

            trailer_link = self.get_trailer_link(movie.tmdb_id)

            if trailer_link:
                movie.trailer_link = trailer_link
                movie.save()
                updated_count += 1
                self.stdout.write(f"Updated trailer: {movie.name}")
            else:
                no_trailer_count += 1
                self.stdout.write(f"No trailer found: {movie.name}")

        self.stdout.write(
            self.style.SUCCESS(
                f"Done. Updated: {updated_count}, No trailer: {no_trailer_count}, Skipped: {skipped_count}"
            )
        )