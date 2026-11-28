
import 'package:flutter/material.dart';

class AppHelpers {
  // Validate email address.
  static bool isValidEmail(String email) {
    return RegExp(
      r'^[^@\s]+@[^@\s]+\.[^@\s]+$',
    ).hasMatch(email.trim());
  }

  // Validate password.
  static bool isValidPassword(String password) {
    return password.length >= 8;
  }

  // Validate student name.
  static bool isValidName(String name) {
    return name.trim().length >= 2;
  }

  // Validate enrollment number.
  static bool isValidEnrollment(String enrollment) {
    return enrollment.trim().isNotEmpty;
  }

  // Format date.
  static String formatDate(DateTime date) {
    final day = date.day.toString().padLeft(2, '0');
    final month = date.month.toString().padLeft(2, '0');
    final year = date.year.toString();

    return '$day/$month/$year';
  }

  // Format time.
  static String formatTime(DateTime date) {
    final hour = date.hour.toString().padLeft(2, '0');
    final minute = date.minute.toString().padLeft(2, '0');

    return '$hour:$minute';
  }

  // Calculate attendance percentage.
  static double attendancePercentage({
    required int present,
    required int total,
  }) {
    if (total <= 0) return 0;

    return (present / total) * 100;
  }

  // Show success message.
  static void showSuccess(
    BuildContext context,
    String message,
  ) {
    ScaffoldMessenger.of(context).showSnackBar(
      SnackBar(
        content: Text(message),
        backgroundColor: Colors.green,
      ),
    );
  }

  // Show error message.
  static void showError(
    BuildContext context,
    String message,
  ) {
    ScaffoldMessenger.of(context).showSnackBar(
      SnackBar(
        content: Text(message),
        backgroundColor: Colors.red,
      ),
    );
  }
}
