from django.db import models

# Create your models here.

class student(models.Model):

    name=models.CharField(max_length=50, default=None)

    CGPA=models.FloatField(null=True)
    
'''
1. python manage.py makemigrations -> It is used to convert python code to sql code

2. python manage.py migrate -> It is used to PPLY SQL-code on the database

3. python  manage.py sqlmigrate base 0001: It display sql code

After creating a model, can we add new column/field to that model..

if yes,, we should put some values to populate existing rows

'''

class datatype(models.Model):

    # -----------Text fields--------------------

    c1=models.CharField()  #short text

    c2=models.TextField()  #large text

    # -----------Number fields--------------------

    c3=models.IntegerField() # BigIntegerField and SmallIntegerField to store whole numbers

    c4=models.PositiveBigIntegerField() # PositiveBigIntegerField , PositiveSmallIntegerField  to store only positive integers

    c5=models.FloatField() #to store decimal values

    c6=models.DecimalField(max_digits=5, decimal_places=2) # used to store precise decimal value

    # -----------Boolean fields--------------------

    c7=models.BooleanField()

    # -----------email fields--------------------

    c8=models.EmailField()

    # -----------Date and Time fields--------------------

    c9=models.DateField()  # only for date

    c10=models.TimeField()  # only for time

    c11=models.DateTimeField()  #for both date and time

     # -----------url fields--------------------

    c12=models.URLField()

     # -----------Files fields--------------------

    # c13=models.ImageField()

    # c14=models.FileField()
    
    
    


