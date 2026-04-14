# Directive: Analyze and Draft Script

## Goal
Read the raw transcripts from `.tmp/stories.json`, pass them through an LLM to identify the most engaging parts of the stories, and draft a polished, high-retention script or report.

## Inputs
- `.tmp/stories.json` (created by step 1)
- `OPENAI_API_KEY` or `ANTHROPIC_API_KEY` (in `.env`)
- System prompt for the LLM instructing it to act as an expert YouTube scriptwriter.

## Outputs
- `.tmp/script.md` - The finalized drafted script or report ready for voiceover or publication.

## Tools/Scripts to Use
- `execution/draft_script.py`

## Edge Cases
- If the text is too long for the LLM context window, chunk the text or process videos one by one.
- Ensure the output strictly contains the spoken text/report without markdown formatting that would ruin TTS (e.g., emojis or weird symbols might need stripping).

## Next Steps
Once `.tmp/script.md` is successfully generated, proceed to `03_export_to_gdocs.md` and `04_generate_audio.md`.
