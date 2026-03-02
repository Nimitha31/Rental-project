# Rental project using django

This is a Django-based **Rental Management System** where property owners can add, update, view, and delete rental properties with multiple images.  
The project is built step by step and will be extended with booking, users, and payment features in the future.

## 📁 Project Structure


rentalproject/
│
├── env/ # Virtual environment
│
├── rentalsystem/ # Main Django project
│ ├── settings.py
│ ├── urls.py
│ ├── asgi.py
│ ├── wsgi.py
│ └── init.py
│
├── owner/ # Owner app (property management)
│ ├── migrations/
│ ├── templates/
│ │ └── owner/
│ │ ├── properties.html
│ │ ├── singleproperty.html
│ │ ├── create_property.html
│ │ └── deleteproperty.html
│ ├── admin.py
│ ├── apps.py
│ ├── forms.py
│ ├── models.py
│ ├── urls.py
│ ├── views.py
│ └── init.py
│
├── user/ # User authentication app
│ ├── migrations/
│ ├── templates/
│ │ └── user/
│ │ └── login.html
│ ├── admin.py
│ ├── apps.py
│ ├── forms.py
│ ├── models.py
│ ├── urls.py
│ ├── views.py
│ └── init.py
│
├── templates/ # Global templates
│ ├── main.html
│ └── navbar.html
│
├── static/ # Static files
│ ├── images/
│ ├── js/
│ └── style/
│ └── main.css
│
├── db.sqlite3 # SQLite database
├── manage.py # Django management script
└── README.md

## ⚙️ Setup Instructions

### 1️⃣ Create & Activate Virtual Environment
python -m venv env
env\Scripts\activate
2️⃣ Install Dependencies
pip install django

▶️ Run the Project
Apply Migrations
python manage.py makemigrations
python manage.py migrate
Create Superuser
python manage.py createsuperuser
Start Development Server
python manage.py runserver

Open in browser:

http://127.0.0.1:8000/

Admin panel:

http://127.0.0.1:8000/admin/
🏠 Owner App (Current Features)

The Owner app allows authenticated users to manage rental properties.

✅ Implemented Features

View all properties

View single property details

Create new property (login required)

Upload multiple property images

Update property (owner only)

Delete property (owner only)

Ownership-based authorization

Forbidden access handling (403)

🔐 Authentication & User Management (Implemented)

- User registration
- User login
- User logout
- Django authentication system
- Login-protected views using `@login_required`
- Owner-based access control for property management

🧾 Property & Image Handling

Properties are linked to logged-in owners

Multiple images supported per property

Image uploads handled via request.FILES

Uses ImageField for property images

🎨 Templates & Static Files

App-specific templates inside each app

Shared templates in global templates/ folder

Static files separated into CSS, JS, and images

🛠 Common Django Commands
python manage.py makemigrations
python manage.py migrate
python manage.py runserver
python manage.py createsuperuser
