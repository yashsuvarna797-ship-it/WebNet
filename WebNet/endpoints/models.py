from django.db import models
import uuid
from django.contrib.auth.models import User

class Endpoint(models.Model):
    name = models.CharField(max_length=100)

    endpoint_id = models.UUIDField(
        default=uuid.uuid4,
        unique=True,
        editable=False
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    ) 

    user = models.ForeignKey(User,
                             on_delete=models.CASCADE,
                             blank=True,
                             null=True)

    is_active = models.BooleanField(default=True)

# Create your models here.
