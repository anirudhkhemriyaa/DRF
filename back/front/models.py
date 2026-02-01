from django.db import models

# Create your models here.


class Student(models.Model):
    name = models.CharField(max_length=100)
    Roll = models.IntegerField(max_length=100)
    Add = models.CharField(max_length=100)