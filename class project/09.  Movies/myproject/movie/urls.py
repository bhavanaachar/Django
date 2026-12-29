
from django.urls import path
from . import views

urlpatterns = [

    path('', views.home, name='home'),

    path('movies/', views.all_movies, name='all_movies'),

    path('genre/<str:c>/', views.genre, name='genre'),

    path('movie/<str:name>/', views.movie_details, name='movie_details'),

    path('about/', views.about, name='about'),

]
