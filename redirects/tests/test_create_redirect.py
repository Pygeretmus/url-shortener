from django.contrib.auth import get_user_model
from django.urls import reverse
from django_dynamic_fixture import G
from rest_framework import status
from rest_framework.test import APITestCase

from ..models import RedirectRule

User = get_user_model()


class RedirectRuleCreateViewTest(APITestCase):
    @classmethod
    def setUpTestData(cls):
        cls.user = G(User)

    def setUp(self):
        self.client.force_authenticate(user=self.user)
        self.url = reverse('redirect-rule-list')

    def test_create_redirect_rule(self):
        data = {'redirect_url': 'https://google.com', 'is_private': False}

        response = self.client.post(self.url, data)

        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(RedirectRule.objects.filter(owner=self.user).count(), 1)
        self.assertIn('redirect_identifier', response.data)

    def test_create_invalid_url(self):
        data = {'redirect_url': 'not-a-url', 'is_private': False}

        response = self.client.post(self.url, data)

        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('redirect_url', response.data)

    def test_unauthenticated_request(self):
        self.client.force_authenticate(user=None)

        response = self.client.post(self.url, {'redirect_url': 'https://google.com', 'is_private': False})

        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)
