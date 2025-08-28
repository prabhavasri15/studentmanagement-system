# Student Management System (Django)

Responsive CRUD app for Students, Courses, Departments, and Enrollments.

## Quickstart (Windows PowerShell)

1. Create venv and install deps
```
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

2. Configure DB (optional)
- Default is SQLite. To use MySQL, create a `.env` with:
```
DB_ENGINE=mysql
MYSQL_HOST=127.0.0.1
MYSQL_PORT=3306
MYSQL_DATABASE=sms_db
MYSQL_USER=root
MYSQL_PASSWORD=yourpass
DJANGO_SECRET_KEY=change-me
DEBUG=1
ALLOWED_HOSTS=*
```

3. Initialize DB and run server
```
python manage.py makemigrations
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Open http://127.0.0.1:8000 and login via /accounts/login/ or Django admin at /admin/.

## App Features
- Authenticated dashboard with counts
- CRUD: Students, Courses, Departments, Enrollments
- Bootstrap 5 UI, responsive
- MySQL or SQLite database

## Structure
- `sms/`: project settings and urls
- `core/`: app models, views, urls
- `templates/`: HTML templates
- `static/`: CSS/JS
