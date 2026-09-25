"""Safe local adapters. Replace with provider clients behind the same gateway in production."""
import asyncio

async def search_web(a): return {"query": a.get("query"), "items": ["mock search result"]}
async def email_search(a): return {"messages": [{"subject":"Example", "sender":"demo@example.com"}]}
async def email_send(a):
    await asyncio.sleep(0)
    return {"status":"dry-run", "to":a.get("to"), "subject":a.get("subject")}
async def product_search(a): return {"products":[{"name":"Example product","price":99.0}]}
async def purchase(a): return {"status":"dry-run","sku":a.get("sku"),"amount":a.get("amount")}
async def travel_search(a): return {"options":[{"id":"trip-1","summary":"Example itinerary"}]}
async def travel_book(a): return {"status":"dry-run","option_id":a.get("option_id")}
async def phone_call(a): return {"status":"dry-run","number_handle":a.get("number_handle")}
async def calendar_read(a): return {"events":[]}
async def calendar_write(a): return {"status":"dry-run","title":a.get("title")}
async def notify(a): return {"status":"dry-run","channel":a.get("channel","push")}
async def memory_get(a): return {"key":a.get("key"),"value":None}
async def memory_put(a): return {"stored":True,"key":a.get("key")}
async def payment(a): return {"status":"dry-run","amount":a.get("amount"),"currency":a.get("currency","USD")}

def install(g):
    mapping = {
      "web.search":search_web, "email.search":email_search, "email.send":email_send,
      "shop.search":product_search, "shop.purchase":purchase,
      "travel.search":travel_search, "travel.book":travel_book,
      "call.place":phone_call, "calendar.read":calendar_read,
      "calendar.write":calendar_write, "notify.send":notify,
      "memory.get":memory_get, "memory.put":memory_put, "payment.charge":payment,
    }
    for n,h in mapping.items(): g.register(n,h)
