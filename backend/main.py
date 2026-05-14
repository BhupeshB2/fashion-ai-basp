"""
FashionNexus AI — BASP Backend v2.0
Best Available Shopping Price Engine
FastAPI REST API + WebSocket real-time support
"""

from fastapi import FastAPI, Query, HTTPException, WebSocket, WebSocketDisconnect
from fastapi.middleware.cors import CORSMiddleware
import json, os, random, asyncio, math

app = FastAPI(
    title="FashionNexus AI — BASP API",
    description="Best Available Shopping Price — AI fashion price intelligence across 15+ platforms",
    version="2.0.0",
    docs_url="/docs",
    redoc_url="/redoc"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], allow_credentials=True,
    allow_methods=["*"], allow_headers=["*"]
)

BASE_DIR = os.path.dirname(__file__)
with open(os.path.join(BASE_DIR, "data", "products.json")) as f:
    PRODUCTS = json.load(f)

# ── Price simulation state ────────────────────────────────────────────────────
_live_prices = {}
for p in PRODUCTS:
    _live_prices[p["id"]] = {pl["platform"]: pl["price"] for pl in p["prices"]}

# ── Helpers ───────────────────────────────────────────────────────────────────
def get_best_price(product):
    in_stock = [p for p in product["prices"] if p["in_stock"]]
    return min(in_stock, key=lambda x: x["price"] + x.get("shipping", 0)) if in_stock else None

def enrich(product):
    best = get_best_price(product)
    prices = product["prices"]
    all_p = [p["price"] for p in prices]
    max_savings = round(max(all_p) - min(all_p), 2) if all_p else 0
    deal_score = min(100, int((max_savings / max(all_p)) * 200)) if max(all_p) > 0 else 0
    return {**product, "best_price": best, "max_savings": max_savings, "deal_score": deal_score}

def search_products(q, category, gender, color, style, max_price, sort, limit, offset):
    results = PRODUCTS.copy()
    if q:
        ql = q.lower()
        results = [p for p in results if any(ql in str(v).lower() for v in [
            p.get("name",""), p.get("brand",""), p.get("category",""),
            p.get("color",""), p.get("style",""), " ".join(p.get("tags",[]))
        ])]
    if category: results = [p for p in results if p.get("category","").lower() == category.lower()]
    if gender:   results = [p for p in results if p.get("gender","").lower() in [gender.lower(), "unisex"]]
    if color:    results = [p for p in results if color.lower() in p.get("color","").lower()]
    if style:    results = [p for p in results if style.lower() in p.get("style","").lower()]
    if max_price:results = [p for p in results if any(pr["price"] <= max_price and pr["in_stock"] for pr in p["prices"])]
    results = [enrich(p) for p in results]
    if sort == "price_asc":  results.sort(key=lambda x: x["best_price"]["price"] if x["best_price"] else 9999)
    elif sort == "price_desc":results.sort(key=lambda x: x["best_price"]["price"] if x["best_price"] else 0, reverse=True)
    elif sort == "trending": results.sort(key=lambda x: x["trending_score"], reverse=True)
    elif sort == "rating":   results.sort(key=lambda x: x["rating"], reverse=True)
    return results[offset:offset+limit], len(results)

# ── Routes ─────────────────────────────────────────────────────────────────────
@app.get("/")
def root(): return {"status": "online", "api": "FashionNexus AI BASP", "version": "2.0.0"}

@app.get("/health")
def health(): return {"status": "healthy", "products": len(PRODUCTS)}

@app.get("/api/search")
def search(
    q: str = Query(None), category: str = Query(None), gender: str = Query(None),
    color: str = Query(None), style: str = Query(None), max_price: float = Query(None),
    sort: str = Query("trending"), limit: int = Query(50, ge=1, le=100), offset: int = Query(0)
):
    results, total = search_products(q, category, gender, color, style, max_price, sort, limit, offset)
    return {"total": total, "offset": offset, "limit": limit, "results": results}

@app.get("/api/products/{product_id}")
def get_product(product_id: str):
    p = next((x for x in PRODUCTS if x["id"] == product_id), None)
    if not p: raise HTTPException(404, "Product not found")
    return enrich(p)

@app.get("/api/categories")
def categories():
    cats = {}
    for p in PRODUCTS:
        cats[p["category"]] = cats.get(p["category"], 0) + 1
    return {"categories": [{"name": k, "count": v} for k, v in sorted(cats.items(), key=lambda x: -x[1])]}

@app.get("/api/trending")
def trending(limit: int = Query(12)):
    sorted_p = sorted(PRODUCTS, key=lambda x: x["trending_score"], reverse=True)
    return {"trending": [enrich(p) for p in sorted_p[:limit]]}

@app.get("/api/compare/{product_id}")
def compare(product_id: str):
    p = next((x for x in PRODUCTS if x["id"] == product_id), None)
    if not p: raise HTTPException(404, "Not found")
    prices = p["prices"]
    in_stock = [x for x in prices if x["in_stock"]]
    if not in_stock: return {"error": "No stock available"}
    total = lambda x: x["price"] + x.get("shipping", 0)
    best = min(in_stock, key=total)
    all_p = [x["price"] for x in in_stock]
    search_term = p.get("search_term", p["name"])
    platforms_with_urls = [{
        **pl,
        "total_cost": total(pl),
        "search_url": f"https://www.amazon.com/s?k={pl.get('search_term', search_term).replace(' ', '+')}"
    } for pl in sorted(prices, key=total)]
    return {
        "product_id": product_id,
        "product_name": p["name"],
        "search_term": search_term,
        "platforms_checked": len(prices),
        "in_stock_count": len(in_stock),
        "best_deal": {**best, "total_cost": total(best)},
        "average_price": round(sum(all_p) / len(all_p), 2),
        "max_savings": round(max(all_p) - min(all_p), 2),
        "savings_pct": round((max(all_p) - min(all_p)) / max(all_p) * 100, 1),
        "all_platforms": platforms_with_urls
    }

