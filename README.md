# ✦ FashionNexus AI — BASP

> **Best Available Shopping Price** — AI-powered fashion price intelligence across 15+ platforms

[![Python](https://img.shields.io/badge/Python-3.10+-3776AB?style=flat&logo=python&logoColor=white)](https://python.org)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.110-009688?style=flat&logo=fastapi&logoColor=white)](https://fastapi.tiangolo.com)
[![React](https://img.shields.io/badge/React-18.2-61DAFB?style=flat&logo=react&logoColor=black)](https://react.dev)
[![License](https://img.shields.io/badge/License-MIT-yellow?style=flat)](LICENSE)

---

## 🚀 What is BASP?

FashionNexus AI scans **15+ fashion platforms** in real-time to find the **Best Available Shopping Price** for any item you search. Never overpay for fashion again.

- 🔍 **AI-powered search** — search by item, brand, color, or style aesthetic
- 💰 **BASP Engine** — instant price comparison across Amazon, ASOS, Zara, H&M, StockX, GOAT, and more
- ✦ **AI Style Advisor** — contextual styling tips for every item
- 🧬 **Style DNA** — your personal style archetype, analyzed by AI
- 🔥 **Trending intelligence** — ML-ranked items by trend velocity
- 🌌 **Style Nebula UI** — a completely unique, immersive fashion interface

---

## 📸 Tech Stack

| Layer | Technology |
|-------|-----------|
| Frontend | React 18 + CSS Animations + Glassmorphism UI |
| Backend | Python FastAPI |
| AI Engine | Custom scoring model + style recommendation logic |
| Data | JSON product store (PostgreSQL roadmap) |
| Deployment | Docker Compose |

---

## ⚡ Quick Start

### 1. Backend

```bash
cd backend
pip install -r requirements.txt
uvicorn main:app --reload --port 8000
```

API docs available at: `http://localhost:8000/docs`

### 2. Frontend

```bash
# Simply open in browser (no build step needed)
open frontend/index.html
```

---

## 🗂️ Project Structure

```
fashion-ai-basp/
├── backend/
│   ├── main.py              # FastAPI app — all routes & AI logic
│   ├── requirements.txt
│   └── data/
│       └── products.json    # Product & multi-platform price data
├── frontend/
│   └── index.html           # React SPA (self-contained, CDN)
├── docs/
│   ├── USER_DOCUMENTATION.md        # For stakeholders & leadership
│   ├── TECHNICAL_DOCUMENTATION.md   # Developer reference
│   └── API_DOCUMENTATION.md         # API endpoint reference
├── docker-compose.yml
└── README.md
```

---

## 🧠 API Endpoints

| Endpoint | Description |
|----------|-------------|
| `GET /api/search?q=...` | Full-text search with filters |
| `GET /api/compare/{id}` | BASP price comparison |
| `GET /api/trending` | Top trending products |
| `GET /api/ai/recommend` | AI style recommendations |
| `GET /api/ai/style-dna` | Personal style profile |
| `GET /docs` | Interactive Swagger UI |

---

## 🗺️ Roadmap

- [x] v1.0 — Core search, BASP engine, AI style tips, Style DNA
- [ ] v1.5 — Live scraping pipeline, price history & alerts
- [ ] v2.0 — LLM AI Stylist (Claude), visual image search, virtual try-on
- [ ] v2.5 — Mobile app (iOS/Android)
- [ ] v3.0 — B2B analytics API

---

## 👤 Author

**Bhupesh Bandi** — Data Scientist & ML Engineer
- GitHub: [@BhupeshB2](https://github.com/BhupeshB2)
- Email: bhupesh9221@gmail.com

---

*Built with ❤️ and Python. Because fashion should be both beautiful and affordable.*
