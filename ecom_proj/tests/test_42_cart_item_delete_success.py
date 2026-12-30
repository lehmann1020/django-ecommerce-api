"""
User story: As a logged in user, I want to remove an item from my cart so that I do not buy
it.

The test registers "fr@fr.com" and sends the token in the Authorization header
("Token <key>"). The user adds the item with id 10 to their cart, then sends a DELETE request
to the endpoint named "cart_item" with the id of the new Cart Item as the cart_item_id.

The endpoint must respond with a status code of 204 and an empty body. The Cart Item must no
longer exist.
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


class Test_cart_item_delete_success(APITestCase):
    fixtures = ["items.json"]

    def test_042_cart_item_delete_success(self):
        token = register(self.client)
        self.client.credentials(HTTP_AUTHORIZATION=f"Token {token}")
        cart_item_id = add_to_cart(self.client, 10).json()["id"]
        response = self.client.delete(reverse("cart_item", args=[cart_item_id]))
        with self.subTest():
            self.assertEqual(response.status_code, 204)
            self.assertEqual(Cart_item.objects.count(), 0)
        self.assertEqual(response.content, b"")
