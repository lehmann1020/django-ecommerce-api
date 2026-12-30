"""
User story: As a visitor browsing the shop (not logged in), I want to see every item for sale
so that I can decide what to buy.

The test sends a GET request to the endpoint named "all_items" with NO Authorization header.

The endpoint must respond with a status code of 200 and a list of every item, ordered by id,
in the format of expected_data below. Pay attention to order and formatting (prices are strings).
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
        "id": 4,
        "category": "Books",
        "name": "Clean Code: A Handbook of Agile Software Craftsmanship",
        "price": "250.57"
    },
    {
        "id": 5,
        "category": "Books",
        "name": "Cracking the Coding Interview",
        "price": "30.27"
    },
    {
        "id": 6,
        "category": "Books",
        "name": "Python Crash Course",
        "price": "30.01"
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
    },
    {
        "id": 9,
        "category": "Other",
        "name": "Code Editor Subscription",
        "price": "50.10"
    },
    {
        "id": 10,
        "category": "Other",
        "name": "Wireless Keyboard and Mouse",
        "price": "20.03"
    },
    {
        "id": 11,
        "category": "Other",
        "name": "Notepad and Pen Set",
        "price": "15.34"
    }
]


class Test_items_all(APITestCase):
    fixtures = ["items.json"]

    def test_015_items_all(self):
        response = self.client.get(reverse("all_items"))
        with self.subTest():
            self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json(), expected_data)
