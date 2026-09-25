import os
from paa.providers.http import HTTP
class GooglePlacesProvider:
    BASE="https://places.googleapis.com/v1"
    def __init__(self,key=None,http=None):
        self.key=key or os.environ["GOOGLE_MAPS_API_KEY"]; self.http=http or HTTP()
    async def text_search(self,text,fields="places.id,places.displayName,places.formattedAddress,places.rating"):
        r=await self.http.request("POST",f"{self.BASE}/places:searchText",
          headers={"X-Goog-Api-Key":self.key,"X-Goog-FieldMask":fields,"Content-Type":"application/json"},
          json={"textQuery":text})
        return r.json()
    async def details(self,place_id,fields="id,displayName,formattedAddress,nationalPhoneNumber,websiteUri,rating"):
        r=await self.http.request("GET",f"{self.BASE}/places/{place_id}",
          headers={"X-Goog-Api-Key":self.key,"X-Goog-FieldMask":fields})
        return r.json()
