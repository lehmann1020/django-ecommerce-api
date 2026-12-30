"""
User story: As a logged in user with nothing in my cart, I want to see an empty cart with a
total of zero so that I know I have not added anything yet.

The test registers "fr@fr.com" and sends the token in the Authorization header
("Token <key>"), then sends a GET request to the endpoint named "cart".

The endpoint must respond with a status code of 200 and the body
{"cart_items": [], "total_price": 0}.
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


class Test_cart_get_empty(APITestCase):
    def test_021_cart_get_empty(self):
        token = register(self.client)
        self.client.credentials(HTTP_AUTHORIZATION=f"Token {token}")
        response = self.client.get(reverse("cart"))
        with self.subTest():
            self.assertEqual(response.status_code, 200)
        expected_data = {
            "cart_items": [],
            "total_price": 0
        }
        self.assertEqual(response.json(), expected_data)
