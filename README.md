
# SmartAttend - Mobile Application

## 1. Introduction

SmartAttend is an AI-based student attendance management application.

The application uses mobile camera input and a Python-based face recognition backend to identify registered students and assist teachers in taking attendance.

The mobile application is developed using Flutter and Dart.

## 2. Main Features

- Teacher login.
- Student registration.
- Student information management.
- Class and subject selection.
- Mobile camera access.
- Face recognition integration.
- Present student list.
- Absent student list.
- Attendance dashboard.
- Attendance session management.

## 3. Technology Stack

Frontend:
- Flutter
- Dart
- Material Design

Backend:
- Python
- FastAPI

Database:
- SQLite

AI:
- OpenCV
- InsightFace
- NumPy

Communication:
- REST API
- HTTP

## 4. Folder Structure

```text
mobile_app/
│
├── lib/
│   ├── models/
│   ├── screens/
│   ├── services/
│   ├── utils/
│   ├── widgets/
│   └── main.dart
│
├── android/
├── ios/
├── test/
├── pubspec.yaml
├── .gitignore
└── README.md
```

## 5. Requirements

Install the following:

- Flutter SDK
- Dart SDK
- Android Studio or VS Code
- Android Emulator or physical Android device

## 6. Installation

Navigate to the mobile application folder:

```bash
cd mobile_app
```

Install Flutter dependencies:

```bash
flutter pub get
```

Install the required packages:

```bash
flutter pub add http
flutter pub add camera
```

## 7. Backend Configuration

The application communicates with the FastAPI backend.

For Android Emulator:

```text
http://10.0.2.2:8000/api
```

For a physical Android device, use the computer's local network IP address.

Example:

```text
http://192.168.1.10:8000/api
```

The example address must be replaced with your computer's actual LAN IP.

## 8. Running the Application

Check Flutter installation:

```bash
flutter doctor
```

Check connected devices:

```bash
flutter devices
```

Run the application:

```bash
flutter run
```

## 9. Camera Permissions

Android camera permission must be declared in:

```text
android/app/src/main/AndroidManifest.xml
```

Add:

```xml
<uses-permission android:name="android.permission.CAMERA"/>
```

Runtime camera permissions must also be handled.

## 10. Backend Integration

The following services are responsible for backend communication:

- api_service.dart
- attendance_service.dart
- camera_service.dart

These services will connect the Flutter application to FastAPI.

## 11. Development Status

The current version provides the mobile application structure and initial UI implementation.

Backend API integration, real-time face recognition, database persistence, and production authentication require further implementation and testing.

## 12. Future Enhancements

- Live face recognition.
- Secure teacher authentication.
- Real-time attendance synchronization.
- Attendance history.
- Student attendance reports.
- Cloud deployment.
- Biometric data protection.
