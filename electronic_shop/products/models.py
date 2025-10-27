from django.db import models

class Product(models.Model):
    name = models.CharField(max_length=255)
    old_price = models.DecimalField(max_digits=9, decimal_places=2, null=True, blank=True)
    new_price = models.DecimalField(max_digits=9, decimal_places=2)
    description = models.TextField()
    in_stock = models.BooleanField()
    subcategory = models.ForeignKey("categories.SubCategory", on_delete=models.CASCADE, related_name='product')
    image = models.ImageField(upload_to='product')

    def related_products(self):
        products = []
        for j in Product.objects.filter(subcategory = self.subcategory):
            if (j not in products) and (j.id != self.id):
                products.append(j)
        return products
    
    def __str__(self):
        return self.name
