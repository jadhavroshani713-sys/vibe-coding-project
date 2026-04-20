import os
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from dotenv import load_dotenv
import google.generativeai as genai

load_dotenv()

# Configure Gemini
GENAI_API_KEY = os.getenv("GOOGLE_API_KEY")
if GENAI_API_KEY:
    genai.configure(api_key=GENAI_API_KEY)
else:
    print("WARNING: GOOGLE_API_KEY not found in environment. Chat features will be disabled.")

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

class ChatRequest(BaseModel):
    message: str

def get_mock_pois():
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

@app.get("/")
def read_root():
    return {"message": "Welcome to the VenueX API. Live event systems are operational."}

@app.get("/api/pois", response_model=list[POIStatus])
def get_poi_statuses():
    """
    Mock endpoint returning live wait times for Points of Interest.
    """
    return get_mock_pois()

@app.post("/api/chat")
async def chat_with_assistant(request: ChatRequest):
    """
    FastAPI endpoint to chat with Gemini. 
    It injects live POI data into the system prompt.
    """
    if not GENAI_API_KEY:
        raise HTTPException(status_code=500, detail="Gemini API Key is not configured on the server.")

    try:
        # Fetch current POI data to give context to Gemini
        poi_data = get_mock_pois()
        
        # Build a context-aware system prompt
        system_instruction = f"""
        You are 'VenueX Assistant', a helpful and professional stadium expert.
        Your goal is to help fans have the best experience by navigating the venue efficiently.
        
        CURRENT VENUE STATUS:
        {poi_data}
        
        INSTRUCTIONS:
        - Use the live status data above to give specific advice (e.g., 'Go to Section 124 for food, it only has a 3-minute wait').
        - Be concise, friendly, and helpful.
        - If someone asks something unrelated to the venue, politely bring them back to stadium logistics.
        """

        model = genai.GenerativeModel(
            model_name="gemini-flash-latest",
            system_instruction=system_instruction
        )

        response = model.generate_content(request.message)
        return {"response": response.text}

    except Exception as e:
        print(f"Error in chat endpoint: {e}")
        # Return a more helpful error message to the frontend
        error_msg = str(e)
        if "429" in error_msg:
            error_msg = "AI Assistant quota exceeded. Please try again in a moment."
        elif "404" in error_msg:
            error_msg = "AI model not found. Checked gemini-1.5-flash."
        
        raise HTTPException(status_code=500, detail=error_msg)

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
