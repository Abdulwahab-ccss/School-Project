from django.urls import path
from . import views

urlpatterns = [
    path('welcome/', views.Welcome_View, name='Welcome'),
    path('info/', views.Courses_Info, name='Courses_Info'),
]