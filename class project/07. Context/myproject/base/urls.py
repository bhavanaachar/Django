from django.urls import path
from .views import *

urlpatterns = [
    path('', home, name='home')
]
#context: it is a data that ur sending from views.py to html file in the format of dictionary.
