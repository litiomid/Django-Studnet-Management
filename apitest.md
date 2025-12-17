# API Testing Guide - Student Management System

This document provides Postman collection examples and testing instructions for the Student Management System API.

## Base URL

```
http://127.0.0.1:8000
```

## Environment Variables

Create a Postman environment with the following variables:

| Variable | Initial Value | Description |
|----------|---------------|-------------|
| `base_url` | `http://127.0.0.1:8000` | API base URL |
| `access_token` | (empty) | JWT access token (auto-populated) |
| `refresh_token` | (empty) | JWT refresh token (auto-populated) |
| `user_id` | (empty) | Current user ID |
| `student_id` | (empty) | Student ID for testing |
| `course_id` | (empty) | Course ID for testing |
| `enrollment_id` | (empty) | Enrollment ID for testing |

## Authentication Setup

### 1. JWT Login

**Request:**
- Method: `POST`
- URL: `{{base_url}}/api/auth/jwt/`
- Headers: `Content-Type: application/json`
- Body (raw JSON):
```json
{
  "email": "admin@example.com",
  "password": "admin123"
}
```

**Tests Script (Postman):**
```javascript
if (pm.response.code === 200) {
    var jsonData = pm.response.json();
    pm.environment.set("access_token", jsonData.access);
    pm.environment.set("refresh_token", jsonData.refresh);
    pm.environment.set("user_id", jsonData.user.id);
}
```

**Expected Response:**
```json
{
  "access": "eyJ0eXAiOiJKV1QiLCJhbGc...",
  "refresh": "eyJ0eXAiOiJKV1QiLCJhbGc...",
  "user": {
    "id": 1,
    "first_name": "Admin",
    "last_name": "User",
    "email": "admin@example.com",
    "role": "admin",
    "created_at": "2024-01-01T00:00:00Z",
    "updated_at": "2024-01-01T00:00:00Z"
  }
}
```

### 2. Refresh Token

**Request:**
- Method: `POST`
- URL: `{{base_url}}/api/auth/jwt/refresh/`
- Headers: `Content-Type: application/json`
- Body (raw JSON):
```json
{
  "refresh": "{{refresh_token}}"
}
```

**Tests Script:**
```javascript
if (pm.response.code === 200) {
    var jsonData = pm.response.json();
    pm.environment.set("access_token", jsonData.access);
}
```

### 3. Verify Token

**Request:**
- Method: `POST`
- URL: `{{base_url}}/api/auth/jwt/verify/`
- Headers: `Content-Type: application/json`
- Body (raw JSON):
```json
{
  "token": "{{access_token}}"
}
```

### 4. Get Current User

**Request:**
- Method: `GET`
- URL: `{{base_url}}/api/auth/me/`
- Headers: 
  - `Authorization: Bearer {{access_token}}`

## User Management

### Register New User

**Request:**
- Method: `POST`
- URL: `{{base_url}}/api/users/register/`
- Headers: `Content-Type: application/json`
- Body (raw JSON):
```json
{
  "first_name": "John",
  "last_name": "Doe",
  "email": "john.doe@example.com",
  "password": "password123",
  "role": "student"
}
```

### List All Users (Admin Only)

**Request:**
- Method: `GET`
- URL: `{{base_url}}/api/users/`
- Headers: 
  - `Authorization: Bearer {{access_token}}`

### Get User Details

**Request:**
- Method: `GET`
- URL: `{{base_url}}/api/users/{{user_id}}/`
- Headers: 
  - `Authorization: Bearer {{access_token}}`

### Update User

**Request:**
- Method: `PUT`
- URL: `{{base_url}}/api/users/{{user_id}}/`
- Headers: 
  - `Authorization: Bearer {{access_token}}`
  - `Content-Type: application/json`
- Body (raw JSON):
```json
{
  "first_name": "John",
  "last_name": "Doe Updated",
  "email": "john.doe@example.com",
  "password": "newpassword123",
  "role": "student"
}
```

## Student Management

