import requests

def search_medicine(medicine_name: str):
    """Search OpenFDA database for medicine information"""
    
    url = f"https://api.fda.gov/drug/label.json?search=openfda.brand_name:{medicine_name}&limit=1"
    
    try:
        response = requests.get(url)
        data = response.json()
        
        if "results" in data:
            result = data["results"][0]
            return {
                "name": medicine_name,
                "purpose": result.get("purpose", ["Not found"]),
                "dosage": result.get("dosage_and_administration", ["Not found"]),
                "side_effects": result.get("adverse_reactions", ["Not found"]),
                "warnings": result.get("warnings", ["Not found"]),
            }
        else:
            return {"error": f"Medicine '{medicine_name}' not found in FDA database"}
            
    except Exception as e:
        return {"error": f"Something went wrong: {str(e)}"}