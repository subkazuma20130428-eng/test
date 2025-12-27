from . import views
from django.urls import path


urlpatterns = [
    path('', views.index3, name='home'),
    path('next/', views.next, name='next'),
    path('test/', views.test, name='test'),
    path('look_for_it/<str:diff>', views.look_for_it, name='look_for_it'),
    path('zannnenn/', views.zannnenn, name='zannnenn'),
    path('seikai/', views.seikai, name='seikai'),
]
