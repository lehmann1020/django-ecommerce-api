"""
User story: As a logged in user, I want to check out so that my cart is emptied once I have
bought what is in it.

The test registers "fr@fr.com" and sends the token in the Authorization header
("Token <key>"). The user adds the items with ids 10 and 9 to their cart, then sends a POST
request to the endpoint named "checkout".

The endpoint must respond with a status code of 204 and an empty body. Afterwards no Cart
Items may exist, and a GET request to "cart" returns the empty cart in the format of
expected_data below.
"""

from django.urls import reverse
from rest_framework.test import APITestCase
from cart_app.models import Cart_item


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
    "cart_items": [],
    "total_price": 0
}


class Test_cart_checkout_success(APITestCase):
    fixtures = ["items.json"]

    def test_024_cart_checkout_success(self):
        token = register(self.client)
        self.client.credentials(HTTP_AUTHORIZATION=f"Token {token}")
        add_to_cart(self.client, 10)
        add_to_cart(self.client, 9)
        response = self.client.post(reverse("checkout"))
        with self.subTest():
            self.assertEqual(response.status_code, 204)
            self.assertEqual(Cart_item.objects.count(), 0)
            self.assertEqual(self.client.get(reverse("cart")).json(), expected_data)
        self.assertEqual(response.content, b"")
