from django.shortcuts import render
from .forms import BookForm
from .models import Book


def index(request):
    return render(request, 'books/index.html')


def add_book(request):
    if request.method == 'POST':
        form = BookForm(request.POST)
        if form.is_valid():
            form.save()
    else:
        form = BookForm()

    return render(request, 'books/add_book.html', {'form': form})


def list_books(request):
    books = Book.objects.all()
    return render(request, 'books/list_books.html', {'books': books})


def display_book(request, book_id):
    book = Book.objects.get(id=book_id)
    return render(request, 'books/display_book.html', {'book': book})

def search_books(request):
    query = request.GET.get('q', '')
    books = Book.objects.filter(title__icontains=query)
    return render(request, 'books/search_books.html', {'books': books, 'query': query})