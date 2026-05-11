from django.core.management.base import BaseCommand
from store.models import Product


class Command(BaseCommand):
    help = "Seed the database with sample products"

    def handle(self, *args, **options):
        sample_products = [
            {
                "name": "Wireless Mouse",
                "description": "Ergonomic wireless mouse with adjustable DPI.",
                "category": "Accessories",
                "price": 29.99,
                "stock": 120,
            },
            {
                "name": "Mechanical Keyboard",
                "description": "Compact mechanical keyboard with RGB lighting.",
                "category": "Accessories",
                "price": 89.99,
                "stock": 60,
            },
            {
                "name": "USB-C Charger",
                "description": "Fast charger for laptops and mobile devices.",
                "category": "Power",
                "price": 24.50,
                "stock": 150,
            },
            {
                "name": "Noise-Cancelling Headphones",
                "description": "Over-ear headphones with active noise cancellation.",
                "category": "Audio",
                "price": 149.00,
                "stock": 40,
            },
            {
                "name": "Smart Watch",
                "description": "Fitness watch with heart rate and GPS tracking.",
                "category": "Wearables",
                "price": 199.00,
                "stock": 35,
            },
        ]

        Product.objects.all().delete()
        Product.objects.bulk_create([Product(**data) for data in sample_products])
        self.stdout.write(self.style.SUCCESS("Seeded sample products."))
