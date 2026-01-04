import requests

class APIClient:
    BASE_URL = "https://fakestoreapi.com"  # Using a sample API

    def get_products(self):
        response = requests.get(f"{self.BASE_URL}/products")
        response.raise_for_status()
        return response.json()

    def get_single_product(self, product_id):
        response = requests.get(f"{self.BASE_URL}/products/{product_id}")
        response.raise_for_status()
        return response.json()
