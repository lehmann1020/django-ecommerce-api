"""
User story: As a logged in user, if I try to add an item that does not exist, I want to be
told my request is wrong so that I never end up with a broken Cart Item.

The test registers "fr@fr.com" and sends the token in the Authorization header
("Token <key>"), then sends a POST request to the endpoint named "cart_items" with the body
{"item": 9999}.

The id is a bad value in the request BODY (not a missing page), so the endpoint must respond
with a status code of 400 and a body that has an "item" key describing the problem.
No Cart Item may be created.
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


class Test_cart_items_post_fail_item_not_found(APITestCase):
    fixtures = ["items.json"]

    def test_028_cart_items_post_fail_item_not_found(self):
        token = register(self.client)
        self.client.credentials(HTTP_AUTHORIZATION=f"Token {token}")
        response = self.client.post(reverse("cart_items"), data={"item": 9999}, format="json")
        with self.subTest():
            self.assertEqual(response.status_code, 400)
            self.assertEqual(Cart_item.objects.count(), 0)
        self.assertIn("item", response.json())