### Create Student (Admin Only)

**Request:**
- Method: `POST`
- URL: `{{base_url}}/api/students/`
- Headers: 
  - `Authorization: Bearer {{access_token}}`
  - `Content-Type: application/json`
- Body (raw JSON):
```json
{
  "user_id": 2,
  "student_id": "STU001",
  "major": "Computer Science",
  "entry_year": 2023,
  "status": "active"
}
```

**Tests Script:**
```javascript
if (pm.response.code === 201) {
    var jsonData = pm.response.json();
    pm.environment.set("student_id", jsonData.id);
}
```

### List Students

**Request:**
- Method: `GET`
- URL: `{{base_url}}/api/students/`
- Headers: 
  - `Authorization: Bearer {{access_token}}`

**With Filters:**
- `{{base_url}}/api/students/?major=Computer Science&status=active&entry_year=2023`

### Get Student Details

**Request:**
- Method: `GET`
- URL: `{{base_url}}/api/students/{{student_id}}/`
- Headers: 
  - `Authorization: Bearer {{access_token}}`

### Update Student (Admin Only)

**Request:**
- Method: `PUT`
- URL: `{{base_url}}/api/students/{{student_id}}/`
- Headers: 
  - `Authorization: Bearer {{access_token}}`
  - `Content-Type: application/json`
- Body (raw JSON):
```json
{
  "user_id": 2,
  "student_id": "STU001",
  "major": "Information Technology",
  "entry_year": 2023,
  "status": "active"
}
```

## Teacher Management

### Create Teacher (Admin Only)

**Request:**
- Method: `POST`
- URL: `{{base_url}}/api/teachers/`
- Headers: 
  - `Authorization: Bearer {{access_token}}`
  - `Content-Type: application/json`
- Body (raw JSON):
```json
{
  "user_id": 3,
  "department": "Computer Science",
  "hire_date": "2020-01-15"
}
```

### List Teachers

**Request:**
- Method: `GET`
- URL: `{{base_url}}/api/teachers/`
- Headers: 
  - `Authorization: Bearer {{access_token}}`

## Course Management

### Create Course (Admin Only)

**Request:**
- Method: `POST`
- URL: `{{base_url}}/api/courses/`
- Headers: 
  - `Authorization: Bearer {{access_token}}`
  - `Content-Type: application/json`
- Body (raw JSON):
```json
{
  "title": "Web Programming",
  "code": "CS101",
  "teacher_id": 1,
  "credits": 3,
  "semester": "Fall 2024"
}
```

**Tests Script:**
```javascript
if (pm.response.code === 201) {
    var jsonData = pm.response.json();
    pm.environment.set("course_id", jsonData.id);
}
```

### List Courses

**Request:**
- Method: `GET`
- URL: `{{base_url}}/api/courses/`
- Headers: 
  - `Authorization: Bearer {{access_token}}`

**With Filters:**
- `{{base_url}}/api/courses/?code=CS101&semester=Fall 2024&teacher_id=1`

### Get Course Details

**Request:**
- Method: `GET`
- URL: `{{base_url}}/api/courses/{{course_id}}/`
- Headers: 
  - `Authorization: Bearer {{access_token}}`

## Enrollment Management

### Create Enrollment (Admin Only)

**Request:**
- Method: `POST`
- URL: `{{base_url}}/api/enrollments/`
- Headers: 
  - `Authorization: Bearer {{access_token}}`
  - `Content-Type: application/json`
- Body (raw JSON):
```json
{
  "student_id": 1,
  "course_id": 1,
  "status": "active"
}
```

**Tests Script:**
```javascript
if (pm.response.code === 201) {
    var jsonData = pm.response.json();
    pm.environment.set("enrollment_id", jsonData.id);
}
```

### List Enrollments

**Request:**
- Method: `GET`
- URL: `{{base_url}}/api/enrollments/`
- Headers: 
  - `Authorization: Bearer {{access_token}}`

