# Directive: Generate Audio (TTS)

## Goal
Convert the drafted script (`.tmp/script.md`) into a high-quality voiceover audio file using a Text-to-Speech API (like ElevenLabs or OpenAI TTS).

## Inputs
- `.tmp/script.md` (created by step 2)
- API key for the TTS provider (e.g., `OPENAI_API_KEY` or `ELEVENLABS_API_KEY` in `.env`)

## Outputs
- `.tmp/audio.mp3` - The finalized voiceover audio file.

## Tools/Scripts to Use
- `execution/generate_tts.py`

## Edge Cases
- Most TTS APIs have a character limit per request (e.g., OpenAI's limit is 4096 characters). The script *must* split `.tmp/script.md` into chunks, generate audio for each chunk, and stitch them together (using e.g., `pydub` or binary concatenation if MP3).
- Network timeouts when generating large audio files.

## Review
The user can now listen to the generated `.tmp/audio.mp3` and pair it with background gameplay or visuals for their YouTube video.
