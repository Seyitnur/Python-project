from django.db import models

class Slider(models.Model):
    title = models.CharField(max_length=255)
    description = models.TextField()
    image = models.ImageField(upload_to=('slider/'))
    product = models.OneToOneField("products.Product", on_delete=models.CASCADE)
    
    def __str__(self):
        return self.title

class Collection(models.Model):
    title = models.CharField(max_length=255)
    text = models.TextField()
    image = models.ImageField(upload_to=('collection/'))
    category = models.OneToOneField("categories.Category", on_delete=models.CASCADE, null=True, blank=True)
    
    def __str__(self):
        return self.title
