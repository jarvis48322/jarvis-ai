
import subprocess
import sys

STEPS = [
    ("Generating Hindi advertisement scripts", "jarvis.py"),
    ("Generating Hindi voiceovers", "voice.py"),
    ("Rendering advertisement videos", "video.py")
]

def main():
    for description, filename in STEPS:
        print(f"\n===== {description} =====")

        result = subprocess.run(
            [sys.executable, filename],
            check=False
        )

        if result.returncode != 0:
            print(f"\nJARVIS stopped: {filename} failed.")
            return

    print("\nJARVIS video production finished!")

if __name__ == "__main__":
    main()
