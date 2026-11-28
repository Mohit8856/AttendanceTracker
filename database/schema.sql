
-- =====================================================
-- SmartAttend
-- AI-Based Face Recognition Attendance System
-- Database: SQLite
-- =====================================================

PRAGMA foreign_keys = ON;

-- =====================================================
-- 1. CLASSES TABLE
-- =====================================================

CREATE TABLE IF NOT EXISTS classes (

    class_id INTEGER PRIMARY KEY AUTOINCREMENT,

    class_name TEXT NOT NULL,

    section TEXT NOT NULL,

    academic_year TEXT NOT NULL,

    created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,

    UNIQUE(class_name, section, academic_year)
);


-- =====================================================
-- 2. TEACHERS TABLE
-- =====================================================

CREATE TABLE IF NOT EXISTS teachers (

    teacher_id INTEGER PRIMARY KEY AUTOINCREMENT,

    name TEXT NOT NULL,

    email TEXT NOT NULL UNIQUE,

    password_hash TEXT NOT NULL,

    created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
);


-- =====================================================
-- 3. STUDENTS TABLE
-- =====================================================

CREATE TABLE IF NOT EXISTS students (

    student_id INTEGER PRIMARY KEY AUTOINCREMENT,

    name TEXT NOT NULL,

    enrollment_number TEXT NOT NULL UNIQUE,

    email TEXT,

    created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,

    updated_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
);


-- =====================================================
-- 4. SUBJECTS TABLE
-- =====================================================

CREATE TABLE IF NOT EXISTS subjects (

    subject_id INTEGER PRIMARY KEY AUTOINCREMENT,

    subject_name TEXT NOT NULL,

    subject_code TEXT UNIQUE,

    created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
);


-- =====================================================
-- 5. CLASS STUDENTS TABLE
-- =====================================================

CREATE TABLE IF NOT EXISTS class_students (

    id INTEGER PRIMARY KEY AUTOINCREMENT,

    class_id INTEGER NOT NULL,

    student_id INTEGER NOT NULL,

    enrolled_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,

    FOREIGN KEY (class_id)
        REFERENCES classes(class_id)
        ON DELETE RESTRICT,

    FOREIGN KEY (student_id)
        REFERENCES students(student_id)
        ON DELETE RESTRICT,

    UNIQUE(class_id, student_id)
);


-- =====================================================
-- 6. CLASS SUBJECTS TABLE
-- =====================================================

CREATE TABLE IF NOT EXISTS class_subjects (

    id INTEGER PRIMARY KEY AUTOINCREMENT,

    class_id INTEGER NOT NULL,

    subject_id INTEGER NOT NULL,

    FOREIGN KEY (class_id)
        REFERENCES classes(class_id)
        ON DELETE RESTRICT,

    FOREIGN KEY (subject_id)
        REFERENCES subjects(subject_id)
        ON DELETE RESTRICT,

    UNIQUE(class_id, subject_id)
);


-- =====================================================
-- 7. FACE EMBEDDINGS TABLE
-- =====================================================

CREATE TABLE IF NOT EXISTS face_embeddings (

    embedding_id INTEGER PRIMARY KEY AUTOINCREMENT,

    student_id INTEGER NOT NULL,

    embedding_data BLOB NOT NULL,

    model_name TEXT NOT NULL,

    embedding_dimension INTEGER NOT NULL,

    created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,

    FOREIGN KEY (student_id)
        REFERENCES students(student_id)
        ON DELETE CASCADE,

    CHECK (embedding_dimension > 0)
);


-- =====================================================
-- 8. ATTENDANCE SESSIONS TABLE
-- =====================================================

CREATE TABLE IF NOT EXISTS attendance_sessions (

    session_id INTEGER PRIMARY KEY AUTOINCREMENT,

    class_id INTEGER NOT NULL,

    subject_id INTEGER NOT NULL,

    teacher_id INTEGER NOT NULL,

    session_date TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,

    status TEXT NOT NULL DEFAULT 'active',

    created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,

    confirmed_at TEXT,

    FOREIGN KEY (class_id, subject_id)
        REFERENCES class_subjects(class_id, subject_id)
        ON DELETE RESTRICT,

    FOREIGN KEY (teacher_id)
        REFERENCES teachers(teacher_id)
        ON DELETE RESTRICT,

    CHECK (
        status IN (
            'active',
            'review',
            'confirmed',
            'cancelled'
        )
    )
);


-- =====================================================
-- 9. ATTENDANCE RECORDS TABLE
-- =====================================================

CREATE TABLE IF NOT EXISTS attendance_records (

    attendance_id INTEGER PRIMARY KEY AUTOINCREMENT,

    session_id INTEGER NOT NULL,

    student_id INTEGER NOT NULL,

    attendance_status TEXT NOT NULL,

    marked_by TEXT NOT NULL DEFAULT 'manual',

    recognition_score REAL,

    marked_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,

    FOREIGN KEY (session_id)
        REFERENCES attendance_sessions(session_id)
        ON DELETE CASCADE,

    FOREIGN KEY (student_id)
        REFERENCES students(student_id)
        ON DELETE RESTRICT,

    UNIQUE(session_id, student_id),

    CHECK (
        attendance_status IN (
            'present',
            'absent',
            'late',
            'excused'
        )
    ),

    CHECK (
        marked_by IN (
            'automatic',
            'manual'
        )
    ),

    CHECK (
        recognition_score IS NULL
        OR recognition_score BETWEEN -1 AND 1
    )
);


-- =====================================================
-- 10. DATABASE INDEXES
-- =====================================================

CREATE INDEX IF NOT EXISTS idx_student_enrollment
ON students(enrollment_number);


CREATE INDEX IF NOT EXISTS idx_face_student
ON face_embeddings(student_id);


CREATE INDEX IF NOT EXISTS idx_class_students
ON class_students(class_id, student_id);


CREATE INDEX IF NOT EXISTS idx_attendance_session
ON attendance_records(session_id);


CREATE INDEX IF NOT EXISTS idx_attendance_student
ON attendance_records(student_id);


CREATE INDEX IF NOT EXISTS idx_session_date
ON attendance_sessions(session_date);


-- =====================================================
-- 11. END OF SCHEMA
-- =====================================================
