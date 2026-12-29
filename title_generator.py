def generate_title(topic):
    return f"{topic} | Funny Kids Cartoon"

def generate_description(topic):
    return f"""
Watch this fun cartoon story about {topic}!

Enjoy the story and share your thoughts.
Subscribe for more original cartoon videos.
"""

if __name__ == "__main__":
    topic = input("Enter video topic: ")

    print("TITLE:")
    print(generate_title(topic))

    print("\nDESCRIPTION:")
    print(generate_description(topic))
