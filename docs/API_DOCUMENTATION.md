# ✦ FashionNexus AI — API Documentation

This document provides a detailed reference for the FashionNexus AI (BASP) REST API.

## 🔗 Base URL
- **Local:** `http://localhost:8000`
- **Docker:** `http://localhost:8000`

---

## 🛠️ Authentication
Currently, the API is open and does not require authentication for the public demo.

---

## 📦 Endpoints

### 1. Search Products
Search for products across the catalog with optional filters and sorting.

- **URL:** `/api/search`
- **Method:** `GET`
- **Query Parameters:**
  - `q` (string): Search query (item name, brand, color, etc.)
  - `category` (string): Filter by category (e.g., `t-shirts`, `sneakers`)
  - `gender` (string): Filter by gender (`men`, `women`, `unisex`)
  - `color` (string): Filter by color
  - `style` (string): Filter by style aesthetic
  - `max_price` (float): Maximum best price filter
  - `sort` (string): Sort by `trending`, `price_asc`, `price_desc`, or `rating`
  - `limit` (int): Number of results per page (default: 50)
  - `offset` (int): Pagination offset

**Response (200 OK):**
```json
{
  "total": 12,
  "offset": 0,
  "limit": 50,
  "results": [
    {
      "id": "t001",
      "name": "Essential White Crew Neck T-Shirt",
      "brand": "Uniqlo",
      "best_price": { "platform": "H&M", "price": 9.99, "shipping": 0 },
      "max_savings": 5.0,
      "deal_score": 75,
      ...
    }
  ]
}
```

---

### 2. Get Product Details
Fetch complete data for a specific product by ID.

- **URL:** `/api/products/{product_id}`
- **Method:** `GET`

**Response (200 OK):**
```json
{
  "id": "t001",
  "name": "Essential White Crew Neck T-Shirt",
  "brand": "Uniqlo",
  "prices": [...],
  "best_price": {...},
  "deal_score": 75,
  ...
}
```

---

### 3. BASP Price Comparison
Get a detailed comparison of prices across all monitored platforms for a specific item.

- **URL:** `/api/compare/{product_id}`
- **Method:** `GET`

**Response (200 OK):**
```json
{
  "product_id": "t001",
  "product_name": "Essential White Crew Neck T-Shirt",
  "platforms_checked": 5,
  "in_stock_count": 4,
  "best_deal": { "platform": "H&M", "price": 9.99, "total_cost": 9.99 },
  "average_price": 13.50,
  "max_savings": 5.0,
  "savings_pct": 33.3,
  "all_platforms": [...]
}
```

---

### 4. AI Style Recommendations
Get personalized product recommendations based on style, budget, or skin tone.

- **URL:** `/api/ai/recommend`
- **Method:** `GET`
- **Query Parameters:**
  - `product_id` (string): Find items that complement this product
  - `style` (string): Filter by preferred style aesthetic
  - `budget` (float): Maximum price limit
  - `skin_tone` (string): Skin tone ID (s1-s6) for color matching

**Response (200 OK):**
```json
{
  "recommendations": [...],
  "total_found": 6
}
```

---

### 5. Style DNA Analysis
Analyze a set of items to determine the user's style persona.

- **URL:** `/api/ai/style-dna`
- **Method:** `GET`
- **Query Parameters:**
  - `items` (string): Comma-separated list of product IDs

**Response (200 OK):**
```json
{
  "style_dna": {
    "persona": "The Effortless Minimalist",
    "dominant_style": "minimalist",
    "style_mix": { "minimalist": 3, "casual": 1 }
  }
}
```

---

### 6. Live Price Feed (WebSocket)
Subscribe to real-time price updates for all products.

- **URL:** `ws://localhost:8000/ws/prices`
- **Protocol:** WebSocket

**Message Format:**
```json
{
  "type": "price_update",
  "updates": [
    {
      "product_id": "t001",
      "platform": "Amazon",
      "old_price": 12.99,
      "new_price": 11.50,
      "direction": "down"
    }
  ],
  "timestamp": "..."
}
```

---

## 📊 System Info

- `GET /health`: Check API status and product count
- `GET /api/categories`: List all categories and item counts
- `GET /api/platforms`: Get stats for all monitored platforms
- `GET /api/stats`: High-level system statistics (total items, avg. savings)
