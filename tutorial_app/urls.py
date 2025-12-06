from . import views
from django.urls import path


urlpatterns = [
    path('', views.index3, name='index3'),
]
