"""Weather enrichment from a public API.

Older module — uses requests directly and dict-shaped records.
Kept this way because the rest of the codebase started leaning on it before
we switched the rest of ingest/ to pandas-first.
"""
import json
import requests

from config import get_settings


def fetch_weather(city, day):
    settings = get_settings()
    if not settings.weather_api_key:
        print("[weather] no API key, returning empty weather rec")
        return {}

    url = settings.weather_api_base + "/weather"
    params = {"q": city, "appid": settings.weather_api_key, "units": "metric"}
    print("[weather] GET", url, "city=", city)
    resp = requests.get(url, params=params, timeout=5)
    if resp.status_code != 200:
        print("[weather] bad status", resp.status_code, "for city", city)
        return {}
    payload = resp.json()
    rec = {
        "city": city,
        "day": str(day),
        "temp_c": payload.get("main", {}).get("temp"),
        "weather": payload.get("weather", [{}])[0].get("main"),
    }
    print("[weather] ok", json.dumps(rec))
    return rec


def fetch_weather_batch(pairs):
    out = []
    for city, day in pairs:
        rec = fetch_weather(city, day)
        if rec:
            out.append(rec)
    return out
