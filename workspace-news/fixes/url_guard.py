import sys
import re

def validate_url(url):
    # Reject Wikipedia
    if "wikipedia.org/wiki/" in url:
        return False
    
    # Reject homepages (very basic check: if it's just domain.com/)
    pattern_homepage = re.compile(r'^https?://[a-zA-Z0-9.-]+\/?$')
    if pattern_homepage.match(url):
        return False

    # Reject section/category pages (e.g., domain.com/technology/)
    # We look for patterns like /keyword/ at the end of the URL
    section_keywords = ['technology', 'business', 'world', 'politics', 'sports', 'entertainment', 'lifestyle', 'science', 'health', 'finance', 'media', 'culture', 'travel', 'opinion', 'americas', 'middleeast', 'europe', 'asia', 'australia', 'canada']
    for keyword in section_keywords:
        # Matches /keyword/ or /keyword
        if re.search(rf'/{keyword}(/|$)', url):
            # But we must allow it if it's part of a larger path like /world/article-slug
            # So we check if there is anything AFTER the keyword
            match = re.search(rf'/{keyword}(/|$)', url)
            if match:
                # If there is content after the match, it's likely an article
                remaining = url[match.end():]
                if not remaining or remaining == "/":
                    return False

    return True

if __name__ == "__main__":
    if len(sys.argv) > 1:
        url = sys.argv[1]
        if validate_url(url):
            sys.exit(0)
        else:
            sys.exit(1)
