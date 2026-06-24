from django.contrib.auth import get_user_model
from django.urls import reverse
from django_dynamic_fixture import G
from rest_framework import status
from rest_framework.test import APITestCase

from ..models import RedirectRule

User = get_user_model()


class RedirectRuleListViewTest(APITestCase):
    @classmethod
    def setUpTestData(cls):
        cls.user = G(User)
        cls.other_user = G(User)
        cls.url = reverse('redirect-rule-list')

    def setUp(self):
        self.client.force_authenticate(user=self.user)

    def test_list_returns_only_own_rules(self):
        G(RedirectRule, owner=self.user)
        G(RedirectRule, owner=self.user)
        G(RedirectRule, owner=self.other_user)

        response = self.client.get(self.url)

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 2)

    def test_unauthenticated_request(self):
        self.client.force_authenticate(user=None)

        response = self.client.get(self.url)

        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)
