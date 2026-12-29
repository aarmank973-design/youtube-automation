def generate_script(topic):
    script = f"""
Title: {topic}

Scene 1:
A colorful cartoon world appears.

Scene 2:
Two cartoon friends discover something interesting.

Scene 3:
They solve a funny little problem together.

Scene 4:
A happy ending with a positive message.

Moral:
Always be kind and helpful!
"""
    return script


if __name__ == "__main__":
    topic = input("Enter cartoon topic: ")
    print(generate_script(topic))
