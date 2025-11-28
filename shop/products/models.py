from django.db import models

class Product(models.Model):
    product_name = models.CharField(max_length=200)
    product_price = models.IntegerField(default=0)
    product_qty = models.IntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.id}-{self.product_name}"
