"""
User story: As a visitor who is not logged in, I want to be refused when I ask for a cart so
that carts are only ever shown to their owners.

The test sends a GET request to the endpoint named "cart" with NO Authorization header.

The endpoint must respond with a status code of 401 and the body
{"detail": "Authentication credentials were not provided."}.
"""

from django.urls import reverse
from rest_framework.test import APITestCase


class Test_cart_get_fail_no_token(APITestCase):
    def test_023_cart_get_fail_no_token(self):
        response = self.client.get(reverse("cart"))
        with self.subTest():
            self.assertEqual(response.status_code, 401)
        expected_data = {
            "detail": "Authentication credentials were not provided."
        }
        self.assertEqual(response.json(), expected_data)
