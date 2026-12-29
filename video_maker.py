from moviepy.editor import ImageClip, AudioFileClip

def create_video(image_path, audio_path):
    image = ImageClip(image_path).set_duration(30)
    audio = AudioFileClip(audio_path)

    video = image.set_audio(audio)

    video.write_videofile(
        "final_video.mp4",
        fps=24
    )

    print("Video Created Successfully!")

if __name__ == "__main__":
    print("YouTube Video Maker Ready!")
