import httpx
from typing import Optional, Dict

async def geocode_query(query: str) -> Optional[Dict]:
    """Geocode a free-form query using Open‑Meteo Geocoding API (no key)."""
    url = "https://geocoding-api.open-meteo.com/v1/search"
    params = {"name": query, "count": 1}
    async with httpx.AsyncClient(timeout=10) as client:
        r = await client.get(url, params=params)
        r.raise_for_status()
        data = r.json()
    if not data.get("results"):
        return None
    top = data["results"][0]
    return {
        "name": top.get("name") or query,
        "lat": top["latitude"],
        "lon": top["longitude"],
        "country": top.get("country"),
    }
    