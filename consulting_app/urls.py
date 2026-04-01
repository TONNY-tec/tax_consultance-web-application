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
    path('book/success/<str:name>/', views.booking_success, name='booking_success'),
    path('careers/apply/<int:job_id>/', views.apply_career, name='apply_career'),

    #admin urls
    path('admin_dashboard/', views.admin_dashboard, name='admin_dashboard'),
    path('add_career/', views.add_career, name='add_career'),
    path('add_resource/', views.add_resource, name='add_resource'),
    path('management/consultation/<int:pk>/', views.consultation_detail, name='consultation_detail'),
    path('management/consultation/<int:pk>/delete/', views.delete_consultation, name='delete_consultation'),
    path('management/consultation/<int:pk>/toggle/', views.toggle_consultation_status, name='toggle_consultation'),
]
