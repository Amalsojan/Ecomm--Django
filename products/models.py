from django.db import models

# Create your models here.


class Product(models.Model):
    LIVE =1
    DELETE =0
    DELETE_CHOICES = ((LIVE, 'Live'),(DELETE, 'Delete'),)
    delete_status = models.IntegerField(choices=DELETE_CHOICES, default=LIVE)
    title = models.CharField(max_length=255)
    description = models.TextField()
    price = models.FloatField()
    image = models.ImageField(upload_to='media/')
    stock = models.PositiveIntegerField()
    priority = models.IntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)


    def __str__(self):
        return self.title