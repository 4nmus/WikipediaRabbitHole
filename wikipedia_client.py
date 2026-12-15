import requests
from functools import lru_cache

API_URL = "https://en.wikipedia.org/w/api.php"

HEADERS = {
    "User-Agent": (
        "WikipediaRabbitHole/1.0 "
        "(Educational Python project; contact: maximka210@gmail.com)"
    )
}

@lru_cache(maxsize=1000) # Save on API requests
def get_links(title: str) -> list[str]:
    """
    Fetch all Wikipedia articles  from a given article
    """

    links = []
    params = {
        "action": "query",
        "titles": title,
        "prop": "links",
        "plnamespace": 0,
        "pllimit": "max",
        "redirects": 1,
        "format": "json",
        "formatversion": 2
    }

    while True:
        response = requests.get(
            API_URL,
            params=params,
            headers=HEADERS,
            timeout=10
        )

        # response.raise_for_status()
        data = response.json()

        if "error" in data:
            raise RuntimeError(data["error"]["info"])

        pages = data["query"]["pages"]

        for page in pages:
            if "missing" in page or "invalid" in page:
                raise ValueError(f"Article not found: {title}")

            for link in page.get("links", []):
                links.append(link["title"])

        # Check if more links are available
        if "continue" not in data:
            break
        params.update(data["continue"])

    return list(dict.fromkeys(links))