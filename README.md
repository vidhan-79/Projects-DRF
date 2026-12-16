# Todo Management REST API

A multi-user Todo Management REST API built using Django and Django REST Framework (DRF). The project demonstrates backend development fundamentals, RESTful API design, token-based authentication, database relationships, and user-specific data access.

## Project Overview

This project provides a backend system where users can register, authenticate, and manage their personal tasks through REST API endpoints.

Each authenticated user can access and manage only their own tasks, ensuring data isolation between users.

The project was developed to gain practical experience in building authenticated REST APIs using Django REST Framework.

## Features

- User registration and login
- Token-based authentication
- User logout and token invalidation
- Create, retrieve, update, and delete tasks
- Task completion tracking
- Automatic task creation timestamps
- User-specific task management
- Protected API endpoints
- Django ORM integration

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Programming language |
| Django | Backend framework |
| Django REST Framework | REST API development |
| SQLite | Database |
| Token Authentication | User authentication |
| Django ORM | Database operations |
| Git & GitHub | Version control |

## API Endpoints

### Authentication

| Method | Endpoint | Description |
|---|---|---|
| POST | `/auth/register/` | Register a new user |
| POST | `/auth/login/` | Obtain authentication token |
| POST | `/auth/logout/` | Invalidate authentication token |

### Task Management

| Method | Endpoint | Description |
|---|---|---|
| GET | `/todos/` | Retrieve all personal tasks |
| POST | `/todos/` | Create a new task |
| GET | `/todos/<task_number>/` | Retrieve a specific task |
| PUT | `/todos/<task_number>/` | Update a task |
| PATCH | `/todos/<task_number>/` | Partially update a task |
| DELETE | `/todos/<task_number>/` | Delete a task |

## Project Structure

```text
Projects-DRF/
└── Todos/
    ├── manage.py
    ├── Todos/
    │   ├── settings.py
    │   └── urls.py
    ├── api/
    │   ├── models.py
    │   ├── serializers.py
    │   ├── views.py
    │   ├── urls.py
    │   └── migrations/
    └── user_auth/
        ├── serializer.py
        ├── views.py
        └── urls.py
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/vidhan-79/Projects-DRF.git
cd Projects-DRF/Todos
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate the virtual environment on Windows:

```bash
venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install django djangorestframework
```

### 4. Apply database migrations

```bash
python manage.py migrate
```

### 5. Start the development server

```bash
python manage.py runserver
```

The API will be available at `http://127.0.0.1:8000/`.

## Authentication
(Use Postman)
The API uses Django REST Framework's Token Authentication.

After registering and logging in, include the authentication token in the request header when accessing protected endpoints.

```http
Authorization: Token YOUR_AUTH_TOKEN
```

## Example API Request

Create a task using `POST /todos/`:

```json
{
    "title": "Learn Django REST Framework",
    "description": "Practice serializers and generic API views",
    "completed": false
}
```

## Database Design

The application uses a one-to-many relationship between users and tasks.

- One user can have multiple tasks.
- Each task belongs to one user.
- Deleting a user also deletes their associated tasks.

## Technical Concepts Demonstrated

- RESTful API architecture
- Model serialization and deserialization
- Class-based generic API views
- Authentication and permissions
- Foreign key relationships
- Queryset filtering
- CRUD operations
- Separation of application responsibilities

## Future Improvements

- Task priorities and categories
- Due dates and reminders
- Search, filtering, and pagination
- Automated API testing
- Swagger/OpenAPI documentation
- PostgreSQL integration
- Production deployment

## Author

**Vidhan**
GitHub: https://github.com/vidhan-79


## User-specific task numbers

Each user receives task numbers starting at 1. The API returns `task_number` and uses it in detail URLs such as `/todos/1/`. Internal database primary keys remain globally unique. Numbers are not reused after deletion. Existing tasks are numbered by creation ID during migration. Run `python manage.py migrate` after upgrading. Run `python manage.py test api` to check numbering and access isolation.
