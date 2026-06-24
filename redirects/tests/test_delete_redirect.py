from django.contrib.auth import get_user_model
from django.urls import reverse
from django_dynamic_fixture import G
from rest_framework import status
from rest_framework.test import APITestCase

from ..models import RedirectRule

User = get_user_model()


class RedirectRuleDeleteViewTest(APITestCase):
    @classmethod
    def setUpTestData(cls):
        cls.user = G(User)
        cls.other_user = G(User)

    def setUp(self):
        self.client.force_authenticate(user=self.user)
        self.rule = G(RedirectRule, owner=self.user)
        self.url = reverse('redirect-rule-detail', kwargs={'pk': self.rule.pk})

    def test_delete_own_rule(self):
        response = self.client.delete(self.url)

        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
        self.assertFalse(RedirectRule.objects.filter(pk=self.rule.pk).exists())

    def test_delete_other_user_rule(self):
        other_rule = G(RedirectRule, owner=self.other_user)
        url = reverse('redirect-rule-detail', kwargs={'pk': other_rule.pk})

        response = self.client.delete(url)

        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)
        self.assertTrue(RedirectRule.objects.filter(pk=other_rule.pk).exists())

    def test_unauthenticated_request(self):
        self.client.force_authenticate(user=None)

        response = self.client.delete(self.url)

        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)
