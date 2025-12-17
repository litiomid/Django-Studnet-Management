# Django REST API - Student Management System

A comprehensive university-level Django REST API for a student management system designed for Information Technology (IT) curriculum course presentation (Web Programming 1). This project demonstrates clean architecture, REST principles, validation, permissions, and multiple authentication methods.

## 🎯 Project Overview

This system manages students, instructors, courses, enrollments, attendance, and grading with role-based access control. It supports multiple authentication methods including JWT, Token, Session, and Basic authentication.

## 🛠️ Tech Stack

- **Language**: Python 3.12+
- **Framework**: Django 5.2.8
- **API Framework**: Django REST Framework 3.16.1
- **Authentication**: 
  - djangorestframework-simplejwt 5.3.1 (JWT)
  - DRF Token Authentication
  - Session Authentication
  - Basic Authentication
- **Database**: SQLite (default, can switch to PostgreSQL/MySQL)
- **Server**: Django runserver (development)

## 📋 Features

- **User Management**: UserProfile with role-based access (admin, teacher, student)
- **Student Management**: Student profiles with ID, major, entry year, and status
- **Teacher Management**: Teacher profiles with department and hire date
- **Course Management**: Courses with codes, credits, and semester tracking
- **Enrollment System**: Student-course enrollment with status tracking
- **Attendance Tracking**: Date-based attendance records
- **Grading System**: Score-based grading with automatic letter grade calculation
- **Authentication**: Multiple authentication methods (JWT, Token, Session, Basic)
- **Permissions**: Custom permission classes for role-based access control
- **Validation**: Field-level and object-level validations
- **Admin Panel**: Customized Django admin with filters and password management

## 📁 Project Structure

```
student_management/
├── core/                    # Django project settings
│   ├── settings.py          # Project configuration
│   ├── urls.py              # Main URL routing
│   ├── wsgi.py
│   └── asgi.py
├── users/                   # User management app
│   ├── models.py            # UserProfile model
│   ├── serializers.py       # User serializers
│   ├── views.py             # ViewSet views
│   ├── views_generic.py     # Generic API views
│   ├── views_auth.py        # Authentication views
│   ├── permissions.py       # Custom permissions
│   ├── authentication.py    # Custom authentication
│   ├── admin.py             # Admin customization
│   └── urls.py              # User URLs
├── students/                # Student management app
│   ├── models.py            # Student, Teacher models
│   ├── serializers.py       # Student/Teacher serializers
│   ├── views.py             # ViewSet views
│   ├── views_generic.py     # Generic API views
│   ├── admin.py             # Admin customization
│   └── urls.py              # Student URLs
├── courses/                 # Course management app
│   ├── models.py            # Course, Enrollment, Attendance, Grade models
│   ├── serializers.py       # Course serializers
│   ├── views.py             # ViewSet views
│   ├── views_generic.py     # Generic API views
│   ├── admin.py             # Admin customization
│   └── urls.py              # Course URLs
├── requirements.txt         # Python dependencies
├── manage.py                # Django management script
└── README.md                # This file
```

## 🚀 Setup Instructions

### Prerequisites

- Python 3.12 or higher
- pip (Python package manager)

### Installation Steps

1. **Clone or navigate to the project directory:**
   ```bash
   cd C:\Users\Golchin\Desktop\Project
   ```

2. **Create and activate virtual environment:**
   ```bash
   # Windows
   python -m venv .venv
   .\.venv\Scripts\Activate.ps1
   
   # Linux/Mac
   python3 -m venv .venv
   source .venv/bin/activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Run migrations:**
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```

5. **Create superuser (optional, for admin access):**
   ```bash
   python manage.py createsuperuser
   ```
   Note: Since we're using a custom UserProfile model, you'll need to create an admin user through the API or Django shell.

6. **Run the development server:**
   ```bash
   python manage.py runserver
   ```

7. **Access the API:**
   - API Base URL: `http://127.0.0.1:8000/api/`
   - Admin Panel: `http://127.0.0.1:8000/admin/`

## 📚 API Endpoints

### Authentication Endpoints

| Method | Endpoint | Description | Auth Required |
|--------|----------|-------------|---------------|
| POST | `/api/auth/jwt/` | JWT login | No |
| POST | `/api/auth/jwt/refresh/` | Refresh JWT token | No |
| POST | `/api/auth/jwt/verify/` | Verify JWT token | No |
| GET | `/api/auth/me/` | Get current user | Yes |

