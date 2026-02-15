from fastapi import FastAPI, Depends, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from typing import List
from . import models, schemas, database
from .database import engine
import datetime
import os
from dotenv import load_dotenv

load_dotenv()

models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="EcoLoop API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Dependency
def get_db():
    db = database.SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.get("/")
def read_root():
    return {"message": "Welcome to EcoLoop API"}

@app.post("/users/", response_model=schemas.User)
def create_user(user: schemas.UserCreate, db: Session = Depends(get_db)):
    db_user = models.User(
        email=user.email, 
        hashed_password=user.password, # In real app, hash this!
        role=user.role,
        company_name=user.company_name,
        location=user.location
    )
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user

@app.get("/users/", response_model=List[schemas.User])
def read_users(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    users = db.query(models.User).offset(skip).limit(limit).all()
    return users

from . import agents

@app.post("/listings/", response_model=schemas.Listing)
def create_listing(listing: schemas.ListingCreate, db: Session = Depends(get_db)):
    db_listing = models.Listing(
        title=listing.title,
        description=listing.description,
        company_name=listing.company_name,
        material_type=listing.material_type,
        material_category=listing.material_category,
        is_recyclable=listing.is_recyclable,
        weight_kg=listing.weight_kg,
        recycling_complexity=listing.recycling_complexity,
        is_magnetic=listing.is_magnetic,
        co2_offset=listing.co2_offset,
        hazard_level=listing.hazard_level,
        disposal_cost_savings=listing.disposal_cost_savings,
        circular_score=listing.circular_score,
        upcycling_suggestion=listing.upcycling_suggestion,
        market_demand=listing.market_demand,
        dominant_material=listing.dominant_material,
        recycling_steps=listing.recycling_steps,
        owner_id=1, # Hardcoded for demo
        created_at=datetime.datetime.utcnow()
    )
    db.add(db_listing)
    db.commit()
    db.refresh(db_listing)
    return db_listing

@app.get("/listings/", response_model=List[schemas.Listing])
def read_listings(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    listings = db.query(models.Listing).offset(skip).limit(limit).all()
    return listings

@app.post("/analyze/")
def analyze_waste(match_request: schemas.MatchRequest): # Reusing MatchRequest as it has a 'query' field we can use for description
    # Mock image URL
    image_to_analyze = "https://example.com/waste.jpg"
    analysis_result = agents.analyze_waste_image(image_to_analyze, match_request.query)
    return analysis_result

@app.post("/matches/", response_model=List[schemas.Match])
def find_matches(match_request: schemas.MatchRequest, db: Session = Depends(get_db)):
    # Receive client requirements from the request
    client_requirements = match_request.query
    
    all_listings = db.query(models.Listing).all()
    
    matched_results = agents.match_client_needs(client_requirements, all_listings)
    
    # Save matches to DB (optional, but good for record keeping)
    db_matches = []
    for m in matched_results:
        # Check if match already exists to avoid duplicates (idempotency check simulation)
        # In real app, we would query DB here
        
        db_match = models.Match(
            client_id=1, # Hardcoded for demo
            listing_id=m["listing_id"],
            match_score=m["match_score"],
            reasoning=m["reasoning"],
            status="pending"
        )
        db.add(db_match)
        db_matches.append(db_match)
    
    db.commit()
    
    # Refresh to load relationships (specifically listing)
    for db_match in db_matches:
        db.refresh(db_match)
    
    return db_matches
