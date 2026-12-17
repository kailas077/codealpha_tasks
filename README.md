# Simple E-commerce Store

A basic e-commerce website built with Django, HTML, CSS and JavaScript.

## Features

- Product listing page
- Product details page
- Shopping cart
- User registration and login
- Order processing (checkout)
- Database for products, users and orders (SQLite)

## How to run

1. Create and activate a virtual environment:

```
python -m venv venv
venv\Scripts\activate
```

2. Install requirements:

```
pip install -r requirements.txt
```

3. Set up the database:

```
python manage.py migrate
python manage.py createsuperuser
```

4. Start the server:

```
python manage.py runserver
```

5. Open http://127.0.0.1:8000 in your browser.
6. Open http://127.0.0.1:8000/admin to add products.

## Author

KAILASH SAHARE