### User Management

| Method | Endpoint | Description | Auth Required | Permission |
|--------|----------|-------------|---------------|------------|
| GET | `/api/users/` | List all users | Yes | Admin |
| POST | `/api/users/` | Create user | Yes | Admin |
| GET | `/api/users/{id}/` | Get user details | Yes | Admin/Owner |
| PUT | `/api/users/{id}/` | Update user | Yes | Admin/Owner |
| DELETE | `/api/users/{id}/` | Delete user | Yes | Admin |
| POST | `/api/users/register/` | Register new user | No | Public |

### Student Management

| Method | Endpoint | Description | Auth Required | Permission |
|--------|----------|-------------|---------------|------------|
| GET | `/api/students/` | List students | Yes | Teacher/Admin |
| POST | `/api/students/` | Create student | Yes | Admin |
| GET | `/api/students/{id}/` | Get student details | Yes | Teacher/Admin |
| PUT | `/api/students/{id}/` | Update student | Yes | Admin |
| DELETE | `/api/students/{id}/` | Delete student | Yes | Admin |

**Query Parameters:**
- `major`: Filter by major
- `status`: Filter by status (active, inactive, graduated)
- `entry_year`: Filter by entry year

### Teacher Management

| Method | Endpoint | Description | Auth Required | Permission |
|--------|----------|-------------|---------------|------------|
| GET | `/api/teachers/` | List teachers | Yes | Teacher/Admin |
| POST | `/api/teachers/` | Create teacher | Yes | Admin |
| GET | `/api/teachers/{id}/` | Get teacher details | Yes | Teacher/Admin |
| PUT | `/api/teachers/{id}/` | Update teacher | Yes | Admin |
| DELETE | `/api/teachers/{id}/` | Delete teacher | Yes | Admin |

### Course Management

| Method | Endpoint | Description | Auth Required | Permission |
|--------|----------|-------------|---------------|------------|
| GET | `/api/courses/` | List courses | Yes | Teacher/Admin |
| POST | `/api/courses/` | Create course | Yes | Admin |
| GET | `/api/courses/{id}/` | Get course details | Yes | Teacher/Admin |
| PUT | `/api/courses/{id}/` | Update course | Yes | Admin |
| DELETE | `/api/courses/{id}/` | Delete course | Yes | Admin |

**Query Parameters:**
- `code`: Filter by course code
- `semester`: Filter by semester
- `teacher_id`: Filter by teacher ID

### Enrollment Management

| Method | Endpoint | Description | Auth Required | Permission |
|--------|----------|-------------|---------------|------------|
| GET | `/api/enrollments/` | List enrollments | Yes | Teacher/Admin (Students see own) |
| POST | `/api/enrollments/` | Create enrollment | Yes | Admin |
| GET | `/api/enrollments/{id}/` | Get enrollment details | Yes | Teacher/Admin |
| PUT | `/api/enrollments/{id}/` | Update enrollment | Yes | Admin |
| DELETE | `/api/enrollments/{id}/` | Delete enrollment | Yes | Admin |

**Query Parameters:**
- `course_id`: Filter by course
- `student_id`: Filter by student
- `status`: Filter by status (active, dropped, completed)

### Attendance Management

| Method | Endpoint | Description | Auth Required | Permission |
|--------|----------|-------------|---------------|------------|
| GET | `/api/attendance/` | List attendance records | Yes | Teacher/Admin (Students see own) |
| POST | `/api/attendance/` | Create attendance record | Yes | Teacher/Admin |

**Query Parameters:**
- `enrollment_id`: Filter by enrollment
- `date`: Filter by date

### Grade Management

| Method | Endpoint | Description | Auth Required | Permission |
|--------|----------|-------------|---------------|------------|
| GET | `/api/grades/` | List grades | Yes | Teacher/Admin (Students see own) |
| POST | `/api/grades/` | Create grade | Yes | Teacher/Admin |
| GET | `/api/grades/{id}/` | Get grade details | Yes | Teacher/Admin (Students see own) |
| PUT | `/api/grades/{id}/` | Update grade | Yes | Teacher/Admin |

**Query Parameters:**
- `enrollment_id`: Filter by enrollment

## 🔐 Authentication

### JWT Authentication (Recommended)