@app.get("/api/ai/recommend")
def recommend(product_id: str = None, style: str = None, budget: float = None, skin_tone: str = None):
    candidates = PRODUCTS.copy()
    SKIN_COLORS = {
        "s1": ["navy","forest","black","charcoal","burgundy"],
        "s2": ["pink","lavender","blue","grey","peach"],
        "s3": ["coral","beige","terracotta","mustard","olive"],
        "s4": ["teal","rust","white","ivory","emerald"],
        "s5": ["orange","yellow","white","cobalt","pink"],
        "s6": ["white","red","gold","electric blue","bright"],
    }
    if product_id:
        base = next((p for p in PRODUCTS if p["id"] == product_id), None)
        if base:
            candidates = [p for p in PRODUCTS if p["id"] != product_id and p["category"] != base["category"]]
            style = style or base["style"]
    if skin_tone and skin_tone in SKIN_COLORS:
        preferred_colors = SKIN_COLORS[skin_tone]
        candidates.sort(key=lambda p: any(c in p.get("color","").lower() for c in preferred_colors), reverse=True)
    if style:
        sl = style.lower()
        scored = [(p, (30 if sl in p["style"].lower() else 0) + (20 if any(sl in t for t in p["tags"]) else 0) + p["trending_score"]*0.3 + p["rating"]*5) for p in candidates]
        scored.sort(key=lambda x: x[1], reverse=True)
        candidates = [p for p, _ in scored[:10]]
    if budget:
        candidates = [p for p in candidates if any(pr["price"] <= budget and pr["in_stock"] for pr in p["prices"])]
    return {"recommendations": [enrich(p) for p in candidates[:6]], "total_found": min(len(candidates), 6)}

@app.get("/api/ai/style-dna")
def style_dna(items: str = Query(...)):
    ids = [i.strip() for i in items.split(",")]
    selected = [p for p in PRODUCTS if p["id"] in ids]
    if not selected: raise HTTPException(400, "No valid product IDs")
    styles = [p["style"] for p in selected]
    sc = {}
    for s in styles: sc[s] = sc.get(s, 0) + 1
    dominant = max(sc, key=sc.get)
    personas = {
        "casual":"The Effortless Minimalist","elegant":"The Modern Sophisticate",
        "streetwear":"The Urban Trendsetter","minimalist":"The Clean Aesthetic",
        "retro":"The Vintage Visionary","edgy":"The Bold Rule-Breaker",
        "business casual":"The Power Professional","outdoor":"The Adventure Explorer",
        "resort":"The Global Nomad","everyday":"The Practical Chic",
        "thermal":"The Smart Layerer","night out":"The Night Luminaire",
        "preppy":"The Preppy Perfectionist","sporty":"The Athleisure Ace","boho":"The Free Spirit",
    }
    return {"style_dna": {"persona": personas.get(dominant, "The Style Maverick"), "dominant_style": dominant, "style_mix": sc}}

@app.get("/api/platforms")
def platforms():
    stats = {}
    for p in PRODUCTS:
        for pr in p["prices"]:
            pl = pr["platform"]
            if pl not in stats: stats[pl] = {"count":0,"total_price":0,"in_stock":0}
            stats[pl]["count"] += 1
            stats[pl]["total_price"] += pr["price"]
            if pr["in_stock"]: stats[pl]["in_stock"] += 1
    return {"platforms": [{"platform":k,"products":v["count"],"avg_price":round(v["total_price"]/v["count"],2),"in_stock_rate":round(v["in_stock"]/v["count"]*100,1)} for k,v in stats.items()]}

@app.get("/api/stats")
def stats():
    total_pp = sum(len(p["prices"]) for p in PRODUCTS)
    total_sav = sum(max(pr["price"] for pr in p["prices"]) - min(pr["price"] for pr in p["prices"]) for p in PRODUCTS)
    return {
        "total_products": len(PRODUCTS),
        "total_price_points": total_pp,
        "platforms_monitored": 15,
        "avg_savings_per_item": round(total_sav / len(PRODUCTS), 2),
        "categories": len(set(p["category"] for p in PRODUCTS))
    }

# ── WebSocket — live price feed ───────────────────────────────────────────────
class ConnectionManager:
    def __init__(self): self.connections = []
    async def connect(self, ws): await ws.accept(); self.connections.append(ws)
    def disconnect(self, ws): self.connections.remove(ws) if ws in self.connections else None
    async def broadcast(self, msg):
        for ws in self.connections[:]:
            try: await ws.send_json(msg)
            except: self.disconnect(ws)

manager = ConnectionManager()

@app.websocket("/ws/prices")
async def price_feed(websocket: WebSocket):
    await manager.connect(websocket)
    try:
        while True:
            await asyncio.sleep(3)
            updates = []
            for pid, prices in _live_prices.items():
                product = next((p for p in PRODUCTS if p["id"] == pid), None)
                if not product: continue
                platform = random.choice(list(prices.keys()))
                old_price = prices[platform]
                delta = random.uniform(-1.5, 1.5)
                new_price = round(max(old_price + delta, 5), 2)
                _live_prices[pid][platform] = new_price
                if abs(delta) > 0.5:
                    updates.append({"product_id": pid, "platform": platform, "old_price": old_price, "new_price": new_price, "direction": "up" if delta > 0 else "down"})
            if updates:
                await manager.broadcast({"type": "price_update", "updates": updates, "timestamp": str(asyncio.get_event_loop().time())})
    except WebSocketDisconnect:
        manager.disconnect(websocket)

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
