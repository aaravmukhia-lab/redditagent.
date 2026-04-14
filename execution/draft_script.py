import os
import json
from dotenv import load_dotenv
import openai

# Load Environment Variables
load_dotenv()
OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")

def draft_script(transcripts_data):
    """Use an LLM to extract the best story and rewrite it into a script."""
    if not OPENROUTER_API_KEY:
        print("Missing OPENROUTER_API_KEY in .env")
        return None
        
    client = openai.OpenAI(
        base_url="https://openrouter.ai/api/v1",
        api_key=OPENROUTER_API_KEY,
    )
    
    # Combine some of the transcripts as context
    # Usually you'd pick one or summarize them, we will just pass a chunk.
    combined_text = "\\n\\n---\\n\\n".join([item["transcript"] for item in transcripts_data[:2]])
    
    prompt = f"""
    You are an expert YouTube scriptwriter. I have provided raw transcripts from popular Reddit story videos.
    Please extract the most engaging, dramatic story from this text, and rewrite it into a polished, high-retention 
    YouTube voiceover script. The script should be read naturally without markdown symbols like emojis or asterisks 
    that might confuse a Text-to-Speech engine. 
    
    Here is the raw transcript text:
    {combined_text[:10000]} # Limit characters just in case
    """
    
    print("Calling OpenRouter to draft the script...")
    response = client.chat.completions.create(
        model="nvidia/nemotron-3-nano-30b-a3b:free",
        max_tokens=4000,
        messages=[
            {"role": "system", "content": "You write engaging Youtube Scripts for Reddit stories."},
            {"role": "user", "content": prompt}
        ],
        temperature=0.7
    )
    
    return response.choices[0].message.content

def main():
    inp_path = os.path.join(".tmp", "stories.json")
    if not os.path.exists(inp_path):
        print(f"File {inp_path} not found. Run scrape_youtube.py first.")
        return
        
    with open(inp_path, "r", encoding="utf-8") as f:
        data = json.load(f)
        
    if not data:
        print("No transcripts available in stories.json")
        return
        
    script_text = draft_script(data)
    
    if script_text:
        out_path = os.path.join(".tmp", "script.md")
        os.makedirs(".tmp", exist_ok=True)
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(script_text)
        print(f"Successfully drafted script to {out_path}")

if __name__ == "__main__":
    main()
