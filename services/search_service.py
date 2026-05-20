# services/search_service.py
from typing import List
import requests
from models import SearchResult

SERPER_API_KEY = "5769dc57d9753a1fbdc20c227b3d758209bacec6"


class SearchService:
    """Calls the Serper.dev Google Search API."""

    def __init__(self, api_key: str = SERPER_API_KEY):
        self._api_key = api_key
        self._url = "https://google.serper.dev/search"

    def search(self, query: str) -> List[SearchResult]:
        headers = {
            "X-API-KEY": self._api_key,
            "Content-Type": "application/json",
        }
        try:
            response = requests.post(self._url, json={"q": query}, headers=headers)
            response.raise_for_status()
            data = response.json()
            results = []
            for item in data.get("organic", []):
                results.append(SearchResult(
                    title=item.get("title", ""),
                    snippet=item.get("snippet", ""),
                    url=item.get("link", ""),
                ))
            return results or [SearchResult("No results found", "", "")]
        except Exception as e:
            return [SearchResult("Error retrieving results", str(e), "")]
