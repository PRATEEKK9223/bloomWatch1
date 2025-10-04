from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel
from typing import List, Optional
import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import os

from .services.bloom_detector import BloomDetector
from .services.data_processor import DataProcessor

app = FastAPI(
    title="BloomWatch API",
    description="Real-time bloom detection using satellite data",
    version="1.0.0"
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # For development
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize services
bloom_detector = BloomDetector()
data_processor = DataProcessor()

# Pydantic models
class SiteData(BaseModel):
    id: str
    name: str
    lat: float
    lng: float
    ndvi_data: List[float]
    dates: List[str]
    bloom_status: str
    confidence: float
    bloom_start: Optional[str] = None

class BloomDetectionRequest(BaseModel):
    site_id: str
    start_date: str
    end_date: str

# Mock data for demonstration
MOCK_SITES = {
    "site1": {
        "name": "California Central Valley",
        "lat": 36.7783,
        "lng": -119.4179,
        "region": "agriculture"
    },
    "site2": {
        "name": "Washington DC Cherry Blossoms",
        "lat": 38.8895,
        "lng": -77.0353,
        "region": "urban"
    },
    "site3": {
        "name": "Netherlands Tulip Fields",
        "lat": 52.1326,
        "lng": 5.2913,
        "region": "agriculture"
    }
}

@app.get("/")
async def root():
    return {"message": "BloomWatch API", "status": "running"}

@app.get("/sites")
async def get_sites():
    """Get all monitored sites"""
    sites = []
    for site_id, site_data in MOCK_SITES.items():
        # Generate mock NDVI data
        dates, ndvi_data = data_processor.generate_mock_ndvi_data()
        bloom_result = bloom_detector.detect_bloom(ndvi_data, dates)
        
        sites.append({
            "id": site_id,
            "name": site_data["name"],
            "lat": site_data["lat"],
            "lng": site_data["lng"],
            "bloom_status": bloom_result["status"],
            "confidence": bloom_result["confidence"],
            "bloom_start": bloom_result.get("bloom_start"),
            "region": site_data["region"]
        })
    
    return sites

@app.get("/site/{site_id}")
async def get_site_data(site_id: str):
    """Get detailed data for a specific site"""
    if site_id not in MOCK_SITES:
        raise HTTPException(status_code=404, detail="Site not found")
    
    site_data = MOCK_SITES[site_id]
    dates, ndvi_data = data_processor.generate_mock_ndvi_data()
    bloom_result = bloom_detector.detect_bloom(ndvi_data, dates)
    
    return {
        "id": site_id,
        "name": site_data["name"],
        "lat": site_data["lat"],
        "lng": site_data["lng"],
        "dates": dates,
        "ndvi_data": ndvi_data,
        "bloom_status": bloom_result["status"],
        "confidence": bloom_result["confidence"],
        "bloom_start": bloom_result.get("bloom_start"),
        "bloom_events": bloom_result.get("bloom_events", [])
    }

@app.post("/detect-bloom")
async def detect_bloom(request: BloomDetectionRequest):
    """Detect bloom for a specific site and date range"""
    try:
        # In a real implementation, this would fetch actual satellite data
        dates, ndvi_data = data_processor.generate_mock_ndvi_data()
        result = bloom_detector.detect_bloom(ndvi_data, dates)
        
        return {
            "site_id": request.site_id,
            "detection_result": result,
            "message": "Bloom detection completed successfully"
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/health")
async def health_check():
    return {"status": "healthy", "timestamp": datetime.now().isoformat()}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000) 