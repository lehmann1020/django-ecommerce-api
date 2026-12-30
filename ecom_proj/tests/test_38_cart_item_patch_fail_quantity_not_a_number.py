"""
User story: As a logged in user, if I send a quantity that is not a whole number, I want to
be told so that my Cart Item never ends up with a nonsense quantity.

The test registers "fr@fr.com" and sends the token in the Authorization header
("Token <key>"). The user adds the item with id 10 to their cart, then sends a PATCH request
to the endpoint named "cart_item" with the id of the new Cart Item as the cart_item_id and
the body {"quantity": "many"}.

The endpoint must respond with a status code of 400 and a body that has a "quantity" key
describing the problem. The Cart Item must still have its quantity of 1.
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


class Test_cart_item_patch_fail_quantity_not_a_number(APITestCase):
    fixtures = ["items.json"]

    def test_038_cart_item_patch_fail_quantity_not_a_number(self):
        token = register(self.client)
        self.client.credentials(HTTP_AUTHORIZATION=f"Token {token}")
        cart_item_id = add_to_cart(self.client, 10).json()["id"]
        response = self.client.patch(
            reverse("cart_item", args=[cart_item_id]),
            data={"quantity": "many"},
            format="json",
        )
        with self.subTest():
            self.assertEqual(response.status_code, 400)
            self.assertEqual(Cart_item.objects.get(pk=cart_item_id).quantity, 1)
        self.assertIn("quantity", response.json())
