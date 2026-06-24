import uuid

from django.contrib.auth import get_user_model
from django.db import models

User = get_user_model()


def generate_redirect_identifier():
    return uuid.uuid4().hex[:10]


class RedirectRule(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    created = models.DateTimeField(auto_now_add=True)
    modified = models.DateTimeField(auto_now=True)
    redirect_url = models.URLField()
    is_private = models.BooleanField()
    redirect_identifier = models.CharField(
        max_length=10, unique=True, editable=False, default=generate_redirect_identifier
    )
    owner = models.ForeignKey(User, on_delete=models.CASCADE, related_name='redirect_rules')
