from django.contrib import admin
from django.urls import path, include
from .views import *

urlpatterns = [
    path('', vacans_show_api_vievs, name='vacans_show_api_vievs'),
    path('create_category',category_crate_api_vievs, name='category_crate_api_vievs'),
    path('create_vocanse', vacansy_crate_api_vievs, name='vacansy_crate_api_vievs'),
    path('create_aplication', aplication_crate_api_vievs, name='aplication_crate_api_vievs'),
    path('request', aplication_show_api_vievs, name='aplication_show_api_vievs'),
    path('accept/<int:pk>', aplication_accept_api_views, name='aplication_accept_api_views'),
    path('update_vocansy/<int:pk>', vacansy_update_api_vievs, name='vacansy_update_api_vievs'),
    path('delete_vocansy/<int:pk>', vacansy_delete_api_vievs, name='vacansy_delete_api_vievs'),
    path('delete_aplication/<int:pk>', aplication_delete_api_vievs, name='aplication_delete_api_vievs')
]

