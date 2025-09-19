import os
from exa_py import Exa
from dotenv import load_dotenv
from datetime import datetime

# Load API key from .env
load_dotenv()
EXA_API_KEY = os.getenv("EXA_API_KEY")

# Initialize Exa client
exa = Exa(api_key=EXA_API_KEY)

def exa_search(query, num_results=5):
    """
    Search using Exa API (real results).
    """
    try:
        result = exa.search_and_contents(
            query,
            text=True,
            type="auto",
            num_results=num_results
        )
    except Exception as e:
        print("Error calling Exa API:", e)
        return []

    results = []
    for r in result.results:
        results.append({
            "title": r.title or "No Title",
            "url": r.url or "#",
            "snippet": (r.text[:200] + "...") if r.text else "No description available",
            "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        })
    return results
