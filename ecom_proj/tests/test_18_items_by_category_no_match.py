"""
User story: As a visitor browsing the shop (not logged in), if I filter by a category that
has no items, I want an empty list rather than an error so that the page can say "nothing found".

The test sends a GET request to the endpoint named "all_items" with the query parameter
category=Furniture and NO Authorization header.

The endpoint must respond with a status code of 200 and the body [].
"""

from django.urls import reverse
from rest_framework.test import APITestCase


class Test_items_by_category_no_match(APITestCase):
    fixtures = ["items.json"]

    def test_018_items_by_category_no_match(self):
        response = self.client.get(reverse("all_items"), {"category": "Furniture"})
        with self.subTest():
            self.assertEqual(response.status_code, 200)
        expected_data = []
        self.assertEqual(response.json(), expected_data)
