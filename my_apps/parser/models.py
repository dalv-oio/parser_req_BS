from django.db import models

class Product(models.Model):
    title = models.CharField(max_length=500, null=True, blank=True)
    product_code = models.CharField(max_length=100, unique=True, null=True, blank=True)
    manufacturer = models.CharField(max_length=255, null=True, blank=True)
    price_regular = models.CharField(max_length=12, null=True, blank=True)
    price_promo = models.CharField(max_length=12, null=True, blank=True)
    availability = models.CharField(max_length=50, null=True, blank=True)
    color = models.CharField(max_length=100, null=True, blank=True)
    memory = models.CharField(max_length=100, null=True, blank=True)
    screen_diagonal = models.CharField(max_length=100, null=True, blank=True)
    screen_resolution = models.CharField(max_length=100, null=True, blank=True)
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