1. **Login to get tokens:**
   ```bash
   curl -X POST http://127.0.0.1:8000/api/auth/jwt/ \
     -H "Content-Type: application/json" \
     -d '{"email": "user@example.com", "password": "password123"}'
   ```

2. **Use access token in requests:**
   ```bash
   curl -X GET http://127.0.0.1:8000/api/students/ \
     -H "Authorization: Bearer <access_token>"
   ```

3. **Refresh token:**
   ```bash
   curl -X POST http://127.0.0.1:8000/api/auth/jwt/refresh/ \
     -H "Content-Type: application/json" \
     -d '{"refresh": "<refresh_token>"}'
   ```

### Token Authentication

Token authentication is also supported. Use the DRF token authentication endpoint.

### Session Authentication

For browser-based access, session authentication is available.

## 🔒 Permissions

### Custom Permission Classes

- **IsAdminOnly**: Only admin users can access
- **IsTeacherOrAdmin**: Teachers and admins can access
- **IsStudentOwner**: Students can only access their own data
- **IsOwnerOrReadOnly**: Owners can edit, others can read

### Default Permission

All endpoints require authentication by default (`IsAuthenticated`).

## ✅ Validation

### Field-Level Validation

- Email uniqueness (UserProfile)
- Password length >= 8 characters
- Student ID uniqueness
- Course code uniqueness
- Grade score between 0 and 100

### Object-Level Validation

- Enrollment must be unique per student-course combination
- Attendance date cannot be in the future
- Entry year must be between 1900 and 2100

## 🎨 Admin Panel

Access the admin panel at `http://127.0.0.1:8000/admin/`

### Features

- **UserProfile Admin**: Custom password management with confirmation
- **Student Admin**: Filters by major, status, entry_year
- **Course Admin**: Filters/search by code, semester
- **Enrollment Admin**: Filters by course, status

## 📝 Example API Usage

### Create a User (Registration)

```bash
curl -X POST http://127.0.0.1:8000/api/users/register/ \
  -H "Content-Type: application/json" \
  -d '{
    "first_name": "John",
    "last_name": "Doe",
    "email": "john@example.com",
    "password": "password123",
    "role": "student"
  }'
```

### Create a Student

```bash
curl -X POST http://127.0.0.1:8000/api/students/ \
  -H "Authorization: Bearer <access_token>" \
  -H "Content-Type: application/json" \
  -d '{
    "user_id": 1,
    "student_id": "STU001",
    "major": "Computer Science",
    "entry_year": 2023,
    "status": "active"
  }'
```

### Create a Course

```bash
curl -X POST http://127.0.0.1:8000/api/courses/ \
  -H "Authorization: Bearer <access_token>" \
  -H "Content-Type: application/json" \
  -d '{
    "title": "Web Programming",
    "code": "CS101",
    "teacher_id": 1,
    "credits": 3,
    "semester": "Fall 2024"
  }'
```

## 🧪 Testing

See `apitest.md` for detailed Postman collection examples and testing instructions.

## 📖 Models

### UserProfile
- `first_name`, `last_name`, `email` (unique), `password` (hashed), `role` (admin/teacher/student), timestamps

### Student
- `user` (FK UserProfile), `student_id` (unique), `major`, `entry_year`, `status` (active/inactive/graduated), timestamps

### Teacher
- `user` (FK UserProfile), `department`, `hire_date`, timestamps

### Course
- `title`, `code` (unique), `teacher` (FK Teacher), `credits`, `semester`, timestamps

### Enrollment
- `student` (FK Student), `course` (FK Course), `enrolled_at`, `status` (active/dropped/completed), timestamps

### Attendance
- `enrollment` (FK Enrollment), `date`, `present` (boolean), timestamps

### Grade
- `enrollment` (FK Enrollment), `score` (0-100), `letter_grade` (auto-calculated), timestamps

## 🎓 Academic Context

This project is designed for university-level coursework in Web Programming 1 (IT curriculum). It emphasizes:

- Clean architecture and separation of concerns
- RESTful API design principles
- Authentication and authorization patterns
- Data validation and error handling
- Django best practices
- API documentation and testing

## 📄 License

This project is created for academic purposes.

## 🤝 Contributing

This is an academic project. For questions or improvements, please refer to your course instructor.

---

**Note**: This is a development server setup. For production deployment, additional security measures and configurations are required.



