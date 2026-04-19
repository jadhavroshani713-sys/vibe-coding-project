# 🏟️ VenueX — Smart Venue Experience Platform

A full-stack real-time venue assistant that helps attendees navigate large-scale sporting venues, check live wait times, and receive crowd-aware recommendations.

![Dark Mode](https://img.shields.io/badge/theme-dark%20mode-1a1a2e?style=flat-square) ![FastAPI](https://img.shields.io/badge/backend-FastAPI-009688?style=flat-square&logo=fastapi) ![React](https://img.shields.io/badge/frontend-React%2019-61DAFB?style=flat-square&logo=react) ![Cloud Run](https://img.shields.io/badge/deploy-Cloud%20Run-4285F4?style=flat-square&logo=google-cloud)

## 🔗 Live Demo

| Service | URL |
|---------|-----|
| **Frontend** | [venue-frontend-969467688866.us-central1.run.app](https://venue-frontend-969467688866.us-central1.run.app) |
| **Backend API** | [venue-api-969467688866.us-central1.run.app](https://venue-api-969467688866.us-central1.run.app) |

## ✨ Features

- **Real-Time Wait Times** — Live crowd data for restrooms, food stands, and exits
- **Smart Recommendations** — AI-driven alternate routing when areas are crowded
- **Premium Dark Mode UI** — Glassmorphism design with vibrant indigo/violet accents
- **Auto-Sync** — Dashboard refreshes every 30 seconds
- **Accessible** — ARIA-live regions, keyboard navigation, screen-reader friendly

## 🏗️ Tech Stack

| Layer | Technology |
|-------|-----------|
| Frontend | React 19, TypeScript, Vite, Vanilla CSS |
| Backend | Python, FastAPI, Pydantic |
| Deployment | Google Cloud Run, Docker, Nginx |

## 📁 Project Structure

```
vibe-coding-project/
├── backend/
│   ├── main.py              # FastAPI application
│   ├── test_main.py          # API tests
│   ├── requirements.txt      # Python dependencies
│   ├── Dockerfile            # Backend container config
│   └── .dockerignore
├── frontend/
│   ├── src/
│   │   ├── App.tsx           # Main React component
│   │   ├── App.css           # Component styles
│   │   ├── index.css         # Design system & tokens
│   │   └── main.tsx          # Entry point
│   ├── index.html            # HTML template
│   ├── nginx.conf            # Production server config
│   ├── Dockerfile            # Frontend container config
│   ├── package.json
│   └── vite.config.ts
└── README.md
```

## 🚀 Getting Started

### Prerequisites
- Python 3.11+
- Node.js 18+

### Run Locally

**1. Start the Backend:**
```bash
cd backend
python -m venv venv
source venv/bin/activate   # Windows: venv\Scripts\activate
pip install -r requirements.txt
python main.py
```
> Backend runs at http://localhost:8000

**2. Start the Frontend:**
```bash
cd frontend
npm install
npm run dev
```
> Frontend runs at http://localhost:5173

### Deploy to Cloud Run

```bash
# Deploy Backend
cd backend
gcloud run deploy venue-api --source . --project=YOUR_PROJECT_ID --region=us-central1 --allow-unauthenticated

# Deploy Frontend (replace BACKEND_URL with the URL from previous step)
cd frontend
gcloud run deploy venue-frontend --source . --project=YOUR_PROJECT_ID --region=us-central1 --allow-unauthenticated --set-env-vars="VITE_API_URL=BACKEND_URL"
```

## 📡 API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/` | Health check |
| GET | `/api/pois` | Get all Points of Interest with live wait times |

## 📄 License

MIT