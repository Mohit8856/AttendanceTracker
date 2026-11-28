
import 'package:flutter/material.dart';
import 'camera_screen.dart';

class AttendanceScreen extends StatefulWidget {
  const AttendanceScreen({super.key});

  @override
  State<AttendanceScreen> createState() => _AttendanceScreenState();
}

class _AttendanceScreenState extends State<AttendanceScreen> {
  String selectedClass = 'CSE-A';
  String selectedSubject = 'Data Structures';

  final classes = ['CSE-A', 'CSE-B', 'IT-A', 'ECE-A'];

  final subjects = [
    'Data Structures',
    'Database Management',
    'Operating Systems',
    'Computer Networks',
  ];

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(
        title: const Text('Take Attendance'),
      ),

      body: Padding(
        padding: const EdgeInsets.all(20),
        child: Column(
          crossAxisAlignment: CrossAxisAlignment.start,
          children: [
            const Icon(
              Icons.fact_check,
              size: 65,
              color: Colors.blue,
            ),

            const SizedBox(height: 20),

            const Text(
              'Start New Attendance Session',
              style: TextStyle(
                fontSize: 22,
                fontWeight: FontWeight.bold,
              ),
            ),

            const SizedBox(height: 25),

            const Text('Select Class'),

            const SizedBox(height: 8),

            DropdownButtonFormField<String>(
              initialValue: selectedClass,
              decoration: const InputDecoration(
                border: OutlineInputBorder(),
              ),
              items: classes.map((value) {
                return DropdownMenuItem(
                  value: value,
                  child: Text(value),
                );
              }).toList(),
              onChanged: (value) {
                if (value != null) {
                  setState(() => selectedClass = value);
                }
              },
            ),

            const SizedBox(height: 20),

            const Text('Select Subject'),

            const SizedBox(height: 8),

            DropdownButtonFormField<String>(
              initialValue: selectedSubject,
              decoration: const InputDecoration(
                border: OutlineInputBorder(),
              ),
              items: subjects.map((value) {
                return DropdownMenuItem(
                  value: value,
                  child: Text(value),
                );
              }).toList(),
              onChanged: (value) {
                if (value != null) {
                  setState(() => selectedSubject = value);
                }
              },
            ),

            const SizedBox(height: 30),

            SizedBox(
              width: double.infinity,
              height: 55,
              child: ElevatedButton.icon(
                icon: const Icon(Icons.camera_alt),
                label: const Text('Start Camera Scanning'),
                style: ElevatedButton.styleFrom(
                  backgroundColor: Colors.blue,
                  foregroundColor: Colors.white,
                ),
                onPressed: () {
                  Navigator.push(
                    context,
                    MaterialPageRoute(
                      builder: (_) => CameraScreen(
                        className: selectedClass,
                        subject: selectedSubject,
                      ),
                    ),
                  );
                },
              ),
            ),
          ],
        ),
      ),
    );
  }
}
