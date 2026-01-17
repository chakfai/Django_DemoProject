# Django Task Manager Demo

A complete Django demo project featuring a task management application with form input and SQLite database.

## Features

✅ **Task Management**
- Create, read, update, delete (CRUD) operations
- Task status tracking (Pending, In Progress, Completed)
- Priority levels (0-10)
- Timestamps (created_at, updated_at)

✅ **Database**
- SQLite database (auto-created)
- Django ORM for database operations
- Built-in migrations system

✅ **Forms**
- Bootstrap-styled form inputs
- Form validation
- Admin interface for data management

✅ **Frontend**
- Responsive Bootstrap 5 UI
- Task list view with filtering
- Task detail view
- Create/Edit task forms
- Admin dashboard

## Project Structure

```
DjangoDemoProject/
├── myproject/              # Project settings
│   ├── settings.py        # Configuration
│   ├── urls.py            # URL routing
│   └── wsgi.py            # WSGI config
├── tasks/                 # Main app
│   ├── models.py          # Database models
│   ├── views.py           # View logic
│   ├── forms.py           # Forms
│   ├── urls.py            # App URLs
│   ├── admin.py           # Admin config
│   ├── templates/
│   │   └── tasks/
│   │       ├── base.html         # Base template
│   │       ├── task_list.html    # List view
│   │       ├── task_form.html    # Create/Edit form
│   │       └── task_detail.html  # Detail view
│   └── migrations/        # Database migrations
├── manage.py              # Django CLI
├── db.sqlite3             # SQLite database
├── requirements.txt       # Python dependencies
└── .venv/                 # Virtual environment
```

## Setup Instructions

### 1. Activate Virtual Environment
```powershell
.venv\bin\Activate.ps1
```

### 2. Install Dependencies
```powershell
pip install -r requirements.txt
```
Or manually:
```powershell
pip install django
```

### 3. Create Database & Run Migrations
```powershell
python manage.py migrate
```

### 4. Create Superuser (Admin Account)
```powershell
python manage.py createsuperuser
```
Follow the prompts to create an admin account.

### 5. Run Development Server
```powershell
python manage.py runserver
```

The server will start at `http://127.0.0.1:8000/`

## Access the Application

### User Interface
- **Task List:** http://127.0.0.1:8000/
- **Create Task:** http://127.0.0.1:8000/task/new/
- **Admin Panel:** http://127.0.0.1:8000/admin/

### Database
- SQLite database: `db.sqlite3`
- No additional setup needed!

## API Endpoints

| Method | URL | Description |
|--------|-----|-------------|
| GET | `/` | View all tasks |
| GET | `/task/<id>/` | View task details |
| GET | `/task/new/` | Create task form |
| POST | `/task/new/` | Submit new task |
| GET | `/task/<id>/edit/` | Edit task form |
| POST | `/task/<id>/edit/` | Submit task update |
| POST | `/task/<id>/delete/` | Delete task |
| GET/POST | `/admin/` | Admin dashboard |

## Models

### Task Model
```python
class Task(models.Model):
    title           CharField(max_length=200)
    description     TextField(blank=True, null=True)
    status          CharField(choices=['pending', 'in_progress', 'completed'])
    priority        IntegerField(0-10)
    created_at      DateTimeField(auto_now_add=True)
    updated_at      DateTimeField(auto_now=True)
```

## Admin Interface Features
- List all tasks with filtering
- Search by title or description
- Edit task details
- View timestamps
- Bulk operations

## Common Commands

```powershell
# Create a new app
python manage.py startapp app_name

# Create migrations for changes
python manage.py makemigrations

# Apply migrations
python manage.py migrate

# Create superuser
python manage.py createsuperuser

# Clear database and start fresh
python manage.py flush

# Open Python shell with Django context
python manage.py shell

# Collect static files (production)
python manage.py collectstatic
```

## Troubleshooting

**Issue:** Port 8000 already in use
```powershell
python manage.py runserver 8001
```

**Issue:** Database locked
- Delete `db.sqlite3` and run migrations again

**Issue:** Static files not loading
```powershell
python manage.py collectstatic --noinput
```

## Next Steps

To extend this project:
1. Add user authentication
2. Implement task assignments
3. Add task categories/tags
4. Create API endpoints (Django REST Framework)
5. Add task reminders/notifications
6. Deploy to production (Heroku, PythonAnywhere, AWS)

## Technologies Used
- **Framework:** Django 6.0.1
- **Database:** SQLite3
- **Frontend:** Bootstrap 5
- **Python:** 3.12.7

## License
Free to use and modify!

Happy coding! 🚀
