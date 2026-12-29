def create_scenes(topic):
    scenes = [
        "Scene 1: Colorful cartoon introduction",
        "Scene 2: Introduce two funny characters",
        "Scene 3: A funny problem happens",
        "Scene 4: Characters solve the problem",
        "Scene 5: Happy ending and moral"
    ]

    print("\nVIDEO TOPIC:", topic)
    print("\nVIDEO SCENES:")

    for scene in scenes:
        print(scene)


if __name__ == "__main__":
    topic = input("Enter cartoon topic: ")
    create_scenes(topic)
