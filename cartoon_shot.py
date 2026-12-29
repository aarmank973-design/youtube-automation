import math
import wave
from pathlib import Path

import imageio
import imageio_ffmpeg
import numpy as np
from PIL import Image, ImageDraw, ImageFont


WIDTH = 960
HEIGHT = 540
FPS = 24
DURATION = 15
OUTPUT = Path("cartoon_talking_cat_15s.mp4")


def font(size, bold=False):
    name = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
    return ImageFont.truetype(name, size)


def rounded_box(draw, box, radius, fill, outline=None, width=1):
    draw.rounded_rectangle(box, radius=radius, fill=fill, outline=outline, width=width)


def draw_cat(draw, cx, cy, scale, mouth_open, blink, ear_tilt=0):
    orange = "#f4a340"
    dark = "#6f4527"
    cream = "#fff2d2"

    # Tail
    draw.arc((cx - 155 * scale, cy - 5 * scale, cx - 15 * scale, cy + 150 * scale),
             90, 270, fill=dark, width=max(5, int(20 * scale)))
    draw.arc((cx - 155 * scale, cy - 5 * scale, cx - 15 * scale, cy + 150 * scale),
             270, 360, fill=dark, width=max(5, int(20 * scale)))

    # Body
    draw.ellipse((cx - 105 * scale, cy + 95 * scale, cx + 105 * scale, cy + 245 * scale),
                 fill=orange, outline=dark, width=max(3, int(5 * scale)))

    # Legs and paws
    draw.ellipse((cx - 92 * scale, cy + 205 * scale, cx - 22 * scale, cy + 260 * scale),
                 fill=cream, outline=dark, width=max(3, int(4 * scale)))
    draw.ellipse((cx + 22 * scale, cy + 205 * scale, cx + 92 * scale, cy + 260 * scale),
                 fill=cream, outline=dark, width=max(3, int(4 * scale)))

    # Head
    draw.ellipse((cx - 118 * scale, cy - 120 * scale, cx + 118 * scale, cy + 112 * scale),
                 fill=orange, outline=dark, width=max(3, int(6 * scale)))

    # Ears
    ear1 = [(cx - 100 * scale, cy - 91 * scale),
            (cx - 82 * scale, cy - 170 * scale),
            (cx - 20 * scale, cy - 112 * scale)]
    ear2 = [(cx + 20 * scale, cy - 112 * scale),
            (cx + 82 * scale, cy - (170 + ear_tilt) * scale),
            (cx + 100 * scale, cy - 91 * scale)]
    draw.polygon(ear1, fill=orange, outline=dark)
    draw.polygon(ear2, fill=orange, outline=dark)
    draw.polygon([(cx - 80 * scale, cy - 119 * scale),
                  (cx - 73 * scale, cy - 150 * scale),
                  (cx - 45 * scale, cy - 112 * scale)], fill="#ff9aa2")
    draw.polygon([(cx + 45 * scale, cy - 112 * scale),
                  (cx + 73 * scale, cy - 150 * scale),
                  (cx + 80 * scale, cy - 119 * scale)], fill="#ff9aa2")

    # Stripes
    for xoff in (-45, 0, 45):
        draw.line((cx + xoff * scale, cy - 112 * scale,
                   cx + xoff * 0.55 * scale, cy - 82 * scale),
                  fill=dark, width=max(3, int(7 * scale)))

    # Eyes
    if blink:
        y = cy - 25 * scale
        draw.arc((cx - 76 * scale, y - 8 * scale, cx - 28 * scale, y + 18 * scale),
                 190, 350, fill=dark, width=max(3, int(5 * scale)))
        draw.arc((cx + 28 * scale, y - 8 * scale, cx + 76 * scale, y + 18 * scale),
                 190, 350, fill=dark, width=max(3, int(5 * scale)))
    else:
        draw.ellipse((cx - 78 * scale, cy - 52 * scale, cx - 28 * scale, cy - 2 * scale),
                     fill="#fffbd4", outline=dark, width=max(2, int(4 * scale)))
        draw.ellipse((cx + 28 * scale, cy - 52 * scale, cx + 78 * scale, cy - 2 * scale),
                     fill="#fffbd4", outline=dark, width=max(2, int(4 * scale)))
        draw.ellipse((cx - 57 * scale, cy - 39 * scale, cx - 43 * scale, cy - 15 * scale), fill="#4f7f52")
        draw.ellipse((cx + 43 * scale, cy - 39 * scale, cx + 57 * scale, cy - 15 * scale), fill="#4f7f52")
        draw.ellipse((cx - 52 * scale, cy - 34 * scale, cx - 47 * scale, cy - 24 * scale), fill="#ffffff")
        draw.ellipse((cx + 47 * scale, cy - 34 * scale, cx + 52 * scale, cy - 24 * scale), fill="#ffffff")

    # Muzzle and mouth
    draw.ellipse((cx - 48 * scale, cy + 8 * scale, cx + 48 * scale, cy + 70 * scale),
                 fill=cream)
    draw.ellipse((cx - 12 * scale, cy - 2 * scale, cx + 12 * scale, cy + 15 * scale),
                 fill="#7a4a68")
    if mouth_open:
        draw.ellipse((cx - 24 * scale, cy + 15 * scale, cx + 24 * scale, cy + 67 * scale),
                     fill="#7b3148", outline=dark, width=max(2, int(4 * scale)))
        draw.ellipse((cx - 14 * scale, cy + 43 * scale, cx + 14 * scale, cy + 61 * scale),
                     fill="#ef7891")
    else:
        draw.arc((cx - 22 * scale, cy + 3 * scale, cx + 22 * scale, cy + 43 * scale),
                 20, 160, fill=dark, width=max(2, int(4 * scale)))

    # Whiskers
    for side in (-1, 1):
        for yoff in (-12, 8):
            draw.line((cx + side * 38 * scale, cy + (20 + yoff) * scale,
                       cx + side * 125 * scale, cy + (12 + yoff * 1.8) * scale),
                      fill=dark, width=max(2, int(3 * scale)))


