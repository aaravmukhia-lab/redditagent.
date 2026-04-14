# Directive: Scrape YouTube for Reddit Stories

## Goal
Search YouTube for trending/latest videos that feature Reddit stories (e.g. "r/AmITheAsshole top posts" or "Reddit stories"), extract their automatically generated transcripts, and save the raw text to a temporary JSON file.

## Inputs
- Search query (e.g., "r/AmITheAsshole", "petty revenge reddit")
- `YOUTUBE_API_KEY` (in `.env`)

## Outputs
- `.tmp/stories.json` - A JSON file containing the video title, URL, and full text transcript.

## Tools/Scripts to Use
- `execution/scrape_youtube.py`

## Edge Cases
- If a video doesn't have a transcript available, skip it and try the next one.
- Handle YouTube API quotas limits gracefully.

## Next Steps
Once `.tmp/stories.json` is successfully generated, proceed to `02_analyze_and_draft.md`.
