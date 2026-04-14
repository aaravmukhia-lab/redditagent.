import os
import asyncio
import edge_tts

def generate_tts_sync(text, output_file):
    print("Generating audio via Edge TTS (100% Free)...")
    
    # We will use the popular English Microsoft Aria voice.
    # Other free voices include: en-US-GuyNeural, en-US-ChristopherNeural 
    voice = "en-US-AriaNeural"
    
    # edge-tts is an async library, so we run the command synchronously using asyncio.run
    communicate = edge_tts.Communicate(text, voice)
    asyncio.run(communicate.save(output_file))

    print(f"Audio successfully saved to {output_file}")

def main():
    inp_path = os.path.join(".tmp", "script.md")
    if not os.path.exists(inp_path):
        print(f"File {inp_path} not found. Run draft_script.py first.")
        return
        
    with open(inp_path, "r", encoding="utf-8") as f:
        script_text = f.read()
        
    os.makedirs(".tmp", exist_ok=True)
    out_path = os.path.join(".tmp", "audio.mp3")
    
    generate_tts_sync(script_text, out_path)

if __name__ == "__main__":
    main()
