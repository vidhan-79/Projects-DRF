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

## Testing the API with Postman

Start the Django development server using the setup instructions above. Use a fresh test account so the first task number is 1.

### 1. Configure Postman

- Create a collection named **Todo REST API**.
- In the collection's Variables tab, add `base_url` with value `http://127.0.0.1:8000`, and an empty `token` variable.
- For requests with JSON bodies, select **Body > raw > JSON**. Postman will set `Content-Type: application/json`.
- Keep the trailing slash on each endpoint.

### 2. Register a user

**POST** `{{base_url}}/auth/register/`

Select **Authorization > No Auth**.

```json
{
    "username": "demo_user",
    "password": "DemoPass123!"
}
```

Expected: **201 Created**

```json
{
    "message": "User registered successfully."
}
```

Use a different username if the account already exists. These credentials are for local testing only.

### 3. Log in and obtain a token

**POST** `{{base_url}}/auth/login/`

Select **Authorization > No Auth** and send the same username and password as JSON.

Expected: **200 OK**

```json
{
    "token": "<your-generated-token>"
}
```

Copy the actual token into the collection's `token` variable. Alternatively, add this script under **Scripts > Post-response** on the login request:

```javascript
pm.test("Login successful", function () {
    pm.response.to.have.status(200);
    pm.collectionVariables.set("token", pm.response.json().token);
});
```

### 4. Configure authentication for protected requests

For each task request and logout, select **Authorization > API Key** and enter:

| Setting | Value |
|---|---|
| Key | Authorization |
| Value | `Token {{token}}` |
| Add to | Header |

Alternatively, set the same header manually in the Headers tab with Authorization set to No Auth. Do not use Bearer Token: this API expects the `Token` prefix.

### 5. Create a task

**POST** `{{base_url}}/todos/`

```json
{
    "title": "Learn Django REST Framework",
    "description": "Practice serializers and generic API views",
    "completed": false
}
```

Expected: **201 Created**, with a response containing `task_number`, title, description, completed and created_at. Save the returned task number for the following requests. The examples below assume it is 1.

### 6. Retrieve and update tasks

Keep the authentication header configured for every request.

| Method | URL | Expected status |
|---|---|---|
| GET | `{{base_url}}/todos/` | 200 OK (list of your tasks) |
| GET | `{{base_url}}/todos/1/` | 200 OK (one task) |
| PUT | `{{base_url}}/todos/1/` | 200 OK (full update) |
| PATCH | `{{base_url}}/todos/1/` | 200 OK (partial update) |

For PUT, send:

```json
{
    "title": "Learn DRF",
    "description": "Complete API practice",
    "completed": false
}
```

For PATCH, send:

```json
{
    "completed": true
}
```

GET requests do not need a body.

### 7. Verify user isolation

Before deleting the first task, create a second task under the first account. Register a different account (for example, `demo_user_2`), log in, and use its token instead. Save the first token separately if needed.

- Create a task as the second user: its task number should be 1.
- GET `{{base_url}}/todos/`: only the second user's tasks should appear.
- GET `{{base_url}}/todos/1/`: should return the second user's own first task.
- GET, PATCH or DELETE `{{base_url}}/todos/2/`: should return **404 Not Found** if the second user has no task 2.

### 8. Delete a task

**DELETE** `{{base_url}}/todos/1/`

Expected: **204 No Content**, with an empty response body. A subsequent GET for the same task should return **404 Not Found**. Creating another task will not reuse the deleted number.

### 9. Log out and verify token invalidation

**POST** `{{base_url}}/auth/logout/`

Include the current authentication token; no body is required.

Expected: **200 OK**

```json
{
    "message": "Logged out successfully."
}
```

Try GET `{{base_url}}/todos/` again with the old token. Expected: **401 Unauthorized**. A request without any token should also return 401. Log in again to obtain a valid token.

### Automated tests

From the directory containing manage.py, run:

```bash
python manage.py test api
```

The included tests cover independent task numbering, access isolation, non-reuse of deleted numbers and read-only task identifiers.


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
- Expanded automated API test coverage
- Swagger/OpenAPI documentation
- PostgreSQL integration
- Production deployment

## Author

**Vidhan**
GitHub: https://github.com/vidhan-79


## User-specific task numbers

Each user receives task numbers starting at 1. The API returns `task_number` and uses it in detail URLs such as `/todos/1/`. Internal database primary keys remain globally unique. Numbers are not reused after deletion. Existing tasks are numbered by creation ID during migration. Run `python manage.py migrate` after upgrading. Run `python manage.py test api` to check numbering and access isolation.
