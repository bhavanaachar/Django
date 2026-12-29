from django.db import models

# Create your models here.

class student(models.Model):

    name=models.CharField(max_length=50, default=None)

    CGPA=models.FloatField(null=True)

    marks=models.IntegerField(default=0)

    age=models.IntegerField(default=0)
    
'''
1. python manage.py makemigrations -> It is used to convert python code to sql code

2. python manage.py migrate -> It is used to PPLY SQL-code on the database

3. python  manage.py sqlmigrate base 0001: It display sql code

After creating a model, can we add new column/field to that model..

if yes,, we should put some values to populate existing rows

'''