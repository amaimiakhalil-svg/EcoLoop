from sqlalchemy import Boolean, Column, ForeignKey, Integer, String, Float, DateTime
from sqlalchemy.orm import relationship
from .database import Base
import datetime

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    email = Column(String, unique=True, index=True)
    hashed_password = Column(String)
    role = Column(String)  # "company" or "client"
    company_name = Column(String)
    location = Column(String)

    listings = relationship("Listing", back_populates="owner")
    matches = relationship("Match", back_populates="client")

class Listing(Base):
    __tablename__ = "listings"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, index=True)
    description = Column(String)
    material_type = Column(String)
    weight_kg = Column(Float)
    purity_percentage = Column(Integer)
    price_per_kg = Column(Float)
    image_url = Column(String)
    company_name = Column(String)
    owner_id = Column(Integer, ForeignKey("users.id"))
    created_at = Column(DateTime, default=datetime.datetime.utcnow)

    # AI Analysis Fields
    is_recyclable = Column(Boolean, default=False)
    material_category = Column(String)
    recycling_complexity = Column(String)
    disposal_cost_savings = Column(String)
    is_magnetic = Column(Boolean, default=False)
    co2_offset = Column(Float, default=0.0)
    hazard_level = Column(String)
    purity_percentage = Column(Integer, default=100)
    circular_score = Column(Integer, default=5)
    upcycling_suggestion = Column(String)
    market_demand = Column(String) # "High", "Medium", "Low"
    dominant_material = Column(String)
    recycling_steps = Column(String) # Store as JSON string or multi-line text
    ai_analysis_json = Column(String) # Store full JSON analysis

    owner = relationship("User", back_populates="listings")
    matches = relationship("Match", back_populates="listing")

class Match(Base):
    __tablename__ = "matches"

    id = Column(Integer, primary_key=True, index=True)
    client_id = Column(Integer, ForeignKey("users.id"))
    listing_id = Column(Integer, ForeignKey("listings.id"))
    match_score = Column(Float) # 0 to 1
    reasoning = Column(String)
    status = Column(String, default="pending") # pending, accepted, rejected

    client = relationship("User", back_populates="matches")
    listing = relationship("Listing", back_populates="matches")
