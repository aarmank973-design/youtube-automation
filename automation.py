from script_generator import generate_script
from title_generator import generate_title, generate_description
from scene_planner import create_scenes

def main():
    print("=== YOUTUBE AUTOMATION ===")

    topic = input("Enter Cartoon Video Topic: ")

    print("\n--- VIDEO SCRIPT ---")
    script = generate_script(topic)
    print(script)

    print("\n--- VIDEO TITLE ---")
    print(generate_title(topic))

    print("\n--- DESCRIPTION ---")
    print(generate_description(topic))

    print("\n--- VIDEO SCENES ---")
    create_scenes(topic)

    print("\nAutomation Completed!")

if __name__ == "__main__":
    main()
