import os
import platform
import yt_dlp

url = input("Enter YouTube URL: ")
choice = input("Download as mp3 or mp4? ").lower()

ffmpeg_location = './ffmpeg/bin' if platform.system() == 'Windows' else None

mp3_path = os.path.join(os.path.dirname(__file__), "downloads", "mp3") # Change this to your desired path for mp3 files
mp4_path = os.path.join(os.path.dirname(__file__), "downloads", "mp4") # Change this to your desired path for mp4 files

if choice == "mp3":
    ydl_opts = {
        'format': 'bestaudio/best',
        'outtmpl': os.path.join(mp3_path, '%(title)s.%(ext)s'),
        'ffmpeg_location': ffmpeg_location,
        'noplaylist': True, # Change to false if you want to download a YT playlist

        'postprocessors': [{
            'key': 'FFmpegExtractAudio',
            'preferredcodec': 'mp3',
            'preferredquality': '192'
        }]
    }

elif choice == "mp4":
    ydl_opts = {
        'format': 'bv*+ba/b',
        'outtmpl': os.path.join(mp4_path, '%(title)s.%(ext)s'),
        'merge_output_format': 'mp4',
        'ffmpeg_location': ffmpeg_location,
        'noplaylist': True # Change to false if you want to download a YT playlist
    }

else:
    print("Invalid choice")
    exit()

with yt_dlp.YoutubeDL(ydl_opts) as ydl:
    ydl.download([url])

print("Done.")