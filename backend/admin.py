from django.contrib import admin

from .models import Category, Product, ProductCategory,PaymentMethod,Order,OrderItem,OrderPayment
admin.site.register(Category)
admin.site.register(Product)
admin.site.register(ProductCategory)
admin.site.register(Order)
admin.site.register(OrderItem)
admin.site.register(PaymentMethod)
admin.site.register(OrderPayment)

# Register your models here.
