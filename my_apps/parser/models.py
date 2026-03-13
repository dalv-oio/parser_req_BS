from django.db import models

class Product(models.Model):
    title = models.CharField(max_length=500)
    product_code = models.CharField(max_length=100, unique=True)
    manufacturer = models.CharField(max_length=255)
    price_regular = models.DecimalField(max_digits=12, decimal_places=2)
    price_promo = models.DecimalField(max_digits=12, decimal_places=2, null=True, blank=True)
    color = models.CharField(max_length=100)
    memory = models.CharField(max_length=100)
    screen_diagonal = models.CharField(max_length=100)
    screen_resolution = models.CharField(max_length=100)
    reviews = models.PositiveIntegerField(default=0)
    image_urls = models.JSONField(default=list)
    specifications = models.JSONField(default=dict)
    
    created_at = models.DateTimeField(auto_now_add=True)
    update_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return f'{self.title} - {self.product_code}'
    
    class Meta:
        verbose_name = 'Product'
        verbose_name_plural = 'Products'
