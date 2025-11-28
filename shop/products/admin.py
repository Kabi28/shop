from django.contrib import admin
from .models import Product

class ModelAdmin(admin.ModelAdmin):
    list_display = ('product_name','product_price','product_qty','created_at')
    list_filter = ('created_at',)
    search_fields = ('product_name',)
    ordering = ('-created_at',)

admin.site.register(Product,ModelAdmin)
