from urllib.parse import urlparse, parse_qs
from django.core.management.base import BaseCommand
from critic.models import Cinema


class Command(BaseCommand):
    help = "Create YouTube thumbnail URLs from existing trailer links"

    def get_youtube_key(self, url):
        try:
            parsed_url = urlparse(url)

            if "youtube.com" in parsed_url.netloc:
                query = parse_qs(parsed_url.query)
                return query.get("v", [""])[0]

            if "youtu.be" in parsed_url.netloc:
                return parsed_url.path.strip("/")

            return ""

        except Exception:
            return ""

    def handle(self, *args, **kwargs):
        movies = Cinema.objects.filter(
            trailer_link__isnull=False
        ).exclude(trailer_link="")

        updated_count = 0

        for movie in movies:
            video_key = self.get_youtube_key(movie.trailer_link)

            if video_key:
                movie.trailer_thumbnail_url = f"https://img.youtube.com/vi/{video_key}/hqdefault.jpg"
                movie.save()
                updated_count += 1
                self.stdout.write(f"Updated thumbnail: {movie.name}")

        self.stdout.write(
            self.style.SUCCESS(f"{updated_count} trailer thumbnails updated")
        )