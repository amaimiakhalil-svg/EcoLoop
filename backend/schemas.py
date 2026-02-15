from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime

class UserBase(BaseModel):
    email: str
    role: str # 'company' or 'client'

class UserCreate(UserBase):
    password: str
    company_name: str
    location: str

class User(UserBase):
    id: int
    company_name: str
    location: str
    
    class Config:
        from_attributes = True

class ListingBase(BaseModel):
    title: str
    description: str
    
class ListingCreate(ListingBase):
    company_name: str
    material_type: str
    material_category: str
    is_recyclable: bool
    weight_kg: float
    recycling_complexity: str
    is_magnetic: Optional[bool] = False
    co2_offset: Optional[float] = 0.0
    hazard_level: Optional[str] = "Low"
    disposal_cost_savings: Optional[str] = "0%"
    circular_score: Optional[int] = 5
    upcycling_suggestion: Optional[str] = ""
    market_demand: Optional[str] = "Medium"
    dominant_material: Optional[str] = ""
    recycling_steps: Optional[str] = ""

class Listing(ListingBase):
    id: int
    owner_id: int
    company_name: Optional[str] = None
    material_type: Optional[str] = None
    weight_kg: Optional[float] = None
    purity_percentage: Optional[int] = None
    is_recyclable: Optional[bool] = None
    material_category: Optional[str] = None
    recycling_complexity: Optional[str] = None
    disposal_cost_savings: Optional[str] = None
    is_magnetic: Optional[bool] = None
    co2_offset: Optional[float] = None
    hazard_level: Optional[str] = None
    circular_score: Optional[int] = None
    upcycling_suggestion: Optional[str] = None
    market_demand: Optional[str] = None
    dominant_material: Optional[str] = None
    recycling_steps: Optional[str] = None
    ai_analysis_json: Optional[str] = None
    image_url: Optional[str] = None
    created_at: datetime
    
    class Config:
        from_attributes = True


class MatchRequest(BaseModel):
    query: str

class MatchBase(BaseModel):
    listing_id: int
    match_score: float
    reasoning: str
    
class MatchCreate(MatchBase):
    pass

class Match(MatchBase):
    id: int
    client_id: int
    status: str
    listing: Optional[Listing] = None

    class Config:
        from_attributes = True

    class Config:
        from_attributes = True
