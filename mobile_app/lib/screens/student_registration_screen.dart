
import 'package:flutter/material.dart';

import '../models/student.dart';

class StudentRegistrationScreen extends StatefulWidget {
  const StudentRegistrationScreen({super.key});

  @override
  State<StudentRegistrationScreen> createState() =>
      _StudentRegistrationScreenState();
}

class _StudentRegistrationScreenState
    extends State<StudentRegistrationScreen> {

  final nameController = TextEditingController();
  final enrollmentController = TextEditingController();
  final emailController = TextEditingController();

  final formKey = GlobalKey<FormState>();

  String selectedClass = '1';

  void registerStudent() {
    if (!formKey.currentState!.validate()) {
      return;
    }

    final student = Student(
      name: nameController.text.trim(),
      enrollmentNumber: enrollmentController.text.trim(),
      email: emailController.text.trim().isEmpty
          ? null
          : emailController.text.trim(),
      classId: int.parse(selectedClass),
    );

    // Temporary registration demonstration.
    // Next phase: Send student data to FastAPI.

    debugPrint('Student: ${student.toJson()}');

    ScaffoldMessenger.of(context).showSnackBar(
      const SnackBar(
        content: Text(
          'Student details validated successfully!',
        ),
      ),
    );

    nameController.clear();
    enrollmentController.clear();
    emailController.clear();

    setState(() {
      selectedClass = '1';
    });
  }

  @override
  void dispose() {
    nameController.dispose();
    enrollmentController.dispose();
    emailController.dispose();
    super.dispose();
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(
        title: const Text('Student Registration'),
      ),

      body: SingleChildScrollView(
        padding: const EdgeInsets.all(20),
        child: Form(
          key: formKey,
          child: Column(
            crossAxisAlignment: CrossAxisAlignment.start,
            children: [

              const Center(
                child: Icon(
                  Icons.person_add_alt_1,
                  size: 70,
                  color: Colors.blue,
                ),
              ),

              const SizedBox(height: 20),

              const Text(
                'Register New Student',
                style: TextStyle(
                  fontSize: 23,
                  fontWeight: FontWeight.bold,
                ),
              ),

              const SizedBox(height: 25),

              TextFormField(
                controller: nameController,
                decoration: const InputDecoration(
                  labelText: 'Student Name',
                  prefixIcon: Icon(Icons.person),
                  border: OutlineInputBorder(),
                ),
                validator: (value) {
                  if (value == null || value.trim().isEmpty) {
                    return 'Enter student name';
                  }
                  return null;
                },
              ),

              const SizedBox(height: 18),

              TextFormField(
                controller: enrollmentController,
                decoration: const InputDecoration(
                  labelText: 'Enrollment Number',
                  prefixIcon: Icon(Icons.badge),
                  border: OutlineInputBorder(),
                ),
                validator: (value) {
                  if (value == null || value.trim().isEmpty) {
                    return 'Enter enrollment number';
                  }
                  return null;
                },
              ),

              const SizedBox(height: 18),

              TextFormField(
                controller: emailController,
                keyboardType: TextInputType.emailAddress,
                decoration: const InputDecoration(
                  labelText: 'Email Address (Optional)',
                  prefixIcon: Icon(Icons.email),
                  border: OutlineInputBorder(),
                ),
                validator: (value) {
                  if (value != null &&
                      value.trim().isNotEmpty &&
                      !RegExp(
                        r'^[^@\s]+@[^@\s]+\.[^@\s]+$',
                      ).hasMatch(value.trim())) {
                    return 'Enter a valid email';
                  }
                  return null;
                },
              ),

              const SizedBox(height: 18),

              const Text('Select Class'),

              const SizedBox(height: 8),

              DropdownButtonFormField<String>(
                initialValue: selectedClass,
                decoration: const InputDecoration(
                  border: OutlineInputBorder(),
                ),
                items: const [
                  DropdownMenuItem(
                    value: '1',
                    child: Text('CSE-A'),
                  ),
                  DropdownMenuItem(
                    value: '2',
                    child: Text('CSE-B'),
                  ),
                  DropdownMenuItem(
                    value: '3',
                    child: Text('IT-A'),
                  ),
                ],
                onChanged: (value) {
                  if (value != null) {
                    setState(() {
                      selectedClass = value;
                    });
                  }
                },
              ),

              const SizedBox(height: 25),

              SizedBox(
                width: double.infinity,
                height: 52,
                child: ElevatedButton.icon(
                  onPressed: registerStudent,
                  icon: const Icon(Icons.save),
                  label: const Text('Register Student'),
                  style: ElevatedButton.styleFrom(
                    backgroundColor: Colors.blue,
                    foregroundColor: Colors.white,
                  ),
                ),
              ),
            ],
          ),
        ),
      ),
    );
  }
}
