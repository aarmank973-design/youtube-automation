import os

def check_music():
    music_folder = "music"

    if not os.path.exists(music_folder):
        os.makedirs(music_folder)

    print("Background Music Folder Ready!")
    print("Add your licensed music files here.")

if __name__ == "__main__":
    check_music()
