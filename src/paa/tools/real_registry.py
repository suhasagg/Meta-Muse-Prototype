"""Production provider wiring. Secrets are loaded at runtime, never stored in prompts/graph state."""
import asyncio, os
from paa.providers.google_places import GooglePlacesProvider
from paa.providers.amazon_creators import AmazonCreatorsProvider
from paa.providers.google_legacy_search import GoogleLegacyCustomSearch

def install_real_read_tools(gateway):
    if os.getenv("GOOGLE_MAPS_API_KEY"):
        p=GooglePlacesProvider()
        async def places(a): return await p.text_search(a["query"])
        gateway.register("places.search",places)
    if os.getenv("AMAZON_CREATORS_CLIENT_ID") and os.getenv("AMAZON_CREATORS_CLIENT_SECRET") and os.getenv("AMAZON_PARTNER_TAG"):
        a=AmazonCreatorsProvider(marketplace=os.getenv("AMAZON_MARKETPLACE","www.amazon.in"),
                                 region=os.getenv("AMAZON_REGION","EU"))
        async def products(x): return await a.search_items(x["query"])
        gateway.register("amazon.search",products)
    if os.getenv("GOOGLE_CSE_API_KEY") and os.getenv("GOOGLE_CSE_ID"):
        s=GoogleLegacyCustomSearch()
        async def legacy(x): return {"items":await s.search(x["query"])}
        gateway.register("google_legacy.search",legacy)
