from django.urls import path
from . import views

urlpatterns = [
    path('create/', views.create_student),
    path('read/', views.read_student),
    path('update/', views.update_student),
    path('delete/', views.delete_student),
]
