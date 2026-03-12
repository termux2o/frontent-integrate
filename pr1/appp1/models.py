from django.db import models

# Create your models here.

class Course(models.Model):
    c_id=models.IntegerField()
    name=models.CharField(max_length=20)