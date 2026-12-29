def generate_seo(topic):
    title = f"{topic} | Funny Cartoon Story"

    description = f"""
Welcome to our cartoon channel!

Enjoy this original cartoon story:
{topic}

Subscribe for more fun videos!
"""

    tags = [
        "kids cartoon",
        "funny cartoon",
        "animated stories",
        "cartoon videos",
        "kids entertainment"
    ]

    print("TITLE:", title)
    print("\nDESCRIPTION:", description)
    print("\nTAGS:", ", ".join(tags))


if __name__ == "__main__":
    topic = input("Enter video topic: ")
    generate_seo(topic)
