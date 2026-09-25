"""Legacy only: Google Custom Search JSON API is closed to new customers and sunsets for existing users Jan 1 2027."""
import os
from paa.providers.http import HTTP
class GoogleLegacyCustomSearch:
    def __init__(self,key=None,cx=None,http=None):
        self.key=key or os.environ["GOOGLE_CSE_API_KEY"]; self.cx=cx or os.environ["GOOGLE_CSE_ID"]; self.http=http or HTTP()
    async def search(self,q,num=10):
        r=await self.http.request("GET","https://www.googleapis.com/customsearch/v1",
          params={"key":self.key,"cx":self.cx,"q":q,"num":min(num,10)})
        return [{"title":x.get("title"),"url":x.get("link"),"snippet":x.get("snippet")} for x in r.json().get("items",[])]
