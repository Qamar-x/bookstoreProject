from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('add/', views.add_book, name='add_book'),
    path('list/', views.list_books, name='list_books'),
    path('book/<int:book_id>/', views.display_book, name='display_book'),
    path('search/', views.search_books, name='search_books'),
]