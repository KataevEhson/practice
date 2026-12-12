from django.contrib import admin
from django.urls import path, include
from .views import *
urlpatterns = [
    path('create_user', user_create_api_vievs, name = 'user_create_api_vievs'),
    path('login', user_login_api_vievs, name = 'user_login_api_vievs'),

]
