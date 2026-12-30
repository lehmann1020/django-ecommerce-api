"""
User story: As a logged in user, I must not be able to change another user's Cart Item.

The test registers "other@fr.com", who adds the item with id 10 to their cart. It then
registers "fr@fr.com" and sends that user's token in the Authorization header
("Token <key>"), then sends a PATCH request to the endpoint named "cart_item" with the id of
the OTHER user's Cart Item as the cart_item_id and the body {"quantity": 5}.

The endpoint must respond with a status code of 404 (exactly as if the Cart Item did not
exist) and a body that has a "detail" key explaining that nothing was found. The other user's Cart Item must keep its
quantity of 1.
"""

from django.urls import reverse
from rest_framework.test import APITestCase
from cart_app.models import Cart_item
from rest_framework.test import APIClient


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


class Test_cart_item_patch_fail_other_users_item(APITestCase):
    fixtures = ["items.json"]

    def test_040_cart_item_patch_fail_other_users_item(self):
        other_client = APIClient()
        other_token = register(other_client, email="other@fr.com")
        other_client.credentials(HTTP_AUTHORIZATION=f"Token {other_token}")
        other_cart_item_id = add_to_cart(other_client, 10).json()["id"]
        token = register(self.client)
        self.client.credentials(HTTP_AUTHORIZATION=f"Token {token}")
        response = self.client.patch(
            reverse("cart_item", args=[other_cart_item_id]),
            data={"quantity": 5},
            format="json",
        )
        with self.subTest():
            self.assertEqual(response.status_code, 404)
            self.assertEqual(Cart_item.objects.get(pk=other_cart_item_id).quantity, 1)
        self.assertIn("detail", response.json())
