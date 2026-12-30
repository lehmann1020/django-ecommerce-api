"""
User story: As a visitor, if I ask for an item that does not exist, I want to be told it was
not found so that I know the item is not for sale.

The test sends a GET request to the endpoint named "an_item" with the number 9999 as the
item_id and NO Authorization header.

The endpoint must respond with a status code of 404 and a body that has a "detail" key explaining that nothing was found.
"""

from django.urls import reverse
from rest_framework.test import APITestCase


class Test_item_single_fail_not_found(APITestCase):
    fixtures = ["items.json"]

    def test_020_item_single_fail_not_found(self):
        response = self.client.get(reverse("an_item", args=[9999]))
        with self.subTest():
            self.assertEqual(response.status_code, 404)
        self.assertIn("detail", response.json())
