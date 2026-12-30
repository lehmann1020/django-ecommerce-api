"""
User story: As a logged in user, I want to see a list of my Cart Items so that I can review
what I have added.

The test registers "fr@fr.com" and sends the token in the Authorization header
("Token <key>"). The user adds the items with ids 10 and 9 to their cart, then sends a GET
request to the endpoint named "cart_items".

The endpoint must respond with a status code of 200 and a list of the user's Cart Items in
the order they were added, in the format of expected_data below. Cart Item ids are assigned
by the database, so the test fills them in before comparing.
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

expected_data = [
    {
        "id": None,
        "item": {
            "id": 10,
            "category": "Other",
            "name": "Wireless Keyboard and Mouse",
            "price": "20.03"
        },
        "quantity": 1
    },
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
]


class Test_cart_items_list_success(APITestCase):
    fixtures = ["items.json"]

    def test_030_cart_items_list_success(self):
        token = register(self.client)
        self.client.credentials(HTTP_AUTHORIZATION=f"Token {token}")
        ids = [add_to_cart(self.client, item_id).json()["id"] for item_id in (10, 9)]
        response = self.client.get(reverse("cart_items"))
        with self.subTest():
            self.assertEqual(response.status_code, 200)
        for cart_item, cart_item_id in zip(expected_data, ids):
            cart_item["id"] = cart_item_id
        self.assertEqual(response.json(), expected_data)
