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

    request_type = models.CharField(max_length=20, choices=REQUEST_CHOICES, default='GET')


    data = models.JSONField(default=dict)
    headers = models.JSONField(default=dict)
    query_params = models.JSONField(default=dict)

    received_at = models.DateTimeField(auto_now_add=True)
    ip_address = models.GenericIPAddressField(null=True, blank=True)
    country = models.CharField(max_length=100, null=True, blank=True)

    def __string__(self):
        return f"{self.id}:{self.request_type}"




# Create your models here.
