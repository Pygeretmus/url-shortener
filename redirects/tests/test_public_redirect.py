from django.urls import reverse
from django_dynamic_fixture import G
from rest_framework import status
from rest_framework.test import APITestCase

from redirects.models import RedirectRule


class PublicRedirectViewTest(APITestCase):
    def setUp(self):
        self.rule = G(RedirectRule, is_private=False, redirect_url='https://google.com')
        self.url = reverse('redirect-public', kwargs={'redirect_identifier': self.rule.redirect_identifier})

    def test_redirects_to_url(self):
        response = self.client.get(self.url)

        self.assertEqual(response.status_code, status.HTTP_302_FOUND)
        self.assertEqual(response['Location'], 'https://google.com')

    def test_private_rule_returns_404(self):
        private_rule = G(RedirectRule, is_private=True)
        url = reverse('redirect-public', kwargs={'redirect_identifier': private_rule.redirect_identifier})

        response = self.client.get(url)

        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)

    def test_nonexistent_identifier_returns_404(self):
        url = reverse('redirect-public', kwargs={'redirect_identifier': 'nonexistent'})

        response = self.client.get(url)

        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)

    def test_unauthenticated_user_can_access(self):
        self.client.force_authenticate(user=None)

        response = self.client.get(self.url)

        self.assertEqual(response.status_code, status.HTTP_302_FOUND)
