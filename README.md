# Employee Management System

A Django application for managing employee records through a browser-based interface or a REST API.

## Features

- Create, view, update, and delete employee records.
- Store each employee's name, unique email address, department, and salary.
- Browse and manage employee records in the Django admin.
- Access employee data through Django REST Framework endpoints.

## Requirements

- Python 3.14
- Django 6.1.4
- Django REST Framework 3.18.3

## Setup

Run these commands from the repository root in PowerShell:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install Django==6.1.4 djangorestframework==3.18.3
Set-Location .\employee_project
python manage.py migrate
```

If PowerShell prevents activation, you can invoke the environment's Python directly:

```powershell
.\.venv\Scripts\python.exe .\employee_project\manage.py migrate
```

## Run the application

From `employee_project`, start Django's development server:

```powershell
python manage.py runserver
```

Open [http://127.0.0.1:8000/](http://127.0.0.1:8000/). The home page redirects to the employee directory.

## Web pages

| Page | URL |
| --- | --- |
| Employee directory | `/employees/` |
| Add employee | `/employees/add/` |
| Edit employee | `/employees/edit/<id>/` |
| Delete employee | `/employees/delete/<id>/` |
| Django admin | `/admin/` |

Employee records have four fields: `name`, `email`, `department`, and `salary`. Email addresses must be unique.

## REST API

All API responses and request bodies use JSON.

| Method | URL | Purpose |
| --- | --- | --- |
| `GET` | `/api/employees/` | List employees |
| `POST` | `/api/employees/` | Create an employee |
| `GET` | `/api/employees/<id>/` | Retrieve an employee |
| `PUT` | `/api/employees/<id>/` | Replace an employee |
| `PATCH` | `/api/employees/<id>/` | Update selected employee fields |
| `DELETE` | `/api/employees/<id>/` | Delete an employee |

Example request body:

```json
{
  "name": "Alex Morgan",
  "email": "alex@example.com",
  "department": "Engineering",
  "salary": "75000.00"
}
```

## Database

The project uses SQLite. The database file is `employee_project/empdb`, and Django migrations manage its schema.

## Checks and tests

Run these from `employee_project`:

```powershell
python manage.py check
python manage.py makemigrations --check --dry-run
python manage.py test employees
```

## Development and security

The checked-in settings are for local development: debug mode is enabled, and the REST API does not require authentication by default. Before deployment, configure a private secret key, disable debug mode, set appropriate allowed hosts and API permissions, and follow Django's deployment checklist.
