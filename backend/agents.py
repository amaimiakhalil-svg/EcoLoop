import json
import os
# from openai import OpenAI

# client = OpenAI(api_key=os.environ.get("OPENAI_API_KEY"))

def analyze_waste_image(image_url: str, description: str = ""):
    """
    Simulates AI analysis of a waste image.
    In production, this would call GPT-4o-Vision or similar.
    """
    # Mock response with basic keyword detection for demo purposes
    desc_lower = description.lower()
    
    if "glass" in desc_lower:
        return {
            "is_recyclable": True,
            "material": "Glass (Mixed)",
            "category": "Recyclable",
            "recycling_complexity": "Medium",
            "disposal_cost_savings": "15%",
            "hazard_level": "Low",
            "is_magnetic": False,
            "co2_offset": 0.5,
            "circular_score": 8,
            "upcycling_suggestion": "Glass wool insulation or new containers.",
            "market_demand": "Medium",
            "dominant_material": "Silica Sand",
            "recycling_steps": "1. Crushing to cullet. 2. Optical sorting by color. 3. High-temp melting (1500C). 4. Re-molding.",
            "estimated_value_per_kg": 0.10
        }
    elif "aluminum" in desc_lower or "metal" in desc_lower:
        is_magnetic = "iron" in desc_lower or "steel" in desc_lower
        return {
            "is_recyclable": True,
            "material": "Metal / Scrap",
            "category": "Recyclable",
            "recycling_complexity": "Low",
            "disposal_cost_savings": "35%",
            "hazard_level": "None",
            "is_magnetic": is_magnetic,
            "co2_offset": 9.1,
            "circular_score": 10,
            "upcycling_suggestion": "Car parts or aerospace components.",
            "market_demand": "High",
            "dominant_material": "Aluminum / Steel Alloy",
            "recycling_steps": "1. Shredding. 2. Magnetic separation. 3. Melting in furnace. 4. Casting into ingots.",
            "estimated_value_per_kg": 1.25
        }
    elif "paper" in desc_lower or "cardboard" in desc_lower:
        return {
            "is_recyclable": True,
            "material": "Paper / Cardboard",
            "category": "Recyclable",
            "recycling_complexity": "Very Low",
            "disposal_cost_savings": "12%",
            "hazard_level": "None",
            "is_magnetic": False,
            "co2_offset": 1.3,
            "circular_score": 7,
            "upcycling_suggestion": "Packaging filler or newsprint.",
            "market_demand": "High",
            "dominant_material": "Cellulose Fiber",
            "recycling_steps": "1. Pulping with water. 2. De-inking. 3. Screening. 4. Drying & Rolling.",
            "estimated_value_per_kg": 0.15
        }
    elif "battery" in desc_lower:
         return {
            "is_recyclable": True,
            "material": "Lithium/Lead Batteries",
            "category": "Hazardous",
            "recycling_complexity": "High",
            "disposal_cost_savings": "45%",
            "hazard_level": "High",
            "is_magnetic": False,
            "co2_offset": 3.2,
            "circular_score": 9,
            "upcycling_suggestion": "Refurbished energy storage cells.",
            "market_demand": "Very High",
            "dominant_material": "Lithium / Cobalt",
            "recycling_steps": "1. Discharge. 2. Shredding in inert gas. 3. Hydro-metallurgical recovery. 4. Refinement.",
            "estimated_value_per_kg": 5.00
        }
        
    # Default fallback
    return {
        "is_recyclable": True,
        "material": "Mixed Plastic (PET/HDPE)",
        "category": "Recyclable",
        "recycling_complexity": "Medium",
        "disposal_cost_savings": "18%",
        "hazard_level": "None",
        "is_magnetic": False,
        "co2_offset": 2.1,
        "circular_score": 6,
        "upcycling_suggestion": "Textile fibers or plastic lumber.",
        "market_demand": "Medium",
        "dominant_material": "Polyethylene (PE)",
        "recycling_steps": "1. Sorting by resin code. 2. Shredding & Washing. 3. Extrusion. 4. Pelletization.",
        "estimated_value_per_kg": 0.55
    }

def match_client_needs(client_requirements: str, listings: list):
    """
    Simulates advanced AI matching of client needs to listings.
    Uses a weighted scoring system based on keywords, material category, and circular potential.
    """
    matches = []
    req_lower = client_requirements.lower()
    
    # Simple keyword groups
    keywords = {
        "metal": ["aluminum", "steel", "iron", "copper", "brass", "scrap", "metal"],
        "plastic": ["pet", "plastic", "hdpe", "polymer", "flake", "bottle"],
        "battery": ["battery", "lithium", "lead", "cell", "cobalt"],
        "paper": ["paper", "cardboard", "cellulose", "pulp"],
        "high_purity": ["purity", "high", "clean", "sorted", "90%", "95%", "98%"]
    }
    
    for l in listings:
        base_score = 0.2
        multiplier = 1.0
        match_reasons = []
        
        # 1. Direct Keyword Match
        title_desc = (l.title + " " + (l.description or "")).lower()
        match_count = sum(1 for word in req_lower.split() if word in title_desc)
        if match_count > 0:
            base_score += 0.3
            match_reasons.append(f"Found {match_count} matching keywords in listing.")

        # 2. Material Type Alignment
        if l.material_type.lower() in req_lower:
            base_score += 0.2
            match_reasons.append(f"Direct material type match: {l.material_type}")

        # 3. Category weighting
        if l.material_category == "Recyclable" and "recycle" in req_lower:
            base_score += 0.1
            match_reasons.append("Aligned with your sustainability focus.")

        # 4. Circular Value (Premium Factor)
        if l.circular_score >= 8:
            base_score += 0.1
            match_reasons.append(f"High-value circular material (Score: {l.circular_score}/10)")

        # 5. Demand boost
        if l.market_demand == "High" or l.market_demand == "Very High":
            base_score += 0.05
            match_reasons.append("High market demand item.")

        final_score = min(base_score, 0.99)
        
        # Add some slight randomness to simulate "AI Nuance"
        import random
        final_score += (random.random() * 0.05) if final_score > 0.4 else 0
        
        reasoning = " | ".join(match_reasons) if match_reasons else "Matching based on general industry alignment."
        
        matches.append({
            "listing_id": l.id,
            "match_score": round(min(final_score, 1.0), 2),
            "reasoning": reasoning
        })
    
    # Sort by score and take top 10
    matches.sort(key=lambda x: x["match_score"], reverse=True)
    return matches[:10]
