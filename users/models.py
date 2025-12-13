from django.db import models

# Create your models here.
from django.contrib.auth.models import AbstractUser

class CustomUser(AbstractUser):
    email=models.EmailField(unique=True,blank=False)
    ROLE_CHOISES=[('user','User'),('manager','Manager'),('admin','Adimn')]
    role=models.CharField(max_length=10,choices=ROLE_CHOISES,default='user')


    def __str__(self):
        return self.email
    