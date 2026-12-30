"""
User story: As a logged in user, if I add an item that is already in my cart, I want its
quantity to go up by one so that I do not end up with duplicate lines in my cart.

The test registers "fr@fr.com" and sends the token in the Authorization header
("Token <key>"). The user sends a POST request to the endpoint named "cart_items" with the
body {"item": 10} twice.

The first request creates the Cart Item. The second request must respond with a status code
of 200 (not 201, because nothing was created) and the same Cart Item with a quantity of 2,
in the format of expected_data below. Only one Cart Item may exist.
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
    "quantity": 2
}


class Test_cart_items_post_existing_item(APITestCase):
    fixtures = ["items.json"]

    def test_027_cart_items_post_existing_item(self):
        token = register(self.client)
        self.client.credentials(HTTP_AUTHORIZATION=f"Token {token}")
        add_to_cart(self.client, 10)
        response = self.client.post(reverse("cart_items"), data={"item": 10}, format="json")
        with self.subTest():
            self.assertEqual(response.status_code, 200)
            self.assertEqual(Cart_item.objects.count(), 1)
        expected_data["id"] = Cart_item.objects.get().id
        self.assertEqual(response.json(), expected_data)