**With Filters:**
- `{{base_url}}/api/enrollments/?course_id=1&status=active&student_id=1`

## Attendance Management

### Create Attendance Record (Teacher/Admin)

**Request:**
- Method: `POST`
- URL: `{{base_url}}/api/attendance/`
- Headers: 
  - `Authorization: Bearer {{access_token}}`
  - `Content-Type: application/json`
- Body (raw JSON):
```json
{
  "enrollment_id": 1,
  "date": "2024-01-15",
  "present": true
}
```

### List Attendance Records

**Request:**
- Method: `GET`
- URL: `{{base_url}}/api/attendance/`
- Headers: 
  - `Authorization: Bearer {{access_token}}`

**With Filters:**
- `{{base_url}}/api/attendance/?enrollment_id=1&date=2024-01-15`

## Grade Management

### Create Grade (Teacher/Admin)

**Request:**
- Method: `POST`
- URL: `{{base_url}}/api/grades/`
- Headers: 
  - `Authorization: Bearer {{access_token}}`
  - `Content-Type: application/json`
- Body (raw JSON):
```json
{
  "enrollment_id": 1,
  "score": 85
}
```

**Note:** `letter_grade` is automatically calculated based on score.

### List Grades

**Request:**
- Method: `GET`
- URL: `{{base_url}}/api/grades/`
- Headers: 
  - `Authorization: Bearer {{access_token}}`

**With Filters:**
- `{{base_url}}/api/grades/?enrollment_id=1`

### Update Grade (Teacher/Admin)

**Request:**
- Method: `PUT`
- URL: `{{base_url}}/api/grades/1/`
- Headers: 
  - `Authorization: Bearer {{access_token}}`
  - `Content-Type: application/json`
- Body (raw JSON):
```json
{
  "enrollment_id": 1,
  "score": 90
}
```

## cURL Examples

### JWT Login
```bash
curl -X POST http://127.0.0.1:8000/api/auth/jwt/ \
  -H "Content-Type: application/json" \
  -d '{"email": "admin@example.com", "password": "admin123"}'
```

### Get Students (with JWT)
```bash
curl -X GET http://127.0.0.1:8000/api/students/ \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN"
```

### Create Student
```bash
curl -X POST http://127.0.0.1:8000/api/students/ \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "user_id": 2,
    "student_id": "STU001",
    "major": "Computer Science",
    "entry_year": 2023,
    "status": "active"
  }'
```

## Testing Workflow

1. **Setup Environment**
   - Create Postman environment with base_url
   - Set up authentication variables

2. **Authentication**
   - Login to get JWT tokens
   - Verify token is stored in environment

3. **Create Test Data**
   - Register/create users (admin, teacher, student)
   - Create student and teacher profiles
   - Create courses
   - Create enrollments

4. **Test CRUD Operations**
   - Test list endpoints
   - Test create endpoints
   - Test retrieve endpoints
   - Test update endpoints
   - Test delete endpoints (admin only)

5. **Test Permissions**
   - Test admin-only endpoints
   - Test teacher/admin endpoints
   - Test student access to own data
   - Test unauthorized access (should return 403)

6. **Test Validation**
   - Test invalid data (should return 400)
   - Test duplicate entries (should return 400)
   - Test required fields (should return 400)

7. **Test Filters**
   - Test query parameters on list endpoints
   - Verify filtered results

## Error Responses

### 400 Bad Request
```json
{
  "field_name": ["Error message"]
}
```

### 401 Unauthorized
```json
{
  "detail": "Authentication credentials were not provided."
}
```

### 403 Forbidden
```json
{
  "detail": "You do not have permission to perform this action."
}
```

### 404 Not Found
```json
{
  "detail": "Not found."
}
```

## Notes

- All timestamps are in ISO 8601 format (UTC)
- JWT access tokens expire after 60 minutes
- JWT refresh tokens expire after 1 day
- Students can only view their own enrollments, attendance, and grades
- Teachers and admins can view all data
- Only admins can create, update, or delete most resources



