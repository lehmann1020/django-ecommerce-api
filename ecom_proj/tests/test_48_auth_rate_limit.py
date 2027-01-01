"""
User story: As the owner of the API, I want repeated login attempts from one client to be
slowed down so that nobody can guess passwords as fast as they like.

The test lowers the limit on the "auth" scope to 3 requests a minute, then sends 3 wrong-password
POST requests to the endpoint named "login". Each must answer 401 (wrong credentials).

The 4th request must answer 429 (too many requests).
"""

from django.core.cache import cache
from django.urls import reverse
from rest_framework.test import APITestCase
from rest_framework.throttling import ScopedRateThrottle
from unittest.mock import patch


class AuthRateLimitTest(APITestCase):
    def setUp(self):
        cache.clear()

    def tearDown(self):
        cache.clear()

    def test_login_is_rate_limited(self):
        with patch.object(ScopedRateThrottle, "THROTTLE_RATES", {"auth": "3/min"}):
            body = {"email": "nobody@example.com", "password": "wrong"}
            for _ in range(3):
                response = self.client.post(reverse("login"), data=body, format="json")
                self.assertEqual(response.status_code, 401)
            response = self.client.post(reverse("login"), data=body, format="json")
            self.assertEqual(response.status_code, 429)
