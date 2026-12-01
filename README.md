ECOMMERCE – Django E-commerce Website

A full-featured e-commerce website built with Django. This project includes product browsing, categories, shopping cart, user accounts, product variations, order management, reviews, and online payment integration.

Features

User Registration, Login & Logout

User Profile & Edit Profile

User Dashboard

Change Password

Product Categories

Product Details & Product Gallery

Product Variations (Color, Size, Storage)

Shopping Cart

Checkout & Order Management

My Orders & Order Details

Product Reviews & Ratings

Email Configuration

SSLCommerz Payment Integration (Sandbox)

Technologies Used

Python

Django

SQLite3

HTML5

CSS3

Bootstrap

JavaScript

SSLCommerz

## Screenshots

### Home Page
![Home Page](screenshots/home_1.png)

### Home Page 2
![Home Page 2](screenshots/home_2.png)

### Store Page
![Store Page](screenshots/store.png)

### Product Details
![Product Details](screenshots/product_detail.png)

Project Setup

1. Clone the Repository

git clone https://github.com/dasn3461/django-online-shop.git

2. Go to the Project Directory

cd django-online-shop

3. Create a Virtual Environment

python -m venv venv

4. Activate Virtual Environment

Windows (Git Bash):

source venv/Scripts/activate

5. Install Dependencies

pip install -r requirements.txt

6. Configure Environment Variables

Create a .env file in the project root directory and configure the following variables:

SECRET_KEY=your-secret-key
DEBUG=True

EMAIL_HOST=
EMAIL_PORT=
EMAIL_HOST_USER=
EMAIL_HOST_PASSWORD=
EMAIL_USE_TLS=

SSLCOMMERZ_STORE_ID=
SSLCOMMERZ_STORE_PASS=
SSLCOMMERZ_IS_SANDBOX=True

7. Apply Migrations

python manage.py migrate

8. Create Superuser

python manage.py createsuperuser

9. Run the Development Server

python manage.py runserver

Open your browser and visit:

http://127.0.0.1:8000/

Payment Integration

This project integrates SSLCommerz for online payments using Sandbox/Test Mode.

Real payment transactions are not enabled by default.

Author

GitHub: dasn3461

License

This project is created for learning and portfolio purposes.