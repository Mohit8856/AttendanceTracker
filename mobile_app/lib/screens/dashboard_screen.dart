
import 'package:flutter/material.dart';

import '../models/teacher.dart';
import 'present_students_screen.dart';
import 'absent_students_screen.dart';
import 'attendance_screen.dart';

class DashboardScreen extends StatelessWidget {
  final Teacher teacher;

  const DashboardScreen({
    super.key,
    required this.teacher,
  });

  Widget statCard(
    String title,
    String value,
    IconData icon,
    Color color,
  ) {
    return Expanded(
      child: Card(
        elevation: 2,
        child: Padding(
          padding: const EdgeInsets.all(14),
          child: Column(
            crossAxisAlignment: CrossAxisAlignment.start,
            children: [
              Icon(icon, color: color, size: 28),
              const SizedBox(height: 12),
              Text(
                value,
                style: const TextStyle(
                  fontSize: 25,
                  fontWeight: FontWeight.bold,
                ),
              ),
              Text(
                title,
                style: const TextStyle(color: Colors.grey),
              ),
            ],
          ),
        ),
      ),
    );
  }

  @override
  Widget build(BuildContext context) {
    // Temporary demonstration values.
    // These will come from the attendance API later.
    const total = 60;
    const present = 48;
    const absent = 12;
    const percentage = 80.0;

    return Scaffold(
      appBar: AppBar(
        title: const Text('SmartAttend'),
        actions: [
          const Padding(
            padding: EdgeInsets.only(right: 16),
            child: Icon(Icons.notifications_outlined),
          ),
        ],
      ),

      body: SingleChildScrollView(
        padding: const EdgeInsets.all(16),
        child: Column(
          crossAxisAlignment: CrossAxisAlignment.start,
          children: [
            Text(
              'Welcome, ${teacher.name}!',
              style: const TextStyle(
                fontSize: 23,
                fontWeight: FontWeight.bold,
              ),
            ),

            const SizedBox(height: 6),

            const Text(
              'Here is your attendance overview.',
              style: TextStyle(color: Colors.grey),
            ),

            const SizedBox(height: 25),

            const Text(
              'Attendance Summary',
              style: TextStyle(
                fontSize: 19,
                fontWeight: FontWeight.bold,
              ),
            ),

            const SizedBox(height: 12),

            Row(
              children: [
                statCard(
                  'Total Students',
                  '$total',
                  Icons.people,
                  Colors.blue,
                ),
                statCard(
                  'Present',
                  '$present',
                  Icons.check_circle,
                  Colors.green,
                ),
              ],
            ),

            Row(
              children: [
                statCard(
                  'Absent',
                  '$absent',
                  Icons.cancel,
                  Colors.red,
                ),
                statCard(
                  'Attendance',
                  '$percentage%',
                  Icons.analytics,
                  Colors.orange,
                ),
              ],
            ),

            const SizedBox(height: 25),

            const Text(
              'Attendance Percentage',
              style: TextStyle(
                fontSize: 18,
                fontWeight: FontWeight.bold,
              ),
            ),

            const SizedBox(height: 12),

            LinearProgressIndicator(
              value: percentage / 100,
              minHeight: 12,
              borderRadius: BorderRadius.circular(10),
              backgroundColor: Colors.grey.shade200,
              color: Colors.green,
            ),

            const SizedBox(height: 25),

            const Text(
              'Quick Actions',
              style: TextStyle(
                fontSize: 18,
                fontWeight: FontWeight.bold,
              ),
            ),

            const SizedBox(height: 12),

            ListTile(
              leading: const Icon(
                Icons.camera_alt,
                color: Colors.blue,
              ),
              title: const Text('Start Attendance'),
              trailing: const Icon(Icons.arrow_forward_ios),
              onTap: () {
                Navigator.push(
                  context,
                  MaterialPageRoute(
                    builder: (_) => const AttendanceScreen(),
                  ),
                );
              },
            ),

            ListTile(
              leading: const Icon(
                Icons.people,
                color: Colors.green,
              ),
              title: const Text('View Present Students'),
              trailing: const Icon(Icons.arrow_forward_ios),
              onTap: () {
                Navigator.push(
                  context,
                  MaterialPageRoute(
                    builder: (_) => const PresentStudentsScreen(),
                  ),
                );
              },
            ),

            ListTile(
              leading: const Icon(
                Icons.person_off,
                color: Colors.red,
              ),
              title: const Text('View Absent Students'),
              trailing: const Icon(Icons.arrow_forward_ios),
              onTap: () {
                Navigator.push(
                  context,
                  MaterialPageRoute(
                    builder: (_) => const AbsentStudentsScreen(),
                  ),
                );
              },
            ),
          ],
        ),
      ),
    );
  }
}
