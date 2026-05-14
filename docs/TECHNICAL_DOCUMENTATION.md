# FashionNexus AI — BASP
## Technical Documentation

**Version:** 1.0.0 | **Stack:** Python FastAPI + React | **Author:** Bhupesh Bandi

---

## 1. System Overview

FashionNexus AI is a full-stack web application consisting of:
- A **Python FastAPI backend** serving a REST API
- A **React frontend** (single-file, zero build step for v1.0)
- A **JSON product data store** (PostgreSQL target for v1.5)

```
fashion-ai-basp/
├── backend/
│   ├── main.py                  # FastAPI application (all routes)
│   ├── requirements.txt         # Python dependencies
│   └── data/
│       └── products.json        # Product & price data store
├── frontend/
│   └── index.html               # React SPA (self-contained)
├── docs/
│   ├── USER_DOCUMENTATION.md
│   ├── TECHNICAL_DOCUMENTATION.md
│   └── API_DOCUMENTATION.md
├── .gitignore
├── docker-compose.yml
└── README.md
```

---

## 2. Backend Setup

### Prerequisites
- Python 3.10+
- pip

### Installation

```bash
cd backend
pip install -r requirements.txt
```

### Running the Server

```bash
# Development (auto-reload)
uvicorn main:app --reload --host 0.0.0.0 --port 8000

# Or directly
python main.py
```

The API will be available at:
- Base URL: `http://localhost:8000`
- Swagger UI (interactive docs): `http://localhost:8000/docs`
- ReDoc: `http://localhost:8000/redoc`

### Dependencies

| Package | Version | Purpose |
|---------|---------|---------|
| fastapi | 0.110.0 | Web framework |
| uvicorn | 0.27.1 | ASGI server |
| pydantic | 2.6.1 | Data validation |
| python-multipart | 0.0.9 | File upload support |
| httpx | 0.27.0 | Async HTTP client |

---

## 3. Frontend Setup

The frontend is a self-contained HTML file using React via CDN. No build step required.

### Running Locally

Simply open `frontend/index.html` in a browser **after** the backend is running.

```bash
# macOS / Linux
open frontend/index.html

# Windows
start frontend/index.html
```

> **Note:** For API calls to work, the backend must be running on `http://localhost:8000`. If the backend is unavailable, the frontend automatically falls back to built-in mock data.

### For Production Deployment

Convert to a Vite project:

```bash
npm create vite@latest frontend-vite -- --template react
cd frontend-vite
npm install
# Copy component logic from index.html into src/
npm run build
```

---

## 4. Docker Deployment

A `docker-compose.yml` is included for containerized deployment:

```bash
docker-compose up --build
```

Services:
- `backend`: FastAPI on port 8000
- `frontend`: Nginx serving static files on port 3000

---

## 5. API Architecture

### Core Design Principles

- **RESTful** — All endpoints follow standard HTTP conventions
- **CORS-enabled** — Frontend can communicate with backend from any origin
- **Auto-documented** — FastAPI generates OpenAPI 3.0 spec automatically
- **Stateless** — No session state; all filtering/sorting server-side

### Route Summary

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/` | Health check + API info |
| GET | `/health` | Service health status |
| GET | `/api/search` | Full-text + filtered product search |
| GET | `/api/products/{id}` | Single product detail |
| GET | `/api/categories` | Category list with counts |
| GET | `/api/trending` | Top trending products |
| GET | `/api/compare/{id}` | Full price comparison for one item |
| GET | `/api/platforms` | Platform statistics |
| GET | `/api/stats` | Aggregate platform statistics |
| GET | `/api/ai/recommend` | AI style recommendations |
| GET | `/api/ai/style-dna` | Style DNA profile analysis |

---

## 6. Data Schema

### Product Object

```json
{
  "id": "p001",
  "name": "Classic White Oversized Tee",
  "brand": "Zara",
  "category": "tops",
  "gender": "unisex",
  "color": "white",
  "style": "casual",
  "image": "https://...",
  "tags": ["minimalist", "streetwear", "basics"],
  "prices": [
    {
      "platform": "H&M",
      "price": 19.99,
      "url": "https://hm.com",
      "in_stock": true,
      "shipping": 0.00
    }
  ],
  "rating": 4.5,
  "reviews": 1243,
  "trending_score": 88
}
```

### Enriched Product (API Response)

All `/search` and `/trending` responses include additional computed fields:

```json
{
  "...": "all base fields",
  "best_price": { "platform": "H&M", "price": 19.99, "shipping": 0 },
  "all_prices_sorted": [...],
  "deal_score": 65,
  "max_savings": 20.00
}
```

---

## 7. AI Logic

### Recommendation Engine (`/api/ai/recommend`)

The recommendation engine uses a multi-factor scoring model:

```
score = style_match_bonus (0-50)
      + tag_match_bonus (0-20)
      + trending_score * 0.3
      + rating * 5
```

Items are ranked by score and filtered by:
- Category exclusion (if recommending complements)
- Budget cap
- Style alignment

### Style DNA Algorithm (`/api/ai/style-dna`)

Given a set of product IDs:
1. Extract styles, categories, and tags from all items
2. Count frequency of each style category → determine dominant style
3. Map dominant style to a persona archetype
4. Calculate average price → assign budget tier
5. Surface top 5 signature keywords

### BASP Score

```
savings_pct = (max_price - min_price) / max_price * 100
basp_score = min(savings_pct * 2, 100)
```

Green: score ≥ 70 | Amber: score ≥ 40 | Red: score < 40

---

## 8. Extending the Platform

### Adding More Products

Edit `backend/data/products.json` and follow the existing schema. Each product must include at least 3 platform price entries for meaningful comparison.

### Adding Real Scrapers (v1.5)

Planned scraping architecture:
```python
# services/scraper_service.py
async def scrape_platform(platform: str, query: str) -> List[PriceEntry]:
    # Use httpx + BeautifulSoup or Playwright
    pass
```

Target platforms for live scraping: ASOS, H&M, Zara, Amazon (via Product Advertising API).

### Adding LLM Styling (v2.0)

```python
# services/llm_service.py
from anthropic import Anthropic
client = Anthropic()

async def get_style_advice(product: dict) -> str:
    response = client.messages.create(
        model="claude-opus-4-5-20251101",
        messages=[{"role":"user","content":f"Style advice for: {product['name']}"}]
    )
    return response.content[0].text
```

---

## 9. Environment Variables (Future)

```env
DATABASE_URL=postgresql://user:pass@localhost/fashionnexus
ANTHROPIC_API_KEY=sk-ant-...
AMAZON_PRODUCT_API_KEY=...
ASOS_API_KEY=...
REDIS_URL=redis://localhost:6379
```

---

## 10. Testing

```bash
# Install test dependencies
pip install pytest httpx

# Run tests
pytest tests/

# Test a specific endpoint manually
curl http://localhost:8000/api/search?q=jeans&sort=price_asc
curl http://localhost:8000/api/compare/p001
curl http://localhost:8000/api/ai/recommend?style=casual&budget=100
```

---

*For API endpoint reference, see `API_DOCUMENTATION.md`. For user-facing product overview, see `USER_DOCUMENTATION.md`.*
