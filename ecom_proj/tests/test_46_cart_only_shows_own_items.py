"""
User story: As a logged in user, I want my cart to contain only the items I added so that I
never see (or pay for) what other shoppers put in theirs.

The test registers "other@fr.com", who adds the item with id 10 to their cart. It then
registers "fr@fr.com" and sends that user's token in the Authorization header
("Token <key>"). This user adds the item with id 9 to their cart, then sends a GET request to
the endpoint named "cart".

The endpoint must respond with a status code of 200 and a cart that holds ONLY the item with
id 9 and a total_price for that one item, in the format of expected_data below.
The Cart Item id is assigned by the database, so the test fills it in.
"""

from django.urls import reverse
from rest_framework.test import APIClient, APITestCase


def register(client, email="fr@fr.com", password="fr"):
    """Registers a user through the API and returns the token from the response."""
    response = client.post(
        reverse("register"),
        data={"email": email, "password": password},
        format="json",
    )
    return response.json()["token"]


def add_to_cart(client, item_id):
    """Adds an item to the logged in user's cart through the API and returns the response."""
    return client.post(reverse("cart_items"), data={"item": item_id}, format="json")

expected_data = {
    "cart_items": [
        {
            "id": None,
            "item": {
                "id": 9,
                "category": "Other",
                "name": "Code Editor Subscription",
                "price": "50.10"
            },
            "quantity": 1
        }
    ],
    "total_price": 50.1
}


class Test_cart_only_shows_own_items(APITestCase):
    fixtures = ["items.json"]

    def test_046_cart_only_shows_own_items(self):
        other_client = APIClient()
        other_token = register(other_client, email="other@fr.com")
        other_client.credentials(HTTP_AUTHORIZATION=f"Token {other_token}")
        add_to_cart(other_client, 10)
        token = register(self.client)
        self.client.credentials(HTTP_AUTHORIZATION=f"Token {token}")
        cart_item_id = add_to_cart(self.client, 9).json()["id"]
        response = self.client.get(reverse("cart"))
        with self.subTest():
            self.assertEqual(response.status_code, 200)
        expected_data["cart_items"][0]["id"] = cart_item_id
        self.assertEqual(response.json(), expected_data)
