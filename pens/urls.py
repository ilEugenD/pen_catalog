from django.urls import path
from . import views

urlpatterns = [
    path('', views.pen_list, name='pen_list'),
    path('pen/<int:pk>/', views.pen_detail, name='pen_detail'),
    path('add/', views.add_pen, name='add_pen'),
    path('pen/<int:pk>/edit/', views.edit_pen, name='edit_pen'),  # новый
    path('pen/<int:pk>/delete/', views.delete_pen, name='delete_pen'),  # новый
]