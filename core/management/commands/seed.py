import os
from datetime import timedelta
from django.core.management.base import BaseCommand
from django.utils import timezone
from core.models import User, Product, FlashSale


class Command(BaseCommand):
    help = 'Seeds the database with sample data'

    def handle(self, *args, **options):
        self.stdout.write('Seeding database...')

        # Create users
        user1, created = User.objects.get_or_create(
            username='seller1',
            defaults={
                'email': 'seller1@sastobazzar.com',
                'phone_number': '9841234567',
                'first_name': 'Ram',
                'last_name': 'Shrestha',
            }
        )
        if created:
            user1.set_password('password123')
            user1.save()

        user2, created = User.objects.get_or_create(
            username='seller2',
            defaults={
                'email': 'seller2@sastobazzar.com',
                'phone_number': '9851234567',
                'first_name': 'Sita',
                'last_name': 'Maharjan',
            }
        )
        if created:
            user2.set_password('password123')
            user2.save()

        # Products
        products_data = [
            {
                'seller': user1,
                'title': 'MacBook Pro 2022 M2 Chip',
                'category': 'electronics',
                'price': 185000,
                'location': 'Kathmandu, Nepal',
                'description': 'Apple MacBook Pro with M2 chip, 16GB RAM, 512GB SSD. Excellent condition, barely used. Comes with original charger and box.',
            },
            {
                'seller': user1,
                'title': 'iPhone 14 Pro Max 256GB',
                'category': 'electronics',
                'price': 145000,
                'location': 'Lalitpur, Nepal',
                'description': 'iPhone 14 Pro Max, Deep Purple color, 256GB storage. 98% battery health, used for 6 months. Includes case and screen protector.',
            },
            {
                'seller': user2,
                'title': 'Engineering Mathematics Book Set',
                'category': 'books',
                'price': 2500,
                'location': 'Bhaktapur, Nepal',
                'description': 'Complete set of engineering mathematics textbooks by BS Grewal and Erwin Kreyszig. Good condition with minimal highlighting.',
            },
            {
                'seller': user1,
                'title': 'Wooden Study Desk with Drawer',
                'category': 'furniture',
                'price': 12000,
                'location': 'Kathmandu, Nepal',
                'description': 'Solid wood study desk with 3 drawers. Dimensions: 120cm x 60cm x 75cm. Perfect for students or home office.',
            },
            {
                'seller': user2,
                'title': 'Premium Stationery Gift Box',
                'category': 'stationery',
                'price': 1800,
                'location': 'Patan, Nepal',
                'description': 'Beautiful premium stationery set including fountain pen, notebook, washi tape, and stickers. Great gift idea.',
            },
            {
                'seller': user1,
                'title': 'Yoga Mat & Resistance Bands Set',
                'category': 'sports',
                'price': 3500,
                'location': 'Kathmandu, Nepal',
                'description': '6mm thick eco-friendly yoga mat with 5 resistance bands. Non-slip surface, perfect for home workouts.',
            },
            {
                'seller': user2,
                'title': 'Samsonite Laptop Backpack',
                'category': 'bags',
                'price': 5500,
                'location': 'Lalitpur, Nepal',
                'description': 'Samsonite Tectonic 17" laptop backpack. Multiple compartments, water bottle holder, USB charging port.',
            },
            {
                'seller': user1,
                'title': 'Samsung Galaxy Tab S8',
                'category': 'electronics',
                'price': 65000,
                'location': 'Kathmandu, Nepal',
                'description': 'Samsung Galaxy Tab S8, 11 inch display, 128GB, WiFi. Includes S Pen and book cover keyboard.',
            },
            {
                'seller': user2,
                'title': 'Ergonomic Office Chair',
                'category': 'furniture',
                'price': 22000,
                'location': 'Bhaktapur, Nepal',
                'description': 'Ergonomic mesh office chair with lumbar support, adjustable armrests, and headrest. Excellent for long work sessions.',
            },
            {
                'seller': user2,
                'title': 'Running Shoes Nike Air Zoom',
                'category': 'sports',
                'price': 8500,
                'location': 'Patan, Nepal',
                'description': 'Nike Air Zoom Pegasus 39, size 42 EU. Used for 2 months, excellent condition. Great cushioning for daily runs.',
            },
        ]

        created_products = []
        for data in products_data:
            product, _ = Product.objects.get_or_create(
                title=data['title'],
                defaults=data
            )
            created_products.append(product)

        # Create flash sales
        if created_products:
            FlashSale.objects.get_or_create(
                product=created_products[0],
                defaults={
                    'discount_percent': 15,
                    'end_time': timezone.now() + timedelta(hours=8),
                }
            )
            FlashSale.objects.get_or_create(
                product=created_products[1],
                defaults={
                    'discount_percent': 10,
                    'end_time': timezone.now() + timedelta(hours=5),
                }
            )

        self.stdout.write(self.style.SUCCESS('Database seeded successfully!'))
        self.stdout.write(f'  Users: {User.objects.count()}')
        self.stdout.write(f'  Products: {Product.objects.count()}')
        self.stdout.write(f'  Flash Sales: {FlashSale.objects.count()}')