def draw_fish(draw, cx, cy, scale=1.0, mirror=False):
    blue = "#63b9d8"
    dark = "#23465a"
    draw.ellipse((cx - 48 * scale, cy - 30 * scale, cx + 48 * scale, cy + 30 * scale),
                 fill=blue, outline=dark, width=max(2, int(4 * scale)))
    tail_points = [(cx - 42 * scale, cy),
                   (cx - 78 * scale, cy - 30 * scale),
                   (cx - 78 * scale, cy + 30 * scale)] if mirror else [
                   (cx + 42 * scale, cy),
                   (cx + 78 * scale, cy - 30 * scale),
                   (cx + 78 * scale, cy + 30 * scale)]
    draw.polygon(tail_points, fill="#8bd4e8", outline=dark)
    eye_x = cx - 24 * scale if mirror else cx + 24 * scale
    draw.ellipse((eye_x - 5 * scale, cy - 12 * scale,
                  eye_x + 5 * scale, cy - 2 * scale), fill="#ffffff")


def make_frame(frame_index):
    t = frame_index / FPS
    im = Image.new("RGB", (WIDTH, HEIGHT), "#79c9ef")
    d = ImageDraw.Draw(im)

    # Sky and kitchen
    d.rectangle((0, 0, WIDTH, HEIGHT), fill="#79c9ef")
    d.ellipse((760, 58, 895, 193), fill="#ffe57d")
    d.rectangle((0, 310, WIDTH, HEIGHT), fill="#f4b56a")
    d.rectangle((0, 320, WIDTH, HEIGHT), fill="#f7d08a")
    d.rectangle((0, 300, WIDTH, 320), fill="#c78349")
    for x in range(0, WIDTH, 160):
        d.line((x, 320, x - 80, 540), fill="#d9aa70", width=3)
    d.line((0, 420, WIDTH, 420), fill="#d7a05e", width=3)

    # Window
    d.rounded_rectangle((70, 62, 325, 245), radius=18, fill="#fff4c9", outline="#73533a", width=8)
    d.rectangle((197, 66, 205, 241), fill="#73533a")
    d.rectangle((74, 148, 321, 156), fill="#73533a")
    d.ellipse((255, 82, 300, 127), fill="#fff6a5")
    d.polygon([(75, 230), (125, 170), (178, 224), (230, 166), (321, 233), (321, 241), (75, 241)], fill="#65b787")

    # Shelf
    d.rectangle((650, 150, 875, 160), fill="#73533a")
    d.rectangle((675, 82, 735, 150), fill="#df6b67", outline="#73533a", width=4)
    d.rectangle((754, 105, 824, 150), fill="#76b96a", outline="#73533a", width=4)
    d.ellipse((828, 103, 864, 150), fill="#ffd166", outline="#73533a", width=4)

    # Armchair
    d.ellipse((500, 220, 805, 445), fill="#e75e66", outline="#713f45", width=6)
    d.rounded_rectangle((520, 255, 785, 430), radius=45, fill="#ff7a7e", outline="#713f45", width=6)

    # Cat entrance and bounce
    if t < 2.5:
        progress = min(1, t / 2.5)
        cx = 300 + progress * 250
        cy = 292 - 7 * math.sin(progress * math.pi)
    else:
        cx = 550
        cy = 292 + 5 * math.sin(t * 2.2)

    talking = 3.0 <= t < 8.2
    mouth_open = talking and int(t * 7) % 2 == 0
    blink = int(t * 5) % 11 == 10
    draw_cat(d, cx, cy, 0.82, mouth_open, blink, ear_tilt=8 * math.sin(t * 2))

    # Speech bubbles and captions
    if 2.7 <= t < 5.8:
        bubble = (170, 30, 510, 125)
        rounded_box(d, bubble, 24, "#fffdf5", "#3a5363", 5)
        d.polygon([(340, 125), (320, 155), (392, 125)], fill="#fffdf5", outline="#fffdf5")
        d.text((188, 56), "My diet starts Monday!", fill="#302b35", font=font(31, True))
    elif 5.8 <= t < 8.8:
        bubble = (165, 30, 515, 125)
        rounded_box(d, bubble, 24, "#fffdf5", "#3a5363", 5)
        d.polygon([(340, 125), (320, 155), (392, 125)], fill="#fffdf5", outline="#fffdf5")
        d.text((220, 56), "Except today...", fill="#302b35", font=font(31, True))

    # Fish appears and bounces
    if t >= 8.2:
        fish_t = min(1, (t - 8.2) / 1.2)
        fish_x = 810 - fish_t * 215
        fish_y = 205 + 18 * math.sin((t - 8.2) * 5)
        draw_fish(d, fish_x, fish_y, 0.75)

    # Late punchline
    if 10.2 <= t < 15:
        bubble = (110, 24, 470, 120)
        rounded_box(d, bubble, 24, "#fffdf5", "#3a5363", 5)
        d.polygon([(340, 120), (355, 150), (385, 120)], fill="#fffdf5", outline="#fffdf5")
        d.text((132, 50), "Monday is fishy...", fill="#302b35", font=font(30, True))
        d.text((215, 82), "I say Sunday!", fill="#e85d66", font=font(25, True))

    # End card
    if t >= 13.2:
        alpha = min(1, (t - 13.2) / 0.6)
        d.rectangle((0, 485, WIDTH, 540), fill=(53, 53, 78))
        d.text((WIDTH // 2 - 105, 498), "THE END", fill=(255, 255, 255), font=font(28, True))

    # Clock-style progress bar
    d.rectangle((20, 510, 300, 522), fill="#ffffff", outline="#4d4d68", width=2)
    d.rectangle((22, 512, 22 + int(276 * t / DURATION), 520), fill="#ef6b73")
    return np.asarray(im)


def make_audio(path):
    sample_rate = 44100
    samples = int(DURATION * sample_rate)
    audio = np.zeros(samples, dtype=np.float32)

    for i in range(samples):
        t = i / sample_rate
        envelope = 0.0
        if t < 0.25:
            envelope = min(1, t / 0.04)
        if t > 2.3:
            envelope = max(0.0, 1 - (t - 2.3) / 0.35)
        if 2.7 <= t < 5.8:
            freq = 330 if int(t * 5) % 2 == 0 else 392
            envelope = 0.11 * (0.55 + 0.45 * math.sin(t * 12) ** 2)
        elif 5.8 <= t < 8.8:
            freq = 294 if int(t * 4) % 2 == 0 else 349
            envelope = 0.10 * (0.5 + 0.5 * math.sin(t * 10) ** 2)
        elif 10.2 <= t < 13.2:
            freq = 392 if int(t * 5) % 2 == 0 else 440
            envelope = 0.12 * (0.55 + 0.45 * math.sin(t * 13) ** 2)
        else:
            freq = 220
            envelope *= 0.03
        audio[i] = envelope * math.sin(2 * math.pi * freq * t)

    # Cartoon pops
    for start in (2.35, 8.05, 10.05, 13.5):
        start_i = int(start * sample_rate)
        length = int(0.18 * sample_rate)
        for j in range(length):
            if start_i + j >= samples:
                break
            tt = j / sample_rate
            audio[start_i + j] += 0.18 * math.exp(-tt * 25) * math.sin(2 * math.pi * (520 - 800 * tt) * tt)

    pcm = np.clip(audio * 32767, -32768, 32767).astype(np.int16)
    with wave.open(str(path), "wb") as out:
        out.setnchannels(1)
        out.setsampwidth(2)
        out.setframerate(sample_rate)
        out.writeframes(pcm.tobytes())


def main():
    silent_output = OUTPUT.with_suffix(".silent.mp4")
    writer = imageio.get_writer(
        str(silent_output),
        fps=FPS,
        codec="libx264",
        format="FFMPEG",
        pixelformat="yuv420p",
        macro_block_size=1,
    )
    try:
        for i in range(FPS * DURATION):
            writer.append_data(make_frame(i))
    finally:
        writer.close()

    audio_path = OUTPUT.with_suffix(".wav")
    make_audio(audio_path)
    ffmpeg = imageio_ffmpeg.get_ffmpeg_exe()
    import subprocess

    subprocess.run([
        ffmpeg,
        "-y",
        "-i", str(silent_output),
        "-i", str(audio_path),
        "-c:v", "copy",
        "-c:a", "aac",
        "-b:a", "192k",
        "-shortest",
        str(OUTPUT),
    ], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

    silent_output.unlink(missing_ok=True)
    audio_path.unlink(missing_ok=True)
    print(OUTPUT)


if __name__ == "__main__":
    main()
