import os
import re
import requests

PEXELS_API_KEY = os.getenv("PEXELS_API_KEY", "DruQ6XCOD9A7tmSkLBjpeRkpo3HkTdohEp8r6N3bvseTQu68uyEqMyix")

_cache = {}

def search_image(keyword: str) -> str:
    keyword = keyword.strip()
    if keyword in _cache:
        return _cache[keyword]
    try:
        response = requests.get(
            "https://api.pexels.com/v1/search",
            headers={"Authorization": PEXELS_API_KEY},
            params={"query": keyword, "per_page": 1},
            timeout=5,
        )
        data = response.json()
        url = data["photos"][0]["src"]["large"]
    except Exception as e:
        print("IMAGE SEARCH FAILED:", keyword, e)
        url = f"https://picsum.photos/seed/{keyword}/800/600"
    _cache[keyword] = url
    return url


def replace_images_with_real(html: str, domain_image_hint: str = "") -> str:
    pattern = r"https://loremflickr\.com/\d+/\d+/([a-zA-Z0-9,\-]+)(?:/all)?"
    generic_keywords = {
        "office", "team", "laptop", "workspace", "meeting", "business",
        "technology", "computer", "abstract", "startup", "saas",
    }

    def replacer(match):
        keywords = match.group(1).split(",")
        keyword = keywords[0]
        if domain_image_hint and keyword.lower() in generic_keywords:
            keyword = domain_image_hint
        return search_image(keyword)

    return re.sub(pattern, replacer, html)
