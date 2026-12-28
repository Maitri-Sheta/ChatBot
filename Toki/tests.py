from django.contrib.auth import get_user_model
from django.test import TestCase
from .models import ChatGroup, GroupMessage


class ChatViewTests(TestCase):
    def test_home_creates_public_chat_when_missing(self):
        user = get_user_model().objects.create_user(
            username='chat-test-user',
            password='test-password',
        )
        self.client.force_login(user)

        response = self.client.get('/')

        self.assertEqual(response.status_code, 200)
        self.assertTrue(ChatGroup.objects.filter(group_name='public_chat').exists())
