"""
User story: As a visitor opening the site's address, I want to see what this API is
and which endpoints it has, so that I know how to use it.

The test sends a GET request to the endpoint named "home" and expects a 200 response
whose page mentions the project title, links to the code repository and lists the
main API routes.
"""
from django.test import TestCase
from django.urls import reverse


class HomePageTest(TestCase):
    def test_home_page_describes_the_api(self):
        response = self.client.get(reverse("home"))
        self.assertEqual(response.status_code, 200)
        body = response.content.decode()
        self.assertIn("E-Commerce Project", body)
        self.assertIn("github.com/lehmann1020/django-ecommerce-api", body)
        for path in ("/api/v1/items/", "/api/v1/auth/register/", "/api/v1/cart/checkout/"):
            self.assertIn(path, body)
