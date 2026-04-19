from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

app = FastAPI(
    title="VenueX API",
    description="Backend API for Smart Venue Experience Platform",
    version="1.0.0"
)

# Allow CORS for the frontend Vite server
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], # In production, restrict this to the frontend URL
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class POIStatus(BaseModel):
    id: str
    name: str
    type: str # e.g., 'restroom', 'food', 'exit'
    wait_time_mins: int
    status: str # 'clear', 'busy', 'crowded'
    recommendation: str | None = None

@app.get("/")
def read_root():
    return {"message": "Welcome to the VenueX API. Live event systems are operational."}

@app.get("/api/pois", response_model=list[POIStatus])
def get_poi_statuses():
    """
    Mock endpoint returning live wait times for Points of Interest.
    In production, this would read from Redis or Firebase Realtime DB.
    """
    return [
        {
            "id": "rt-north-1",
            "name": "North Restrooms",
            "type": "restroom",
            "wait_time_mins": 12,
            "status": "busy",
        },
        {
            "id": "fd-124",
            "name": "Section 124 Food Stand",
            "type": "food",
            "wait_time_mins": 3,
            "status": "clear",
        },
        {
            "id": "ex-south",
            "name": "South Station Exit",
            "type": "exit",
            "wait_time_mins": 25,
            "status": "crowded",
            "recommendation": "Use East Gate (5 mins wait)"
        }
    ]

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
