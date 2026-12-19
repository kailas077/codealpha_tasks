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
        "image_url": "https://encrypted-tbn1.gstatic.com/shopping?q=tbn:ANd9GcReXX9PX1_TvBQyHfZGrm1DNCymwioX_Pc88iqM7Wjw63UXyu5k4HKWpHRbT_eYIT5QhdYMOe72AMvKn1jqV6-WlzUVvJeCVX7Qw0cCbyOeAyEqBwKnpql-I8YCIZfGllWY4woCknQaRg&usqp=CAc"
    },
    {
        "name": "Smart Watch",
        "description": "Fitness tracker with heart rate monitor and step counter.",
        "price": 2499.00,
        "stock": 15,
        "image_url": "https://m.media-amazon.com/images/I/41tCBnNxFML._SY300_SX300_QL70_FMwebp_.jpg"
    },
    {
        "name": "Running Shoes",
        "description": "Lightweight and comfortable shoes for daily running.",
        "price": 1999.00,
        "stock": 30,
        "image_url": "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcS6_m6MfnDbkAiF3op09IEwjp4kjX3lbpKCCfMl-qq8Ew&s=10"
    },
    {
        "name": "Backpack",
        "description": "Water-resistant backpack with laptop compartment.",
        "price": 999.00,
        "stock": 40,
        "image_url": "https://media-ik.croma.com/Croma%20Assets/Computers%20Peripherals/Bags%20And%20Sleeves/Images/319383_0_wbe0II9qt.png?updatedAt=1764326131844&tr=w-640"
    },
]

for p in products:
    Product.objects.update_or_create(name=p["name"], defaults=p)

print("Products added successfully!")