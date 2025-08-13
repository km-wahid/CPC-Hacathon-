from django.db import models
from django.contrib.auth.models import AbstractUser

# Create your models here.



class CustomUser(AbstractUser):
    profile_image = models.ImageField(
        upload_to='profile_images', blank=True, default='profile_images/default.png')
    bio = models.TextField(blank=True)

    def __str__(self):
        return self.username




# class CustomUser(AbstractUser):
#     mobile = models.CharField(max_length=15, unique=True)
#     department = models.CharField(max_length=50)
#     academic_year = models.CharField(max_length=20)
