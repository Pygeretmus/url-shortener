from django.contrib.auth.models import User
from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase
from rest_framework_simplejwt.tokens import AccessToken


class TokenObtainTest(APITestCase):
    @classmethod
    def setUpTestData(cls):
        cls.user_data = {'username': 'testuser', 'password': 'testpassword'}
        cls.user = User.objects.create_user(**cls.user_data)

    def setUp(self):
        self.url = reverse('token_obtain_pair')

    def test_obtain_token(self):
        response = self.client.post(self.url, self.user_data)

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertIn('access', response.data)
        self.assertIn('refresh', response.data)

    def test_token_is_valid(self):
        response = self.client.post(self.url, self.user_data)
        access_token = response.data['access']

        token = AccessToken(access_token)

        self.assertEqual(int(token['user_id']), self.user.id)

    def test_invalid_credentials(self):
        response = self.client.post(self.url, {'username': 'testuser', 'password': 'wrongpassword'})

        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)

    def test_missing_password(self):
        response = self.client.post(self.url, {'username': 'testuser'})

        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('password', response.data)

    def test_missing_username(self):
        response = self.client.post(self.url, {'password': 'testpassword'})

        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('username', response.data)
