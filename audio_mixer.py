from moviepy import AudioFileClip, CompositeAudioClip

def mix_audio():
    voice = AudioFileClip("voiceover.mp3")
    music = AudioFileClip("background.mp3")

    music = music.with_volume_scaled(0.15)

    music = music.with_duration(voice.duration)

    final_audio = CompositeAudioClip([
        voice,
        music
    ])

    final_audio.write_audiofile("final_audio.mp3")

    voice.close()
    music.close()
    final_audio.close()

    print("Audio Mixing Complete!")

if __name__ == "__main__":
    mix_audio()
