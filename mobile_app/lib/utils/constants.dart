
import 'package:flutter/material.dart';

class AppConstants {
  // API configuration.

  // Android emulator:
  static const String baseUrl =
      'http://10.0.2.2:8000/api';

  // For a physical Android phone, replace with:
  // http://YOUR_COMPUTER_LAN_IP:8000/api

  // Application information.
  static const String appName = 'SmartAttend';

  static const String appTagline =
      'AI-Based Face Recognition Attendance System';

  // API endpoints.
  static const String loginEndpoint = '/auth/login';

  static const String studentsEndpoint = '/students';

  static const String attendanceEndpoint = '/attendance';

  static const String faceRecognitionEndpoint =
      '/recognition/identify';

  // Attendance statuses.
  static const String present = 'present';

  static const String absent = 'absent';

  static const String late = 'late';

  static const String excused = 'excused';

  // Application colors.
  static const Color primaryColor = Color(0xFF2563EB);

  static const Color secondaryColor = Color(0xFF172554);

  static const Color backgroundColor = Color(0xFFF7F9FC);

  static const Color presentColor = Color(0xFF16A34A);

  static const Color absentColor = Color(0xFFDC2626);

  static const Color warningColor = Color(0xFFF59E0B);

  static const Color cardColor = Colors.white;

  // Camera settings.
  static const int cameraResolutionWidth = 640;

  static const int cameraResolutionHeight = 480;

  // Recognition settings.
  static const double recognitionThreshold = 0.45;
}
