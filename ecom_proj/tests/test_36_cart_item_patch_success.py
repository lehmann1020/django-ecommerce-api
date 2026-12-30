"""
User story: As a logged in user, I want to set how many of an item I want so that I can buy
more than one.

The test registers "fr@fr.com" and sends the token in the Authorization header
("Token <key>"). The user adds the item with id 10 to their cart, then sends a PATCH request
to the endpoint named "cart_item" with the id of the new Cart Item as the cart_item_id and
the body {"quantity": 3}. Only the quantity is sent, so this is a partial update.

The endpoint must respond with a status code of 200 and the updated Cart Item, with a
quantity of 3, in the format of expected_data below. The new quantity must be saved.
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
    "id": None,
    "item": {
        "id": 10,
        "category": "Other",
        "name": "Wireless Keyboard and Mouse",
        "price": "20.03"
    },
    "quantity": 3
}


class Test_cart_item_patch_success(APITestCase):
    fixtures = ["items.json"]

    def test_036_cart_item_patch_success(self):
        token = register(self.client)
        self.client.credentials(HTTP_AUTHORIZATION=f"Token {token}")
        cart_item_id = add_to_cart(self.client, 10).json()["id"]
        response = self.client.patch(
            reverse("cart_item", args=[cart_item_id]),
            data={"quantity": 3},
            format="json",
        )
        with self.subTest():
            self.assertEqual(response.status_code, 200)
            self.assertEqual(Cart_item.objects.get(pk=cart_item_id).quantity, 3)
        expected_data["id"] = cart_item_id
        self.assertEqual(response.json(), expected_data)
