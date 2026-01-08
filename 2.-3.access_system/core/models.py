from django.contrib.auth.models import AbstractUser
from django.db import models

class Role(models.Model):
    name = models.CharField(max_length=50, unique=True)

class Permission(models.Model):
    code = models.CharField(max_length=100, unique=True)

class User(AbstractUser):
    role = models.ForeignKey(Role, on_delete=models.SET_NULL, null=True)

class RolePermission(models.Model):
    role = models.ForeignKey(Role, on_delete=models.CASCADE)
    permission = models.ForeignKey(Permission, on_delete=models.CASCADE)

class Resource(models.Model):
    name = models.CharField(max_length=100)
    required_permission = models.ForeignKey(Permission, on_delete=models.CASCADE)
