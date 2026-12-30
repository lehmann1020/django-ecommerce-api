"""
User story: As a logged in user, if I try to change a Cart Item that does not exist, I want
to be told it was not found.

The test registers "fr@fr.com" and sends the token in the Authorization header
("Token <key>"), then sends a PATCH request to the endpoint named "cart_item" with 9999 as the
cart_item_id and the body {"quantity": 3}.

The endpoint must respond with a status code of 404 and a body that has a "detail" key explaining that nothing was found.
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


class Test_cart_item_patch_fail_not_found(APITestCase):
    def test_039_cart_item_patch_fail_not_found(self):
        token = register(self.client)
        self.client.credentials(HTTP_AUTHORIZATION=f"Token {token}")
        response = self.client.patch(
            reverse("cart_item", args=[9999]),
            data={"quantity": 3},
            format="json",
        )
        with self.subTest():
            self.assertEqual(response.status_code, 404)
        self.assertIn("detail", response.json())
