import subprocess
import os

def extract_audio_from_video(video_path, audio_output_path):
    # Full path to ffmpeg
    ffmpeg_path = r"C:\Users\pande\OneDrive\Desktop\ffmpeg-8.0-full_build\bin\ffmpeg.exe"  # <- update this to your actual path

    # Check if ffmpeg exists
    if not os.path.exists(ffmpeg_path):
        raise FileNotFoundError(f"ffmpeg not found at {ffmpeg_path}")

    command = [ffmpeg_path, "-i", video_path, "-y", audio_output_path]

    try:
        subprocess.run(command, check=True)
        print(f"Audio extracted successfully: {audio_output_path}")
        return audio_output_path
    except subprocess.CalledProcessError as e:
        print("Error during audio extraction:", e)
        raise
