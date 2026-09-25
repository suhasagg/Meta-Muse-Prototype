import base64
from email.message import EmailMessage
from google.oauth2.credentials import Credentials
from googleapiclient.discovery import build
class GmailProvider:
    def __init__(self, token:str, refresh_token:str|None=None, client_id:str|None=None, client_secret:str|None=None):
        self.creds=Credentials(token=token,refresh_token=refresh_token,client_id=client_id,client_secret=client_secret,
                               token_uri="https://oauth2.googleapis.com/token")
    def _svc(self): return build("gmail","v1",credentials=self.creds,cache_discovery=False)
    def search(self,q,max_results=20):
        data=self._svc().users().messages().list(userId="me",q=q,maxResults=max_results).execute()
        return data.get("messages",[])
    def send(self,to,subject,body):
        m=EmailMessage(); m["To"]=to; m["Subject"]=subject; m.set_content(body)
        raw=base64.urlsafe_b64encode(m.as_bytes()).decode()
        return self._svc().users().messages().send(userId="me",body={"raw":raw}).execute()
