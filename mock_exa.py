import random
from datetime import datetime

def mock_search(query, num_results=5):
    """Return mock search results for demo purposes."""
    sample_titles = [
        "Breaking News in AI",
        "Latest Trends in Technology",
        "Generative AI in Healthcare",
        "Safety Concerns in AI Systems",
        "Future of Machine Learning",
        "New Research in Deep Learning",
        "Impact of AI on Jobs"
    ]
    sample_snippets = [
        "This article explores recent developments in the field.",
        "A breakthrough discovery has been made in AI research.",
        "Experts warn about the risks of unregulated AI growth.",
        "Companies are rapidly adopting generative AI models.",
        "Innovations in AI safety are emerging globally."
    ]

    results = []
    for _ in range(num_results):
        results.append({
            "title": random.choice(sample_titles),
            "url": f"https://example.com/{random.randint(1000,9999)}",
            "snippet": random.choice(sample_snippets),
            "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        })
    return results
