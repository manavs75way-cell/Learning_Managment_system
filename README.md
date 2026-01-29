# LMS Backend API

A Learning Management System (LMS) backend built with FastAPI, featuring user authentication, course management, enrollments, modules, and progress tracking.

## Features

- **Authentication & Authorization**
  - User registration (Student/Instructor roles)
  - JWT-based authentication
  - Role-based access control (RBAC)

- **User Management**
  - Get current user profile
  - Role-specific endpoints

- **Course Management**
  - Create, update, and delete courses (Instructor only)
  - Publish courses
  - List instructor's courses
  - Browse published courses (Student)

- **Enrollments**
  - Students can enroll in published courses
  - Duplicate enrollment prevention

- **Modules**
  - Create course modules with video/text content (Instructor only)
  - Ordered module structure

- **Progress Tracking**
  - Mark modules as complete (Student)
  - Track course completion percentage

## Tech Stack

- **Framework**: FastAPI
- **Database**: SQLite with SQLAlchemy (async)
- **Authentication**: JWT with passlib + bcrypt
- **Migrations**: Alembic
- **Validation**: Pydantic

## Installation

1. **Clone the repository**
   ```bash
   cd assesment1
   ```

2. **Create virtual environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Run database migrations**
   ```bash
   alembic upgrade head
   ```

5. **Start the server**
   ```bash
   python -m uvicorn app.main:app --reload
   ```

The API will be available at `http://localhost:8000`

## API Documentation

Once the server is running, visit:
- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

## Project Structure

```
app/
├── api/
│   └── v1/
│       ├── auth.py          # Authentication endpoints
│       ├── users.py         # User management
│       ├── courses.py       # Course CRUD
│       ├── enrollments.py   # Enrollment management
│       ├── modules.py       # Module management
│       └── progress.py      # Progress tracking
├── core/
│   ├── config.py           # App configuration
│   ├── security.py         # JWT & password hashing
│   └── dependencies.py     # Dependency injection
├── db/
│   ├── base.py            # SQLAlchemy Base
│   ├── session.py         # Database session
│   └── models/            # Database models
│       ├── user.py
│       ├── course.py
│       ├── enrollment.py
│       ├── module.py
│       └── progress.py
├── schemas/               # Pydantic schemas
│   ├── user.py
│   ├── course.py
│   └── module.py
├── services/             # Business logic
│   ├── auth_service.py
│   ├── course_service.py
│   ├── enrollment_service.py
│   ├── module_service.py
│   └── progress_service.py
└── main.py              # Application entry point
```

## API Endpoints

### Authentication
- `POST /auth/register` - Register new user
- `POST /auth/login` - Login and get JWT token

### Users
- `GET /users/me` - Get current user profile
- `GET /users/instructor-only` - Instructor-only endpoint

### Courses
- `POST /courses/` - Create course (Instructor)
- `GET /courses/my-courses` - Get instructor's courses
- `GET /courses/` - List published courses (Student)
- `GET /courses/{id}` - Get course details
- `PATCH /courses/{id}` - Update course (Instructor)
- `DELETE /courses/{id}` - Delete course (Instructor)
- `POST /courses/{id}/publish` - Publish course (Instructor)

### Enrollments
- `POST /enrollments/{course_id}` - Enroll in course (Student)

### Modules
- `POST /courses/{course_id}/modules` - Create module (Instructor)

### Progress
- `POST /progress/modules/{module_id}/complete` - Mark module complete (Student)
- `GET /progress/courses/{course_id}` - Get course progress (Student)

## Environment Variables

Create a `.env` file in the root directory:

```env
DATABASE_URL=sqlite+aiosqlite:///./lms.db
JWT_SECRET=your-secret-key-here
JWT_ALGORITHM=HS256
```

## Database Migrations

Create a new migration:
```bash
alembic revision --autogenerate -m "description"
```

Apply migrations:
```bash
alembic upgrade head
```

Rollback:
```bash
alembic downgrade -1
```

## Development

The server runs with auto-reload enabled in development mode. Any code changes will automatically restart the server.

## License

MIT
