from django.contrib import admin
from django.urls import path
from TestCeleryApp.views import index ,about,contact,get_result
urlpatterns =[
    path('home/',index),
    path('about/',about),
    path('contact/',contact),
    path("results/<str:task_id>/",get_result, name="task_result"),
]