"""
User story: As a visitor browsing the shop (not logged in), I want the category filter to
work however I type the category so that "electronics" finds the same items as "Electronics".

The test sends a GET request to the endpoint named "all_items" with the query parameter
category=electronics (lowercase) and NO Authorization header.

The endpoint must respond with a status code of 200 and the same list as the Electronics
category (see expected_data below).
"""

from django.urls import reverse
from rest_framework.test import APITestCase

expected_data = [
    {
        "id": 1,
        "category": "Electronics",
        "name": "MacBook Pro",
        "price": "999.99"
    },
    {
        "id": 2,
        "category": "Electronics",
        "name": "Dell XPS 13",
        "price": "300.02"
    },
    {
        "id": 3,
        "category": "Electronics",
        "name": "Lenovo ThinkPad",
        "price": "200.30"
    },
    {
        "id": 7,
        "category": "Electronics",
        "name": "External Monitor",
        "price": "200.03"
    },
    {
        "id": 8,
        "category": "Electronics",
        "name": "Noise-Canceling Headphones",
        "price": "100.07"
    }
]


class Test_items_by_category_ignores_case(APITestCase):
    fixtures = ["items.json"]

    def test_017_items_by_category_ignores_case(self):
        response = self.client.get(reverse("all_items"), {"category": "electronics"})
        with self.subTest():
            self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json(), expected_data)
