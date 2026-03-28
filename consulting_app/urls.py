from django.urls import path
from . import views

urlpatterns = [
    # path('', views.home, name='home'),
    path('', views.index, name='index'),
    path('about/', views.about, name='about'),
    path('services/', views.services, name='services'),
    path('careers/', views.careers, name='careers'),
    path('resources/', views.resources, name='resources'),
    path('terms/', views.terms_and_conditions, name='terms'),
    path('book_consultation/', views.book_consultation, name='book_consultation'),

]
