
import 'package:flutter/material.dart';

import '../models/student.dart';

class PresentStudentsScreen extends StatelessWidget {
  const PresentStudentsScreen({super.key});

  // Temporary sample data.
  // Replace with attendance API response.
  List<Student> get students => [
    Student(
      studentId: 1,
      name: 'Rahul Sharma',
      enrollmentNumber: '10101',
      classId: 1,
    ),
    Student(
      studentId: 2,
      name: 'Priya Verma',
      enrollmentNumber: '10102',
      classId: 1,
    ),
    Student(
      studentId: 3,
      name: 'Amit Patel',
      enrollmentNumber: '10103',
      classId: 1,
    ),
  ];

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(
        title: const Text('Present Students'),
      ),

      body: Column(
        children: [
          Container(
            width: double.infinity,
            margin: const EdgeInsets.all(16),
            padding: const EdgeInsets.all(20),
            decoration: BoxDecoration(
              color: Colors.green.shade50,
              borderRadius: BorderRadius.circular(12),
            ),
            child: Column(
              children: [
                const Icon(
                  Icons.check_circle,
                  color: Colors.green,
                  size: 40,
                ),
                const SizedBox(height: 8),
                const Text(
                  'Present Students',
                  style: TextStyle(fontSize: 18),
                ),
                Text(
                  '${students.length}',
                  style: const TextStyle(
                    fontSize: 30,
                    fontWeight: FontWeight.bold,
                    color: Colors.green,
                  ),
                ),
              ],
            ),
          ),

          Expanded(
            child: ListView.builder(
              itemCount: students.length,
              itemBuilder: (context, index) {
                final student = students[index];

                return Card(
                  margin: const EdgeInsets.symmetric(
                    horizontal: 16,
                    vertical: 5,
                  ),
                  child: ListTile(
                    leading: CircleAvatar(
                      backgroundColor: Colors.green.shade100,
                      child: const Icon(
                        Icons.person,
                        color: Colors.green,
                      ),
                    ),
                    title: Text(student.name),
                    subtitle: Text(
                      'Roll No: ${student.enrollmentNumber}',
                    ),
                    trailing: const Chip(
                      label: Text('Present'),
                      backgroundColor: Color(0xFFDDF5E3),
                    ),
                  ),
                );
              },
            ),
          ),
        ],
      ),
    );
  }
}
