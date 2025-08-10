import os
from moviepy.editor import VideoFileClip, TextClip, CompositeVideoClip
import speech_recognition as sr
import whisper

def extract_audio_from_video(video_path, audio_output_path):
    clip = VideoFileClip(video_path)
    clip.audio.write_audiofile(audio_output_path)
    print("✅ Audio extracted from video.")

def transcribe_audio(audio_path):
    print("🔍 Transcribing audio...")
    model = whisper.load_model("base")
    result = model.transcribe(audio_path)
    print("✅ Transcription complete.")
    return result['text']

def create_captioned_reel(video_path, caption_text, output_path):
    print("🎬 Creating captioned reel...")
    clip = VideoFileClip(video_path).subclip(0, 30)  # 30-second reel

    caption = TextClip(caption_text,
                       fontsize=50,
                       color='white',
                       bg_color='black',
                       size=clip.size,
                       method='caption').set_duration(clip.duration)

    caption = caption.set_position(("center", "bottom"))

    final_clip = CompositeVideoClip([clip, caption])
    final_clip.write_videofile(output_path, codec="libx264")
    print("✅ Reel created successfully.")

def main():
    video_path = "input_video.mp4"       # Place your video in this folder
    audio_path = "temp_audio.wav"
    output_path = "output_reel.mp4"

    extract_audio_from_video(video_path, audio_path)
    caption_text = transcribe_audio(audio_path)
    create_captioned_reel(video_path, caption_text, output_path)

    # Clean up
    if os.path.exists(audio_path):
        os.remove(audio_path)

if __name__ == "__main__":
    main()
