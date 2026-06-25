
# Create your models here.
from django.db import models

class Student(models.Model):
    name = models.CharField(max_length=100)
    roll_number = models.CharField(max_length=20, unique=True)
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=15)
    course = models.CharField(max_length=100)
    year = models.IntegerField()
    address = models.TextField()
    joined_date = models.DateField(auto_now_add=True)

    def __str__(self):
        return self.name