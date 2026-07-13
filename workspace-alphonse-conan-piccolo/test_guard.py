import sys
import re

def validate_url(url):
    if "en.wikipedia.org/wiki/" in url:
        return False
    homepage_pattern = re.compile(r"^https?://[^/]+/?$")
    if homepage_pattern.match(url.strip()):
        return False
    
    # Re-evaluating the category check. The prompt says:
    # "Reject section/category pages (domain.com/technology/, domain.com/business/, etc.)"
    # "Accept only direct article URLs with date paths (e.g. /2026/04/30/slug) or article slugs"
    
    # If the path is JUST one of the category patterns, reject it.
    # If it's a longer path like /world/article-title, it's an article.
    
    category_patterns = [
        "technology", "business", "science", "health", 
        "sports", "climate", "education", "world",
        "politics", "nyregion", "section"
    ]
    
    path_match = re.search(r"https?://[^/]+(/[^/?#]*)", url)
    if path_match:
        path = path_match.group(1).strip("/")
        # If the path is exactly a category, reject.
        if path.lower() in category_patterns:
            return False
        
        # If the path starts with a category but has more content, it might be an article.
        # E.g., /world/article-name is OK.
        # E.g., /world/ is NOT OK.
        
    return True

urls = [
    "https://www.nytimes.com/live/2026/07/11/world/iran-war-us-trump",
    "https://www.npr.org/2026/07/11/g-s1-133212/us-iran-vessel-attack-strait-hormuz",
    "https://www.livemint.com/news/world/total-world-latest-news-on-july-12-2026-live-updates-11783815710833.html"
]

for u in urls:
    print(f"{u}: {validate_url(u)}")
