
import 'package:flutter/material.dart';

import '../models/teacher.dart';
import 'dashboard_screen.dart';
import 'attendance_screen.dart';
import 'student_registration_screen.dart';
import 'login_screen.dart';

class HomeScreen extends StatefulWidget {
  final Teacher teacher;

  const HomeScreen({
    super.key,
    required this.teacher,
  });

  @override
  State<HomeScreen> createState() => _HomeScreenState();
}

class _HomeScreenState extends State<HomeScreen> {
  int selectedIndex = 0;

  @override
  Widget build(BuildContext context) {
    final pages = [
      DashboardScreen(teacher: widget.teacher),
      const AttendanceScreen(),
      const StudentRegistrationScreen(),
    ];

    return Scaffold(
      body: pages[selectedIndex],

      bottomNavigationBar: NavigationBar(
        selectedIndex: selectedIndex,
        onDestinationSelected: (index) {
          setState(() {
            selectedIndex = index;
          });
        },
        destinations: const [
          NavigationDestination(
            icon: Icon(Icons.dashboard_outlined),
            selectedIcon: Icon(Icons.dashboard),
            label: 'Dashboard',
          ),
          NavigationDestination(
            icon: Icon(Icons.fact_check_outlined),
            selectedIcon: Icon(Icons.fact_check),
            label: 'Attendance',
          ),
          NavigationDestination(
            icon: Icon(Icons.person_add_alt_1),
            label: 'Register',
          ),
        ],
      ),
    );
  }
}
