
import asyncio
import json
from pathlib import Path
import edge_tts

ROOT = Path(__file__).parent
OUTPUT = ROOT / "output"

VOICE = "hi-IN-MadhurNeural"

async def create_voice(text, output_file):
    communicate = edge_tts.Communicate(
        text=text,
        voice=VOICE,
        rate="+5%",
        volume="+0%"
    )
    await communicate.save(str(output_file))

async def main():
    scripts = list(OUTPUT.glob("*/*_script.json"))

    if not scripts:
        print("No scripts found. Run jarvis.py first.")
        return

    for script_file in scripts:
        with open(script_file, encoding="utf-8") as f:
            script = json.load(f)

        narration = " ".join(
            scene["voiceover"] for scene in script["scenes"]
        )

        audio_file = script_file.parent / (
            script["style"] + "_voice.mp3"
        )

        await create_voice(narration, audio_file)
        print(f"Voice created: {audio_file}")

    print("JARVIS Hindi voice generation completed!")

if __name__ == "__main__":
    asyncio.run(main())
