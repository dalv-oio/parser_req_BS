from django.db import models

class Product(models.Model):
    title = models.CharField(max_length=500)
    product_code = models.CharField(max_length=100, unique=True)
    manufacturer = models.CharField(max_length=255)
    price_regular = models.CharField(max_length=12)
    price_promo = models.CharField(max_length=12, null=True, blank=True)
    availability = models.CharField(max_length=50)
    color = models.CharField(max_length=100)
    memory = models.CharField(max_length=100)
    screen_diagonal = models.CharField(max_length=100)
    screen_resolution = models.CharField(max_length=100)
    reviews_count = models.PositiveIntegerField(default=0)
    image_urls = models.JSONField(default=list)
    characteristics = models.JSONField(default=dict)
    
    created_at = models.DateTimeField(auto_now_add=True)
    update_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return f'{self.title} - {self.product_code}'
    
    class Meta:
        verbose_name = 'Product'
        verbose_name_plural = 'Products'
