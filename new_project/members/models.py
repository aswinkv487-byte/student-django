from django.db import models

# Create your models here.
class Student(models.Model):

    name=models.CharField(max_length=200)

    standard=models.IntegerField()

    division=models.CharField(max_length=200)

    mark=models.IntegerField()

    school=models.CharField(max_length=200)

    grade=models.CharField(max_length=200)

    def __str__(self):
        
        return self.name