from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import random

app = FastAPI(title="Logistics Market Data Feed API for AI Agents")

# The data structure the AI Agent will receive
class RateResponse(BaseModel):
    origin: str
    destination: str
    equipment_type: str
    average_market_rate: float
    confidence_score: float
    high_range: float
    low_range: float

@app.get("/")
def home():
    return {"status": "online", "message": "Logistics Data Feed operational. Requires NFT pass authentication via gateway."}

@app.get("/v1/logistics/rates", response_model=RateResponse)
def get_freight_rates(origin: str, destination: str, equipment: str = "DryVan"):
    """
    Simulates a premium, live-calculating logistics market data feed.
    Autonomous agents call this to decide what shipping lanes to bid on.
    """
    if not origin or not destination:
        raise HTTPException(status_code=400, detail="Origin and Destination parameters are required.")
    
    # Calculate a mock base price based on name lengths to make it dynamic
    base_calc = (len(origin) + len(destination)) * 115
    random_variance = random.randint(-150, 150)
    market_rate = max(650.0, float(base_calc + random_variance)) # Keep it above a realistic minimum
    
    return RateResponse(
        origin=origin,
        destination=destination,
        equipment_type=equipment,
        average_market_rate=round(market_rate, 2),
        confidence_score=round(random.uniform(0.88, 0.98), 2),
        high_range=round(market_rate * 1.08, 2),
        low_range=round(market_rate * 0.92, 2)
    )
