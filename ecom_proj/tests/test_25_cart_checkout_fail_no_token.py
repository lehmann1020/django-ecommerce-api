"""
User story: As a visitor who is not logged in, I want to be refused when I try to check out
so that nobody can empty a cart without logging in.

The test sends a POST request to the endpoint named "checkout" with NO Authorization header.

The endpoint must respond with a status code of 401 and the body
{"detail": "Authentication credentials were not provided."}.
"""

from django.urls import reverse
from rest_framework.test import APITestCase


class Test_cart_checkout_fail_no_token(APITestCase):
    def test_025_cart_checkout_fail_no_token(self):
        response = self.client.post(reverse("checkout"))
        with self.subTest():
            self.assertEqual(response.status_code, 401)
        expected_data = {
            "detail": "Authentication credentials were not provided."
        }
        self.assertEqual(response.json(), expected_data)
