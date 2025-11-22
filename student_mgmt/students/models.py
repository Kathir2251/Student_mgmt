from django.db import models
from django.contrib.auth import get_user_model
# Create your models here.

class Student(models.Model):
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    roll_number = models.CharField(max_length=20, unique=True)
    date_of_birth = models.DateField()
    department= models.CharField(max_length=100)
    created_by = models.ForeignKey(get_user_model(),on_delete=models.SET_NULL,null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.first_name