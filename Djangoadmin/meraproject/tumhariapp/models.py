from django.db import models

# Create your models here.
class Brand(models.Model):
    name=models.CharField(max_length=50)
    descrip = models.CharField(max_length=50)
    websiteurl = models.URLField()
    created_at=models.DateField(auto_now_add=True)

    def __str__(self):
        return self.name

class Category(models.Model):
    name=models.CharField(max_length=50)
    descrip = models.CharField(max_length=50)
    created_at = models.DateField(auto_now_add=True)

    def __str__(self):
        return self.name

class Product(models.Model):
    name = models.CharField(max_length=50)
    price=models.IntegerField()
    quantity = models.IntegerField()
    descrip = models.CharField(max_length=50)
    is_available=models.BooleanField()
    size = models.CharField(max_length=50)
    rating = models.CharField(max_length=50)
    brandid=models.ForeignKey(Brand,on_delete=models.CASCADE)
    catid = models.ForeignKey(Category, on_delete=models.CASCADE)
    created_at = models.DateField(auto_now_add=True)

    def __str__(self):
        return self.name

class Contact (models.Model):
    name = models.CharField(max_length=50)
    email = models.EmailField()
    phone = models.IntegerField()
    message = models.CharField(max_length=50)

    def __str__(self):
        return self.name
