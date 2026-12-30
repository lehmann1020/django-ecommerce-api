"""
User story: As a visitor who is not logged in, I want to be refused when I try to remove a
Cart Item so that Cart Items can only be removed by their owners.

The test registers "fr@fr.com", who adds the item with id 10 to their cart. The test then
sends a DELETE request to the endpoint named "cart_item" with the id of that Cart Item as the
cart_item_id and NO Authorization header.

The endpoint must respond with a status code of 401 and the body
{"detail": "Authentication credentials were not provided."}. The Cart Item must still exist.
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


class Test_cart_item_delete_fail_no_token(APITestCase):
    fixtures = ["items.json"]

    def test_045_cart_item_delete_fail_no_token(self):
        token = register(self.client)
        self.client.credentials(HTTP_AUTHORIZATION=f"Token {token}")
        cart_item_id = add_to_cart(self.client, 10).json()["id"]
        self.client.credentials()
        response = self.client.delete(reverse("cart_item", args=[cart_item_id]))
        with self.subTest():
            self.assertEqual(response.status_code, 401)
            self.assertEqual(Cart_item.objects.count(), 1)
        expected_data = {
            "detail": "Authentication credentials were not provided."
        }
        self.assertEqual(response.json(), expected_data)
