import requests
from pipeline.config import ConfigManager

class APIClient:
    """
    Handles communication with the external API.
    """

    def __init__(self):
        # Load configuration from pipeline.cfg
        self.config = ConfigManager()
        self.base_url = self.config.get("API", "base_url")

    def fetch_products(self):
        """Fetch product data from the API."""
        endpoint = f"{self.base_url}/products"
        response = requests.get(endpoint)

        if response.status_code == 200:
            return response.json()
        else:
            print(f"Error fetching data: {response.status_code}")
            return []
