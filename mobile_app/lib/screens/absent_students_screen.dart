
import 'package:flutter/material.dart';

import '../models/student.dart';

class AbsentStudentsScreen extends StatelessWidget {
  const AbsentStudentsScreen({super.key});

  // Temporary sample data.
  // Replace with attendance API response.
  List<Student> get students => [
    Student(
      studentId: 4,
      name: 'Neha Singh',
      enrollmentNumber: '10104',
      classId: 1,
    ),
    Student(
      studentId: 5,
      name: 'Rohit Kumar',
      enrollmentNumber: '10105',
      classId: 1,
    ),
  ];

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(
        title: const Text('Absent Students'),
      ),

      body: Column(
        children: [
          Container(
            width: double.infinity,
            margin: const EdgeInsets.all(16),
            padding: const EdgeInsets.all(20),
            decoration: BoxDecoration(
              color: Colors.red.shade50,
              borderRadius: BorderRadius.circular(12),
            ),
            child: Column(
              children: [
                const Icon(
                  Icons.cancel,
                  color: Colors.red,
                  size: 40,
                ),
                const SizedBox(height: 8),
                const Text(
                  'Absent Students',
                  style: TextStyle(fontSize: 18),
                ),
                Text(
                  '${students.length}',
                  style: const TextStyle(
                    fontSize: 30,
                    fontWeight: FontWeight.bold,
                    color: Colors.red,
                  ),
                ),
              ],
            ),
          ),

          Expanded(
            child: students.isEmpty
                ? const Center(
                    child: Text('No absent students'),
                  )
                : ListView.builder(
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
                            backgroundColor: Colors.red.shade100,
                            child: const Icon(
                              Icons.person,
                              color: Colors.red,
                            ),
                          ),
                          title: Text(student.name),
                          subtitle: Text(
                            'Roll No: ${student.enrollmentNumber}',
                          ),
                          trailing: const Chip(
                            label: Text('Absent'),
                            backgroundColor: Color(0xFFFFE0E0),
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
