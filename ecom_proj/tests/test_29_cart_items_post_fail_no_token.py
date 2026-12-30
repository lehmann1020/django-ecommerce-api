"""
User story: As a visitor who is not logged in, I want to be refused when I try to add to a
cart so that anonymous visitors cannot create Cart Items.

The test sends a POST request to the endpoint named "cart_items" with the body {"item": 10}
and NO Authorization header.

The endpoint must respond with a status code of 401 and the body
{"detail": "Authentication credentials were not provided."}. No Cart Item may be created.
"""

from django.urls import reverse
from rest_framework.test import APITestCase
from cart_app.models import Cart_item


class Test_cart_items_post_fail_no_token(APITestCase):
    fixtures = ["items.json"]

    def test_029_cart_items_post_fail_no_token(self):
        response = self.client.post(reverse("cart_items"), data={"item": 10}, format="json")
        with self.subTest():
            self.assertEqual(response.status_code, 401)
            self.assertEqual(Cart_item.objects.count(), 0)
        expected_data = {
            "detail": "Authentication credentials were not provided."
        }
        self.assertEqual(response.json(), expected_data)
