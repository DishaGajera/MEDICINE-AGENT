from duckduckgo_search import DDGS

def search_web(query: str):
    """Search web for additional medicine information"""
    
    try:
        with DDGS() as ddgs:
            results = [r for r in ddgs.text(query, max_results=3)]
            
        if results:
            formatted = []
            for r in results:
                formatted.append({
                    "title": r.get("title", ""),
                    "snippet": r.get("body", ""),
                    "link": r.get("href", "")
                })
            return formatted
        else:
            return [{"error": "No results found"}]
            
    except Exception as e:
        return [{"error": f"Search failed: {str(e)}"}]