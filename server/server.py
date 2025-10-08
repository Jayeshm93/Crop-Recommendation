from fastapi import FastAPI, Form
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import util
import uvicorn


# Initialize FastAPI app with versioned API
app = FastAPI(title="Crop Recommendation API", version="1.0")

# Enable CORS for frontend/backend integration
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],   # Change to specific domains in production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Pydantic model for request validation (production-friendly)
class CropRequest(BaseModel):
    nitrogen: float
    phosphorus: float
    potassium: float
    temp: float
    humidity: float
    ph: float
    rainfall: float


@app.post("/api/v1.0/crop_recommend")
async def crop_recommend(data: CropRequest):
    crop = util.crop_recommendation(
        data.nitrogen,
        data.phosphorus,
        data.potassium,
        data.temp,
        data.humidity,
        data.ph,
        data.rainfall,
    )
    return {"crop_recommendation": crop}


if __name__ == "__main__":
    # Run API: uvicorn filename:app --reload
    uvicorn.run(app, host="127.0.0.1", port=8000)

