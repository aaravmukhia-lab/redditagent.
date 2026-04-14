import os
import json
from dotenv import load_dotenv
from googleapiclient.discovery import build
from youtube_transcript_api import YouTubeTranscriptApi, TranscriptsDisabled, NoTranscriptFound

# Load Environment Variables
load_dotenv()
YOUTUBE_API_KEY = os.getenv("YOUTUBE_API_KEY")

def search_youtube(query, max_results=5):
    """Search YouTube for trending/relevant videos based on the query."""
    if not YOUTUBE_API_KEY:
        print("Missing YOUTUBE_API_KEY in .env")
        return []
    
    youtube = build("youtube", "v3", developerKey=YOUTUBE_API_KEY)
    request = youtube.search().list(
        q=query,
        part="snippet",
        maxResults=max_results,
        type="video",
        order="viewCount"
    )
    response = request.execute()
    
    videos = []
    for item in response.get("items", []):
        videos.append({
            "title": item["snippet"]["title"],
            "video_id": item["id"]["videoId"],
            "url": f"https://www.youtube.com/watch?v={item['id']['videoId']}"
        })
    return videos

def get_transcript(video_id):
    """Attempt to fetch the transcript for a video."""
    try:
        transcript_list = YouTubeTranscriptApi().fetch(video_id)
        # Combine all text pieces into one string
        full_text = " ".join([t.text for t in transcript_list])
        return full_text
    except (TranscriptsDisabled, NoTranscriptFound):
        return None
    except Exception as e:
        print(f"Error fetching transcript for {video_id}: {e}")
        return None

def main():
    query = "r/AmITheAsshole top reddit stories"
    print(f"Searching YouTube for: {query}")
    videos = search_youtube(query, max_results=5)
    
    scraped_data = []
    
    for v in videos:
        print(f"Fetching transcript for: {v['title']}...")
        text = get_transcript(v['video_id'])
        if text:
            scraped_data.append({
                "title": v["title"],
                "url": v["url"],
                "transcript": text
            })
            print(" -> Success")
        else:
            print(" -> No transcript found")
            
    # Save to tmp directory
    os.makedirs(".tmp", exist_ok=True)
    out_path = os.path.join(".tmp", "stories.json")
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(scraped_data, f, indent=4)
        
    print(f"Saved {len(scraped_data)} transcripts to {out_path}")

if __name__ == "__main__":
    main()
