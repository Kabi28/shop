from django.db import models
from django.contrib.auth.models import AbstractUser

class Customer(AbstractUser):
    username = None
    email = models.EmailField(unique=True)
    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = []

    def __str__(self):
        return f'{self.id}-{self.email}'

