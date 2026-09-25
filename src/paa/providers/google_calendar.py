from google.oauth2.credentials import Credentials
from googleapiclient.discovery import build
class GoogleCalendarProvider:
    def __init__(self,token,refresh_token=None,client_id=None,client_secret=None):
        self.creds=Credentials(token=token,refresh_token=refresh_token,client_id=client_id,client_secret=client_secret,
                               token_uri="https://oauth2.googleapis.com/token")
    def _svc(self): return build("calendar","v3",credentials=self.creds,cache_discovery=False)
    def list_events(self,time_min,max_results=20):
        return self._svc().events().list(calendarId="primary",timeMin=time_min,maxResults=max_results,
            singleEvents=True,orderBy="startTime").execute().get("items",[])
    def create_event(self,event):
        return self._svc().events().insert(calendarId="primary",body=event,sendUpdates="all").execute()
