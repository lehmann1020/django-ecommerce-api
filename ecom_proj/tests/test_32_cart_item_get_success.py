"""
User story: As a logged in user, I want to look at one of my Cart Items so that I can check
its item and quantity.

The test registers "fr@fr.com" and sends the token in the Authorization header
("Token <key>"). The user adds the item with id 10 to their cart, then sends a GET request to
the endpoint named "cart_item" with the id of the new Cart Item as the cart_item_id.

The endpoint must respond with a status code of 200 and the Cart Item in the format of
expected_data below. The Cart Item id is assigned by the database, so the test fills it in.
"""

from django.urls import reverse
from rest_framework.test import APITestCase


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
    "id": None,
    "item": {
        "id": 10,
        "category": "Other",
        "name": "Wireless Keyboard and Mouse",
        "price": "20.03"
    },
    "quantity": 1
}


class Test_cart_item_get_success(APITestCase):
    fixtures = ["items.json"]

    def test_032_cart_item_get_success(self):
        token = register(self.client)
        self.client.credentials(HTTP_AUTHORIZATION=f"Token {token}")
        cart_item_id = add_to_cart(self.client, 10).json()["id"]
        response = self.client.get(reverse("cart_item", args=[cart_item_id]))
        with self.subTest():
            self.assertEqual(response.status_code, 200)
        expected_data["id"] = cart_item_id
        self.assertEqual(response.json(), expected_data)
