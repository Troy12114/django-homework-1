from django.urls import path
from . import views

urlpatterns = [
    path('', views.home_view, name='home'),
    path('about/', views.about_view, name='about'),
    path('contacts/', views.contacts_view, name='contacts'),
    path('users/<str:username>/', views.user_view, name='user'),
    path('articles/<int:article_id>/', views.article_view, name='article'),
]