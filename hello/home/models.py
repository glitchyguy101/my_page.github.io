from django.db import models
from django.contrib.auth.models import AbstractUser

# Create your models here.
class Contact(models.Model):
    name = models.CharField(max_length=100)
    phone = models.CharField(max_length=13)
    email = models.EmailField()
    subject = models.CharField(max_length=21)
    message = models.TextField()
    date = models.DateField(auto_now_add=True)  # Automatically set the date when the contact is created

    def __str__(self):
        return f"{self.name} - {self.email}"
    

class User(models.Model):
    username = models.CharField(max_length=100, unique=True)
    email = models.EmailField()
    password = models.CharField(max_length=100)
    is_active = models.BooleanField(default=True)
    date = models.DateField(auto_now_add=True)

    def __str__(self):
        return f"{self.username} - {self.email} - {self.is_active}"
    
'''
class CustomUser(AbstractUser):
    username = models.CharField(max_length=100, unique=True)
    email = models.EmailField()
    password = models.CharField(max_length=100)
    date = models.DateField(auto_now_add=True)

    def __str__(self):
        return f"{self.username} - {self.email}"
'''
