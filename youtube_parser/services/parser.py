from yt_dlp import YoutubeDL

from youtube_parser.models import Video


def parse_video(url):

    with YoutubeDL() as ydl:
        info = ydl.extract_info(
            url,
            download=False
        )

    Video.objects.create(
        title=info["title"],
        channel=info["channel"],
        views=info.get("view_count", 0)
    )

    return info