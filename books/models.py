from django.db import models

class Book(models.Model):
    title = models.CharField(max_length=100)
    author = models.CharField(max_length=100)
    category = models.CharField(max_length=50)
    price = models.IntegerField()
    published_year = models.IntegerField()
    available_copies = models.IntegerField()

    def __str__(self):
        return self.title