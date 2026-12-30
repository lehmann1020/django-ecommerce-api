"""
User story: As a visitor browsing the shop (not logged in), I want to see the details of one
item so that I can decide whether to buy it.

The test sends a GET request to the endpoint named "an_item" with the number 10 as the item_id
and NO Authorization header.

The endpoint must respond with a status code of 200 and the single item in the format of
expected_data below (an object, not a list).
"""

from django.urls import reverse
from rest_framework.test import APITestCase

expected_data = {
    "id": 10,
    "category": "Other",
    "name": "Wireless Keyboard and Mouse",
    "price": "20.03"
}


class Test_item_single(APITestCase):
    fixtures = ["items.json"]

    def test_019_item_single(self):
        response = self.client.get(reverse("an_item", args=[10]))
        with self.subTest():
            self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json(), expected_data)
