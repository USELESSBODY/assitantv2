# services/music_service.py
import os
import yt_dlp
import pygame
from services.tts_service import TTSService


class MusicService:
    """Downloads and plays audio from YouTube via yt-dlp + pygame."""

    def __init__(self, tts: TTSService, download_dir: str = "downloads"):
        self._tts = tts
        self._download_dir = download_dir
        os.makedirs(download_dir, exist_ok=True)

    def play(self, query: str) -> None:
        ydl_opts = {
            "format": "bestaudio/best",
            "postprocessors": [{
                "key": "FFmpegAudioPostProcessor",
                "preferredcodec": "mp3",
                "preferredquality": "192",
            }],
            "outtmpl": f"{self._download_dir}/%(id)s.%(ext)s",
            "quiet": True,
        }
        try:
            with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                info = ydl.extract_info(f"ytsearch:{query}", download=True)
                audio_file = f"{self._download_dir}/{info['entries'][0]['id']}.mp3"
            pygame.mixer.init()
            pygame.mixer.music.load(audio_file)
            pygame.mixer.music.play()
            while pygame.mixer.music.get_busy():
                pygame.time.Clock().tick(10)
        except Exception as e:
            self._tts.speak("Sorry, I couldn't find or play the music.")
            print(f"[MusicService ERROR] {e}")
