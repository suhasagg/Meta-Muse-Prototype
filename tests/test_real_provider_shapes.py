import pytest
from paa.providers.google_places import GooglePlacesProvider
class R:
    def __init__(self,d):self.d=d
    def json(self):return self.d
class FakeHTTP:
    def __init__(self):self.calls=[]
    async def request(self,*a,**k):self.calls.append((a,k));return R({"places":[]})
@pytest.mark.asyncio
async def test_places_field_mask():
    h=FakeHTTP(); p=GooglePlacesProvider("k",h); await p.text_search("coffee")
    assert "X-Goog-FieldMask" in h.calls[0][1]["headers"]
