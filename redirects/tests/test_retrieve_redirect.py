from django.contrib.auth import get_user_model
from django.urls import reverse
from django_dynamic_fixture import G
from rest_framework import status
from rest_framework.test import APITestCase

from ..models import RedirectRule

User = get_user_model()


class RedirectRuleRetrieveViewTest(APITestCase):
    @classmethod
    def setUpTestData(cls):
        cls.user = G(User)
        cls.other_user = G(User)

    def setUp(self):
        self.client.force_authenticate(user=self.user)
        self.rule = G(RedirectRule, owner=self.user)
        self.url = reverse('redirect-rule-detail', kwargs={'pk': self.rule.pk})

    def test_get_own_rule(self):
        response = self.client.get(self.url)

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['id'], str(self.rule.id))

    def test_get_other_user_rule(self):
        other_rule = G(RedirectRule, owner=self.other_user)
        url = reverse('redirect-rule-detail', kwargs={'pk': other_rule.pk})

        response = self.client.get(url)

        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)

    def test_unauthenticated_request(self):
        self.client.force_authenticate(user=None)

        response = self.client.get(self.url)

        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)
