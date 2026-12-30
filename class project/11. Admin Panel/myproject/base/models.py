from django.db import models

# Create your models here.

class nothing(models.Model):

    name=models.CharField(max_length=50)

    age=models.PositiveIntegerField(max_length=2)

    class gen(models.TextChoices): # It is used to define choices

        male='M', "Male" # first value is stored in db, value to be displayed

        female='F',"Female"

    gender=models.CharField(choices=gen.choices)

""" 2nd way to define choices: gender=models.CharField(choices=[('M', "Male"),('F',"Female")]) """

# Python manage.py createsuperuser