from . import views
from django.urls import path


urlpatterns = [
    path('', views.index3, name='index3'),
    path('next/', views.next, name='next'),
    path('test/', views.test, name='test'),
    path('look_for_it/', views.look_for_it, name='look_for_it'),
]
