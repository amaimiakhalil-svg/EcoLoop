import requests
import json
import time

BASE_URL = "http://localhost:8000"

def print_header(text):
    print(f"\n{'='*50}")
    print(f" {text}")
    print(f"{'='*50}")

def demo_ai_analysis():
    print_header("DEMO: AI Waste Analysis")
    
    scenarios = [
        {
            "title": "Broken Windows",
            "description": "A pile of broken glass from a construction site.",
            "expected": "Glass"
        },
        {
            "title": "Used Car Batteries",
            "description": "50 old lead-acid batteries, potential leak.",
            "expected": "Battery/Hazardous"
        },
        {
            "title": "Soda Cans",
            "description": "Large bag of crushed aluminum soda cans.",
            "expected": "Aluminum"
        }
    ]

    for i, scenario in enumerate(scenarios, 1):
        print(f"\n--- Scenario {i}: {scenario['title']} ---")
        print(f"Description: {scenario['description']}")
        print("Sending to AI for analysis...")
        
        try:
            # Simulate creating a listing which triggers analysis
            payload = {
                "title": scenario['title'],
                "description": scenario['description']
            }
            
            response = requests.post(f"{BASE_URL}/listings/", json=payload)
            
            if response.status_code == 200:
                data = response.json()
                print("\n✅ AI Analysis Result:")
                print(f"   Material: {data['material_type']}")
                print(f"   Recyclable: {data['is_recyclable']}")
                print(f"   Purity: {data['purity_percentage']}%")
                
                # Check if it matched expectation roughly
                if "analysis_json" in data:
                     print(f"   Full Analysis: {data['ai_analysis_json']}")
            else:
                print(f"❌ Error: {response.status_code} - {response.text}")
                
        except requests.exceptions.ConnectionError:
            print("❌ Error: Could not connect to backend. Is it running on port 8000?")
            return

        time.sleep(1)

def demo_matching():
    print_header("DEMO: AI Client Matching")
    
    queries = [
        "I need recyclable glass for manufacturing",
        "Looking for lithium batteries to recycle",
        "Any metal scrap available?"
    ]
    
    for i, query in enumerate(queries, 1):
        print(f"\n--- Client Query {i}: \"{query}\" ---")
        print("Searching for matches...")
        
        try:
            payload = {"query": query}
            response = requests.post(f"{BASE_URL}/matches/", json=payload)
            
            if response.status_code == 200:
                matches = response.json()
                print(f"Found {len(matches)} matches.")
                
                for idx, match in enumerate(matches[:3]): # Show top 3
                     print(f"   {idx+1}. Score: {match['match_score']} - {match['reasoning']}")
            else:
                print(f"❌ Error: {response.status_code} - {response.text}")

        except requests.exceptions.ConnectionError:
            print("❌ Error: Could not connect to backend.")
            return
            
        time.sleep(1)

if __name__ == "__main__":
    print("Starting EcoLoop AI Demo...")
    print("Ensure backend is running: `uvicorn backend.main:app --reload`")
    
    try:
        # Check health
        requests.get(BASE_URL)
        demo_ai_analysis()
        demo_matching()
        print("\nDemo Completed!")
    except requests.exceptions.ConnectionError:
         print(f"\n❌ CRITICAL: Cannot connect to {BASE_URL}")
         print("Please start the backend server first!")
