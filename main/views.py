from django.shortcuts import render, get_object_or_404
from .models import Author
# Create your views here.
def author_list(request):
    authors = Author.objects.order_by("name")
    context = {"authors": authors}
    return render(request, "main/author_list.html", context)


def author_detail(request, author_id):
    author = get_object_or_404(Author, id=author_id)
    books = author.books.order_by("title")
    context = {"author": author, "books": books}
    return render(request, "main/author_detail.html", context)