# books/urls.py

from django.urls import path

from django_api_app import views

urlpatterns = [
    path('books/', views.get_books, name='book-list'), #to get books
    path('create/', views.create_book, name='create_book'), #post books
]
