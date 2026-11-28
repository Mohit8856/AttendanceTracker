# SmartAttend – API Documentation

## 1. Introduction

This document describes the REST API endpoints used by the SmartAttend application.

The backend is developed using Python and FastAPI.

The API allows the Flutter mobile application to communicate with the backend for authentication, student registration, face recognition, attendance management, and report generation.

## 2. Base URL

Development server:

http://127.0.0.1:8000

API documentation:

http://127.0.0.1:8000/docs

Note: When using a physical mobile phone, replace 127.0.0.1 with the development computer's accessible local network IP address.

## 3. Authentication APIs

### 3.1 Teacher Login

**Endpoint:**
POST /api/auth/login

**Description:**
Authenticates a teacher using their email and password.

**Request Body:**

```json
{
  "email": "teacher@example.com",
  "password": "your_password"
}
```

**Expected Response:**

```json
{
  "message": "Login successful",
  "access_token": "example_token",
  "token_type": "bearer"
}
```

## 4. Student Management APIs

### 4.1 Register Student

**Endpoint:**
POST /api/students/register

**Description:**
Registers a new student and stores their facial embedding after processing the submitted facial data.

**Request Body:**

```json
{
  "name": "Rahul Sharma",
  "enrollment_number": "10101",
  "class_id": 1
}
```

The facial data will be submitted through the appropriate image upload or registration workflow.

**Expected Response:**

```json
{
  "message": "Student registered successfully",
  "student_id": 1
}
```

### 4.2 Get All Students

**Endpoint:**
GET /api/students/

**Description:**
Returns the registered student list.

**Expected Response:**

```json
{
  "students": [
    {
      "student_id": 1,
      "name": "Rahul Sharma",
      "enrollment_number": "10101",
      "class_id": 1
    }
  ]
}
```

### 4.3 Get Student by ID

**Endpoint:**
GET /api/students/{student_id}

**Description:**
Returns information about a specific student.

### 4.4 Delete Student

**Endpoint:**
DELETE /api/students/{student_id}

**Description:**
Deletes a student record and associated biometric data according to the retention policy.

## 5. Face Recognition APIs

### 5.1 Recognize Faces

**Endpoint:**
POST /api/recognition/recognize

**Description:**
Processes an uploaded camera frame and identifies registered students.

**Request:**
Multipart image upload.

**Expected Response:**

```json
{
  "recognized_students": [
    {
      "student_id": 1,
      "name": "Rahul Sharma",
      "enrollment_number": "10101",
      "confidence": 0.94
    }
  ],
  "unknown_faces": 1
}
```

Note: The confidence value is an illustrative model score. Actual recognition thresholds will be calibrated and tested.

## 6. Attendance APIs

### 6.1 Start Attendance Session

**Endpoint:**
POST /api/attendance/start

**Description:**
Creates a new attendance session for a selected class and subject.

**Request Body:**

```json
{
  "class_id": 1,
  "subject_id": 1
}
```

**Expected Response:**

```json
{
  "message": "Attendance session started",
  "session_id": 101
}
```

### 6.2 Mark Attendance

**Endpoint:**
POST /api/attendance/mark

**Description:**
Marks an identified student as present in the active attendance session.

**Request Body:**

```json
{
  "session_id": 101,
  "student_id": 1,
  "status": "present"
}
```

**Expected Response:**

```json
{
  "message": "Attendance marked successfully",
  "student_id": 1,
  "status": "present"
}
```

Duplicate attendance records must be prevented using the session ID and student ID.

### 6.3 Get Present Students

**Endpoint:**
GET /api/attendance/{session_id}/present

**Description:**
Returns students marked present in a particular attendance session.

### 6.4 Get Absent Students

**Endpoint:**
GET /api/attendance/{session_id}/absent

**Description:**
Returns students who have not been identified or marked present in the selected session.

The absent list is provisional until the teacher confirms the attendance session.

### 6.5 Get Attendance Summary

**Endpoint:**
GET /api/attendance/{session_id}/summary

**Description:**
Returns attendance statistics.

**Expected Response:**

```json
{
  "total_students": 60,
  "present_students": 48,
  "absent_students": 12,
  "attendance_percentage": 80
}
```

### 6.6 Confirm Attendance

**Endpoint:**
POST /api/attendance/{session_id}/confirm

**Description:**
Confirms the reviewed attendance session and finalizes its records.

## 7. Attendance History APIs

### 7.1 Get Student Attendance History

**Endpoint:**
GET /api/attendance/student/{student_id}

**Description:**
Returns the attendance history of a particular student.

### 7.2 Get Class Attendance History

**Endpoint:**
GET /api/attendance/class/{class_id}

**Description:**
Returns historical attendance records for a class.

## 8. Reports APIs

### 8.1 Generate PDF Report

**Endpoint:**
GET /api/reports/{session_id}/pdf

**Description:**
Generates a PDF attendance report.

### 8.2 Generate Excel Report

**Endpoint:**
GET /api/reports/{session_id}/excel

**Description:**
Generates an Excel attendance report.

## 9. HTTP Status Codes

| Status Code | Description |
|---|---|
| 200 | Request successful |
| 201 | Resource created |
| 400 | Invalid request |
| 401 | Authentication required |
| 403 | Access forbidden |
| 404 | Resource not found |
| 409 | Duplicate or conflicting record |
| 422 | Validation error |
| 500 | Internal server error |

## 10. Security

- Authentication will use secure access tokens.
- Protected endpoints will require authentication.
- Passwords will never be stored in plain text.
- Uploaded images and biometric information will be handled securely.
- API requests will be validated.
- Only authorized teachers and administrators can manage attendance.

## 11. Development Note

This document defines the planned API contract for SmartAttend.

The endpoints and example responses are specifications, not implemented functionality. Actual request schemas, authentication behavior, and response structures will be finalized as the backend is developed.