from django.core.management.base import BaseCommand

from youtube_parser.services.parser import parse_video


class Command(BaseCommand):

    def handle(self, *args, **kwargs):

        parse_video(
            "https://www.youtube.com/watch?v=dQw4w9WgXcQ"
        )

        self.stdout.write(
            self.style.SUCCESS(
                "Видео сохранено"
            )
        )
