from django.db import models
from django.contrib.auth.models import User

class Cart(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, null=True)
    is_ordered = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def total_price(self):
        total = 0
        for i in self.items.all():
            total += i.quantity * i.product.new_price
        return total
    
    def shipping(self):
        if self.total_price() > 10000:
            return "Free"
        else:
            return "20 TMT"
    
    def total_pay(self):
        if self.total_price() > 10000:
            return self.total_price()
        else:
            return self.total_price() + 20
    
    def __str__(self):
        return f'{self.user}\'s cart {self.is_ordered}'
    
class CartItem(models.Model):
    cart = models.ForeignKey("carts.Cart", on_delete=models.CASCADE, null=True, related_name="items")
    product = models.ForeignKey("products.Product", on_delete=models.CASCADE, null=True)
    quantity = models.PositiveIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def total_price_product(self):
        return self.quantity * self.product.new_price

    def __str__(self):
        return self.product.name

class Order(models.Model):
    customer_name = models.CharField(max_length=255)
    customer_phone = models.CharField(max_length=255)
    customer_address = models.CharField(max_length=255)
    customer_description = models.TextField(max_length=255, null=True, blank=True)
    payment_type = models.CharField(max_length=255)
    status = models.CharField(max_length=255, default='Ordered')
    cart = models.OneToOneField("carts.Cart", on_delete=models.CASCADE, related_name='order')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
