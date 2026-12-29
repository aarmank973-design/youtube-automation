from PIL import Image, ImageDraw, ImageFont

def create_thumbnail():
    img = Image.new(
        "RGB",
        (1280, 720),
        color=(30, 80, 160)
    )

    draw = ImageDraw.Draw(img)

    text = "FUNNY CARTOON"

    try:
        font = ImageFont.truetype(
            "DejaVuSans-Bold.ttf", 90
        )
    except OSError:
        font = ImageFont.load_default()

    draw.text(
        (100, 280),
        text,
        fill="yellow",
        font=font
    )

    img.save("thumbnail.jpg")
    print("Thumbnail Created!")

if __name__ == "__main__":
    create_thumbnail()
