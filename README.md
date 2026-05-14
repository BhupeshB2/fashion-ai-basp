# ✦ FashionNexus AI — BASP

![FashionNexus AI Banner](file:///C:/Users/bhupe/.gemini/antigravity/brain/6a192dcf-9fcf-4620-beea-d8cf2b3675f0/fashion_nexus_banner_1778799324097.png)

> **Best Available Shopping Price** — AI-powered fashion price intelligence across 15+ platforms.

[![Python](https://img.shields.io/badge/Python-3.11-3776AB?style=flat&logo=python&logoColor=white)](https://python.org)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.110-009688?style=flat&logo=fastapi&logoColor=white)](https://fastapi.tiangolo.com)
[![React](https://img.shields.io/badge/React-18.2-61DAFB?style=flat&logo=react&logoColor=black)](https://react.dev)
[![Docker](https://img.shields.io/badge/Docker-Ready-2496ED?style=flat&logo=docker&logoColor=white)](https://www.docker.com/)

FashionNexus AI is a real-time price intelligence engine that scans 15+ global fashion retailers (Amazon, ASOS, Zara, StockX, etc.) to ensure you find the absolute lowest price for any garment. Built with a stunning "Style Nebula" UI and powered by a custom AI recommendation engine.

---

## ✨ Key Features

- 🔍 **Live BASP Engine** — Real-time price comparison with one-click direct shop links.
- ✦ **AI Style Advisor** — Contextual styling tips and color matching based on skin tone analysis.
- 🧬 **Style DNA** — Analyze your shopping intent to discover your unique fashion persona.
- 🔥 **Price Volatility Tracking** — Visual indicators and real-time updates when prices drop.
- 🌌 **Immersive Experience** — Fluid glassmorphism UI with animated nebula backgrounds and starfields.

---

## 🛠️ Project Structure

```bash
fashion-ai-basp/
├── backend/
│   ├── main.py              # FastAPI app with AI logic & WebSockets
│   ├── Dockerfile           # Production-ready backend image
│   ├── requirements.txt     # Dependency list
│   └── data/
│       └── products.json    # Extensive product & multi-platform data
├── frontend/
│   └── index.html           # Immersive React SPA (Self-contained)
├── docs/
│   ├── USER_DOCUMENTATION.md        # Feature guides & screenshots
│   ├── TECHNICAL_DOCUMENTATION.md   # System architecture & logic
│   └── API_DOCUMENTATION.md         # Full REST & WebSocket reference
├── docker-compose.yml       # One-click multi-service orchestration
└── README.md
```

---

## 🚀 Getting Started

### Option 1: Docker (Recommended)
Launch the entire stack (Backend + Frontend) with a single command:
```bash
docker compose up --build
```
- **App:** `http://localhost:3000`
- **API:** `http://localhost:8000`

### Option 2: Manual Setup

**1. Start the Backend:**
```bash
cd backend
python -m venv venv
source venv/bin/activate  # venv\Scripts\activate on Windows
pip install -r requirements.txt
python main.py
```

**2. Start the Frontend:**
Simply open `frontend/index.html` in any modern browser.

---

## 🧠 Documentation

Explore our detailed documentation for more info:
- 📖 [**User Guide**](file:///d:/RSIT%20Project/fashion-ai-basp/docs/USER_DOCUMENTATION.md) — How to use the AI Advisor and BASP Engine.
- ⚙️ [**Technical Specs**](file:///d:/RSIT%20Project/fashion-ai-basp/docs/TECHNICAL_DOCUMENTATION.md) — Deep dive into the scoring algorithms and architecture.
- 🔌 [**API Reference**](file:///d:/RSIT%20Project/fashion-ai-basp/docs/API_DOCUMENTATION.md) — Endpoint details for developers.

---

## 👤 Author

**Bhupesh Bandi** — Data Scientist & ML Engineer
- **GitHub:** [@BhupeshB2](https://github.com/BhupeshB2)
- **Email:** bhupesh9221@gmail.com

---

*Built with ❤️ for the future of fashion. Because price should never be a barrier to style.*
