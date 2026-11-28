# SmartAttend – System Architecture

## 1. Overview

SmartAttend follows a modular client-server architecture.

The system consists of four major components:

1. Mobile Application
2. Backend API
3. Face Recognition Engine
4. Database

Each component has a separate responsibility and communicates with the other components to provide automated attendance functionality.

## 2. Architecture Components

### 2.1 Mobile Application

Technology: Flutter and Dart

Responsibilities:
- Teacher login and authentication.
- Student registration interface.
- Class and subject selection.
- Mobile camera integration.
- Live attendance interface.
- Display present and absent students.
- Attendance history and reports.

### 2.2 Backend API

Technology: Python and FastAPI

Responsibilities:
- Handle mobile application requests.
- Authenticate teachers.
- Manage student information.
- Communicate with the face recognition engine.
- Process attendance requests.
- Generate attendance summaries.
- Communicate with the database.

### 2.3 Face Recognition Engine

Technology: Python, OpenCV and InsightFace

Responsibilities:

**Face Detection**
- Detect faces from camera frames.
- Identify face locations.
- Extract individual face regions.

**Face Encoding**
- Generate numerical facial embeddings.
- Represent individual facial characteristics.

**Face Matching**
- Compare detected facial embeddings with registered embeddings.
- Identify matching students.
- Reject uncertain matches.

**Liveness Detection**
- Perform additional checks to reduce photograph and screen-based spoofing attempts.

### 2.4 Database

Technology: SQLite initially

The database stores:

- Student information.
- Teacher information.
- Facial embeddings.
- Class information.
- Subject information.
- Attendance sessions.
- Attendance records.

## 3. System Architecture Diagram

```text
              MOBILE APPLICATION
                    |
                    |
              Teacher Login
                    |
                    |
             Select Class/Subject
                    |
                    |
             Start Live Camera
                    |
                    |
              Capture Frames
                    |
                    |
              BACKEND API
                    |
                    |
            FACE RECOGNITION
                    |
          +---------+---------+
          |         |         |
       Detection  Encoding  Matching
          |         |         |
          +---------+---------+
                    |
                    |
             Identified Students
                    |
                    |
              DATABASE
                    |
                    |
           Attendance Processing
                    |
             +------+------+
             |             |
          PRESENT        ABSENT
             |             |
             +------+------+
                    |
                    |
             Attendance Report
                    |
                    |
              MOBILE APP
```

## 4. System Workflow

### Step 1: Student Registration

The administrator or authorized teacher registers students with their enrollment numbers, names, and facial data.

The recognition engine generates facial embeddings, which are securely stored in the database.

### Step 2: Teacher Authentication

The teacher logs into the mobile application using valid credentials.

### Step 3: Class Selection

The teacher selects the class, section, and subject for which attendance must be recorded.

### Step 4: Live Video Capture

The mobile application activates the camera and captures video frames.

### Step 5: Face Detection

The backend processes the frames and detects individual faces.

### Step 6: Face Recognition

The recognition engine generates embeddings and compares them against registered student embeddings.

### Step 7: Attendance Processing

When a student is reliably identified, their attendance is marked as present.

Duplicate entries are prevented within the same attendance session.

### Step 8: Present and Absent Lists

The system compares the identified student list with the complete registered class list.

Students who were not identified are provisionally classified as absent.

### Step 9: Attendance Confirmation

The teacher reviews the generated lists and confirms the final attendance.

### Step 10: Report Generation

The system saves the confirmed attendance records and generates reports.

## 5. Database Architecture

The system will initially use the following database entities:

### Students
- student_id
- name
- enrollment_number
- class_id
- face_embedding

### Teachers
- teacher_id
- name
- email
- password_hash

### Classes
- class_id
- class_name
- section

### Subjects
- subject_id
- subject_name
- class_id

### Attendance Sessions
- session_id
- class_id
- subject_id
- teacher_id
- session_date
- session_status

### Attendance Records
- attendance_id
- session_id
- student_id
- attendance_status
- marked_at

## 6. Security Considerations

- Passwords must be stored as secure hashes.
- Facial embeddings must be protected.
- API endpoints must require appropriate authentication.
- Access to student records must be restricted.
- Student biometric data must be collected with appropriate consent.
- Uncertain face matches must not automatically result in confirmed attendance.

## 7. Future Architecture Improvements

- Migration from SQLite to PostgreSQL.
- Cloud-based deployment.
- Improved liveness detection.
- Offline attendance processing.
- Support for larger classrooms.
- Improved recognition performance.