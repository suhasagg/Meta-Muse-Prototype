import os,time,asyncio
from paa.providers.http import HTTP
class AmazonCreatorsProvider:
    BASE="https://creatorsapi.amazon"
    TOKEN_ENDPOINTS={"NA":"https://api.amazon.com/auth/o2/token",
                     "EU":"https://api.amazon.co.uk/auth/o2/token",
                     "FE":"https://api.amazon.co.jp/auth/o2/token"}
    def __init__(self,client_id=None,client_secret=None,partner_tag=None,marketplace="www.amazon.in",region="EU",http=None):
        self.client_id=client_id or os.environ["AMAZON_CREATORS_CLIENT_ID"]
        self.client_secret=client_secret or os.environ["AMAZON_CREATORS_CLIENT_SECRET"]
        self.partner_tag=partner_tag or os.environ["AMAZON_PARTNER_TAG"]
        self.marketplace=marketplace; self.region=region; self.http=http or HTTP()
        self._token=None; self._expires=0; self._lock=asyncio.Lock()
    async def _access_token(self):
        async with self._lock:
            if self._token and time.time()<self._expires-60:return self._token
            r=await self.http.request("POST",self.TOKEN_ENDPOINTS[self.region],
              headers={"Content-Type":"application/json"},
              json={"grant_type":"client_credentials","client_id":self.client_id,
                    "client_secret":self.client_secret,"scope":"creatorsapi::default"})
            d=r.json(); self._token=d["access_token"]; self._expires=time.time()+int(d.get("expires_in",3600)); return self._token
    async def _post(self,path,payload):
        token=await self._access_token()
        payload={**payload,"marketplace":self.marketplace,"partnerTag":self.partner_tag}
        r=await self.http.request("POST",f"{self.BASE}{path}",
          headers={"Authorization":f"Bearer {token}","Content-Type":"application/json","x-marketplace":self.marketplace},
          json=payload)
        return r.json()
    async def search_items(self,keywords,item_count=10):
        return await self._post("/catalog/v1/searchItems",{
          "keywords":keywords,"itemCount":min(item_count,10),
          "resources":["images.primary.medium","itemInfo.title","itemInfo.byLineInfo","offersV2"]})
    async def get_items(self,asins):
        return await self._post("/catalog/v1/getItems",{
          "itemIds":asins[:10],"itemIdType":"ASIN",
          "resources":["images.primary.large","itemInfo.title","itemInfo.features","offersV2","parentASIN"]})
