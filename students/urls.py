from django.urls import path
from . import views

urlpatterns = [
    path('students/', views.create_student),
    path('students/<int:id>/', views.get_student),
    path('students/<int:id>/update/', views.update_student),
    path('students/<int:id>/delete/', views.delete_student),
]