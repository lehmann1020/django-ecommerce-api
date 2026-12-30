"""
User story: As a logged in user, I want to add an item to my cart so that I can buy it later.

The test registers "fr@fr.com" and sends the token in the Authorization header
("Token <key>"), then sends a POST request to the endpoint named "cart_items" with the body
{"item": 10}.

The item is not in the cart yet, so the endpoint must respond with a status code of 201 and
the new Cart Item in the format of expected_data below, with a quantity of 1.
Exactly one Cart Item must exist afterwards.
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


class Test_cart_items_post_new_item(APITestCase):
    fixtures = ["items.json"]

    def test_026_cart_items_post_new_item(self):
        token = register(self.client)
        self.client.credentials(HTTP_AUTHORIZATION=f"Token {token}")
        response = self.client.post(reverse("cart_items"), data={"item": 10}, format="json")
        with self.subTest():
            self.assertEqual(response.status_code, 201)
            self.assertEqual(Cart_item.objects.count(), 1)
        expected_data["id"] = Cart_item.objects.get().id
        self.assertEqual(response.json(), expected_data)
