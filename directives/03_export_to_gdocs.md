# Directive: Export to Google Docs

## Goal
Take the newly drafted script (`.tmp/script.md`) and automatically create a new Google Document containing the text to allow for human review, editing, and archiving.

## Inputs
- `.tmp/script.md` (created by step 2)
- Google API `credentials.json` and `token.json` 

## Outputs
- A new document in Google Docs.
- The terminal running the script should output the link to the created Google Doc.

## Tools/Scripts to Use
- `execution/export_gdoc.py`

## Edge Cases
- If `token.json` is missing or expired, the script must trigger the OAuth flow in the user's browser to authenticate.
- If the text is extremely long, handle Google Docs API batch update limits by batching the insertion requests.

## Next Steps
The user can review the Google Doc. You can also proceed to generate the audio in `04_generate_audio.md`.
