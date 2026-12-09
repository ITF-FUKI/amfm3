from django.db import models

# Create your models here.
class  Author(models.Model):
    name = models.CharField(max_length=100)
    age = models.IntegerField(default=0)
    email = models.EmailField()

    def __str__(self):
        return self.name

class Book(models.Model):
    title = models.CharField(max_length=200)
    price = models.IntegerField()  # harga dalam rupiah
    author = models.ForeignKey(Author, on_delete=models.CASCADE, related_name="books")

    def __str__(self):
        return self.title