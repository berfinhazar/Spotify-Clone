from django.contrib.auth import get_user_model
from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase


class AccountTests(APITestCase):
    def test_signed_in_user_can_read_own_profile(self):
        user = get_user_model().objects.create_user(
            username="listener", password="test-only-password"
        )
        login = self.client.post(
            reverse("login"),
            {"username": user.username, "password": "test-only-password"},
            format="json",
        )
        self.assertEqual(login.status_code, status.HTTP_200_OK)
        self.client.credentials(HTTP_AUTHORIZATION=f"Bearer {login.data['access']}")

        profile = self.client.get(reverse("me"))

        self.assertEqual(profile.status_code, status.HTTP_200_OK)
        self.assertEqual(profile.data["username"], user.username)

    def test_anonymous_user_cannot_read_profile(self):
        response = self.client.get(reverse("me"))
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)
