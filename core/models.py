from django.contrib.auth.models import AbstractUser
from django.db import models
from django.utils import timezone


class User(AbstractUser):
    phone_number = models.CharField(max_length=15, blank=True, null=True)
    is_subscribed = models.BooleanField(default=False)
    subscription_expiry = models.DateField(blank=True, null=True)

    def __str__(self):
        return self.username

    @property
    def product_count(self):
        return self.products.filter(is_active=True).count()

    @property
    def can_post(self):
        if self.is_subscribed and self.subscription_expiry and self.subscription_expiry >= timezone.now().date():
            return True
        return self.product_count < 5

    @property
    def listing_limit(self):
        if self.is_subscribed and self.subscription_expiry and self.subscription_expiry >= timezone.now().date():
            return "Unlimited"
        return 5


class Product(models.Model):
    CATEGORY_CHOICES = [
        ('electronics', 'Electronics'),
        ('stationery', 'Stationery'),
        ('books', 'Books'),
        ('furniture', 'Furniture'),
        ('sports', 'Sports & Fitness'),
        ('bags', 'Bags'),
    ]

    seller = models.ForeignKey(User, on_delete=models.CASCADE, related_name='products')
    title = models.CharField(max_length=200)
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    location = models.CharField(max_length=200)
    description = models.TextField()
    image = models.ImageField(upload_to='products/', blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return self.title

    @property
    def discounted_price(self):
        from decimal import Decimal
        flash = self.flash_sales.first()
        if flash and flash.end_time > timezone.now():
            return self.price * (Decimal('1') - Decimal(str(flash.discount_percent)) / Decimal('100'))
        return None

    @property
    def has_flash_sale(self):
        flash = self.flash_sales.first()
        return flash and flash.end_time > timezone.now()

    @property
    def image_url(self):
        if self.image:
            return self.image.url
        return '/static/css/placeholder.svg'


class Wishlist(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='wishlists')
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name='wishlisted_by')
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('user', 'product')
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.user.username} - {self.product.title}"


class FlashSale(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name='flash_sales')
    discount_percent = models.IntegerField(default=10)
    end_time = models.DateTimeField()

    def __str__(self):
        return f"{self.product.title} - {self.discount_percent}% off"

    @property
    def is_active(self):
        return self.end_time > timezone.now()
