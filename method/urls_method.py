from django.urls import path

from method import views_method

urlpatterns = [
    path("method/", views_method.request_handler),
]
