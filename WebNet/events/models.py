from django.db import models
from endpoints.models import Endpoint

class Event(models.Model):
    REQUEST_CHOICES = [
        ("GET", "get"),
        ("POST", "post"),
        ("PUT", "put"),
        ("PATCH", "PATCH"),
        ("DELETE", "DELETE"),
    ]
    endpoint = models.ForeignKey(Endpoint, on_delete=models.CASCADE, related_name="endpoint")

    http_request = models.CharField(max_length=20, choices=REQUEST_CHOICES, default='GET')

    data = models.JSONField(default=dict)
    headers = models.JSONField(default=dict)
    query_params = models.JSONField(default=dict)

    received_at = models.DateTimeField(auto_now_add=True)


# Create your models here.
