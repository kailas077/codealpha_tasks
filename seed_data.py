import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from django.contrib.auth.models import User
from store.models import Product

# Superuser create karo (agar pehle se nahi hai)
if not User.objects.filter(username='admin').exists():
    User.objects.create_superuser('admin', 'admin@example.com', 'admin123')
    print("Superuser created: admin / admin123")

# 4 Sample products add karo (agar pehle se nahi hain)
products = [
    {
        "name": "Wireless Headphones",
        "description": "Bluetooth headphones with deep bass and 20 hours battery life.",
        "price": 1499.00,
        "stock": 25,
        "image_url": "https://placehold.co/400x300?text=Headphones"
    },
    {
        "name": "Smart Watch",
        "description": "Fitness tracker with heart rate monitor and step counter.",
        "price": 2499.00,
        "stock": 15,
        "image_url": "https://placehold.co/400x300?text=Smart+Watch"
    },
    {
        "name": "Running Shoes",
        "description": "Lightweight and comfortable shoes for daily running.",
        "price": 1999.00,
        "stock": 30,
        "image_url": "https://placehold.co/400x300?text=Running+Shoes"
    },
    {
        "name": "Backpack",
        "description": "Water-resistant backpack with laptop compartment.",
        "price": 999.00,
        "stock": 40,
        "image_url": "https://placehold.co/400x300?text=Backpack"
    },
]

for p in products:
    Product.objects.get_or_create(name=p["name"], defaults=p)

print("Products added successfully!")