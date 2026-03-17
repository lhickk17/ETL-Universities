import requests


class Extract:

    def __init__(self):
        self.base_url = "http://universities.hipolabs.com/search"

    def extract_country(self, country: str) -> list[dict]:
        
        url = f"{self.base_url}?country={country}"
        response = requests.get(url)
        response.raise_for_status()
        universities = response.json()
        return universities
