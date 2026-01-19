from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
    role = models.CharField(
        max_length=20,
        choices=(("admin", "Admin"), ("member", "Member"))
    )

class Project(models.Model):
    name = models.CharField(max_length=100)
    owner = models.ForeignKey(User, on_delete=models.CASCADE)

class Subscription(models.Model):
    plan = models.CharField(max_length=50)
    is_active = models.BooleanField(default=True)
