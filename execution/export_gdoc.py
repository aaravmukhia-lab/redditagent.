import os.path
from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build

SCOPES = ['https://www.googleapis.com/auth/documents']

def authenticate_google_docs():
    creds = None
    # The file token.json stores the user's access and refresh tokens.
    if os.path.exists('token.json'):
        creds = Credentials.from_authorized_user_file('token.json', SCOPES)
    
    # If there are no (valid) credentials available, let the user log in.
    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            print("Refreshing access token...")
            creds.refresh(Request())
        else:
            if not os.path.exists('credentials.json'):
                print("Missing credentials.json. Please download it from Google Cloud Console.")
                return None
            print("Please authenticate via the browser...")
            flow = InstalledAppFlow.from_client_secrets_file('credentials.json', SCOPES)
            creds = flow.run_local_server(port=0)
        # Save the credentials for the next run
        with open('token.json', 'w') as token:
            token.write(creds.to_json())
    return creds

def create_and_populate_doc(creds, title, text):
    """Creates a Google Doc and inserts the text."""
    service = build('docs', 'v1', credentials=creds)
    
    # Create empty doc
    print("Creating Google Doc...")
    doc = service.documents().create(body={'title': title}).execute()
    document_id = doc.get('documentId')
    
    # Insert text into the doc
    requests = [
        {
            'insertText': {
                'location': {
                    'index': 1,
                },
                'text': text
            }
        }
    ]
    print(f"Populating Doc ID: {document_id}")
    service.documents().batchUpdate(
        documentId=document_id, body={'requests': requests}
    ).execute()
    
    return f"https://docs.google.com/document/d/{document_id}/edit"

def main():
    inp_path = os.path.join(".tmp", "script.md")
    if not os.path.exists(inp_path):
        print(f"File {inp_path} not found. Run draft_script.py first.")
        return
        
    with open(inp_path, "r", encoding="utf-8") as f:
        script_text = f.read()
        
    creds = authenticate_google_docs()
    if not creds:
        return
        
    doc_link = create_and_populate_doc(creds, title="Reddit YouTube Script", text=script_text)
    print(f"Successfully exported script to Google Docs: {doc_link}")

if __name__ == "__main__":
    main()
