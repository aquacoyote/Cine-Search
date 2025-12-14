import requests


def get_providers(movie_name):
    url = "https://apis.justwatch.com/content/titles/en_IN/popular"

    payload = {
        "query": movie_name,
        "page_size": 1,
        "page": 1
    }

    headers = {
        "Content-Type": "application/json",
        "User-Agent": "Mozilla/5.0"
    }

    try:
        response = requests.post(url, json=payload, headers=headers, timeout=5)

        # IMPORTANT: check response type
        if response.status_code != 200:
            return []

        data = response.json()

    except (requests.exceptions.RequestException, ValueError):
        # ValueError catches JSONDecodeError
        return []

    provider_map = {
        8: "Netflix",
        9: "Amazon Prime Video",
        122: "Disney+ Hotstar",
        10: "SonyLIV",
        232: "Zee5"
    }

    providers = set()

    try:
        offers = data["items"][0].get("offers", [])
        for offer in offers:
            provider_id = offer.get("provider_id")
            if provider_id in provider_map:
                providers.add(provider_map[provider_id])
    except (KeyError, IndexError, TypeError):
        pass

    return list(providers)
