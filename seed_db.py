import sqlite3
import datetime
import os
import random

# Database file
db_path = "sql_app.db"

def seed():
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()

    # Drop existing tables to ensure clean state without deleting file
    print(f"Cleaning existing data from {db_path}...")
    cursor.execute("DROP TABLE IF EXISTS listings")
    cursor.execute("""
    CREATE TABLE listings (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        title TEXT,
        description TEXT,
        material_type TEXT,
        weight_kg REAL,
        purity_percentage INTEGER,
        price_per_kg REAL,
        image_url TEXT,
        company_name TEXT,
        owner_id INTEGER,
        created_at TIMESTAMP,
        is_recyclable BOOLEAN,
        material_category TEXT,
        recycling_complexity TEXT,
        disposal_cost_savings TEXT,
        is_magnetic BOOLEAN,
        co2_offset REAL,
        hazard_level TEXT,
        circular_score INTEGER,
        upcycling_suggestion TEXT,
        market_demand TEXT,
        dominant_material TEXT,
        recycling_steps TEXT,
        ai_analysis_json TEXT
    )
    """)

    now = datetime.datetime.utcnow()

    sectors = [
        # Sector, Material Types, Companies, Purity Range, Weight Range
        ("Metals", ["Aluminum Scrap", "Steel Beams", "Copper Wiring", "Brass Fittings", "Iron Shavings", "Titanium Offcuts", "Magnesium Castings"], ["HeavyMetal Inc", "PureSteel", "ScrapKing", "FoundryConnect", "AlloyEdge"], (90, 99), (500, 5000)),
        ("Plastics (Polymers)", ["PET Flakes", "HDPE Pellets", "PVC Pipe Offcuts", "LDPE Film", "Polypropylene Crates", "Polystyrene Foam", "ABS Plastic Scraps"], ["EcoPlast", "PolyCycle", "ResinLabs", "GreenFiber", "MeltTech"], (85, 98), (200, 2500)),
        ("Wood & Timber", ["Pine Pallets", "Hardwood Offcuts", "Sawdust Bundles", "Plywood Scraps", "Cedar Shavings", "Reclaimed Oak"], ["TimberLoop", "WoodRenew", "ForestFiber", "LumberCycle"], (70, 95), (500, 4000)),
        ("Electronics", ["PCB Boards", "Lithium Batteries", "Telecom Wiring", "Server Chassis", "Display Panels", "Silicon Wafers", "Lead-Acid Batteries"], ["CircuitRecover", "BatteryLoop", "TechWaste", "E-Miner", "NanoCycle"], (60, 95), (50, 500)),
        ("Textiles", ["Cotton Mill Scraps", "Polyester Rolls", "Industrial Felt", "Synthetic Yarn", "Denim Offcuts", "Nylon Mesh", "Silk Slub"], ["FiberFix", "ThreadLoop", "TextileRevive", "EcoYarn", "FabricLoop"], (80, 100), (100, 1000)),
        ("Construction", ["Glass Cullet", "Concrete Aggregate", "Sheetrock", "Asphalt Shingles", "Brick Rubble", "Rebar Offcuts"], ["BuildBack", "GlassReturn", "SiteCycle", "HardRock", "FoundationFix"], (70, 99), (1000, 10000)),
        ("Paper & Packaging", ["Corrugated Cardboard", "Mixed Paper", "Office Pulp", "TetraPak Scraps", "Newsprint Bundles", "Kraft Paper Rolls"], ["PaperPath", "PulpCycle", "BoxReturn", "FiberHub"], (85, 99), (500, 3000)),
        ("Chemicals & Bio", ["Used Cooking Oil", "Organic Compost", "Bio-Plastic Pellets", "Glycerin Waste", "Solvent Residue", "Sludge Cake"], ["BioFuel Hub", "ChemRecover", "EcoLabs", "GreenOil"], (80, 95), (200, 1500))
    ]

    listings_to_seed = []
    
    for sector, mat_types, companies, purity_range, weight_range in sectors:
        for i in range(20): # 20 items per sector = 160 total items
            mat = random.choice(mat_types)
            comp = random.choice(companies)
            purity = random.randint(*purity_range)
            weight = random.randint(*weight_range)
            score = random.randint(6, 10)
            demand = random.choice(["High", "Medium", "Very High"])
            
            # Simple recycling steps generation
            steps = f"1. Collection from {comp}. 2. Initial sorting for {purity}% purity. 3. Physical processing into raw form. 4. Quality validation."
            
            listings_to_seed.append((
                f"{mat} - Batch #{random.randint(100, 999)}",
                f"Premium {mat} sourced from {sector} industrial processes. Highly consistent quality at {purity}% purity.",
                mat, comp, float(weight), purity, 1.0, # price per kg
                1, # owner_id (demo user)
                True, "Recyclable", random.choice(["Low", "Medium"]), "20%", # savings
                "iron" in mat.lower(), round(random.uniform(0.5, 5.0), 1), # co2
                "Low", score, f"Reprocess into {mat} base or similar industry goods.",
                demand, f"{mat.split()[0]} Component", steps, now
            ))

    query = """
    INSERT INTO listings (
        title, description, material_type, company_name, weight_kg, purity_percentage, 
        price_per_kg, owner_id, is_recyclable, material_category, recycling_complexity, 
        disposal_cost_savings, is_magnetic, co2_offset, hazard_level, 
        circular_score, upcycling_suggestion, market_demand,
        dominant_material, recycling_steps, created_at
    ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    """

    for item in listings_to_seed:
        cursor.execute(query, item)

    conn.commit()
    conn.close()
    print(f"Database seeded with {len(listings_to_seed)} diverse industrial waste listings!")

if __name__ == "__main__":
    seed()
