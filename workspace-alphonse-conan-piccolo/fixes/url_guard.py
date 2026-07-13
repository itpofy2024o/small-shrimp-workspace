import sys
import re

def validate_url(url):
    url = url.strip()
    # Reject Wikipedia
    if "en.wikipedia.org/wiki/" in url:
        return False
    
    # Reject homepage URLs (domain only)
    homepage_pattern = re.compile(r'^https?://[^/]+/?$')
    if homepage_pattern.match(url):
        return False
    
    # Reject section/category pages
    # We want to reject URLs that are just the domain + a category path
    category_patterns = [
        'technology', 'business', 'science', 'health', 
        'sports', 'climate', 'education', 'world',
        'politics', 'nyregion', 'section', 'news', 'topics'
    ]
    
    path_match = re.search(r'https?://[^/]+(/[^/?#]*)', url)
    if path_match:
        path = path_match.group(1).rstrip('/')
        clean_path = path.lstrip('/')
        if clean_path.lower() in category_patterns:
            return False

    # If it has a path and is not a known category-only path, it's likely an article
    return True

if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit(0) # Handle empty/no arg gracefully for shell piping
    url_to_test = sys.argv[1]
    if validate_url(url_to_test):
        sys.exit(0) # Valid
    else:
        sys.exit(1) # Invalid
