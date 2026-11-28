
import 'package:flutter/material.dart';

import '../models/attendance.dart';

class AttendanceCard extends StatelessWidget {
  final Attendance attendance;
  final VoidCallback? onTap;

  const AttendanceCard({
    super.key,
    required this.attendance,
    this.onTap,
  });

  @override
  Widget build(BuildContext context) {
    final bool isPresent = attendance.isPresent;

    final Color statusColor =
        isPresent ? Colors.green : Colors.red;

    return Card(
      margin: const EdgeInsets.symmetric(
        horizontal: 12,
        vertical: 6,
      ),
      child: ListTile(
        onTap: onTap,

        leading: CircleAvatar(
          backgroundColor: statusColor.withValues(alpha: 0.12),
          child: Icon(
            isPresent ? Icons.check_circle : Icons.cancel,
            color: statusColor,
          ),
        ),

        title: Text(
          attendance.studentName,
          style: const TextStyle(
            fontWeight: FontWeight.bold,
          ),
        ),

        subtitle: Column(
          crossAxisAlignment: CrossAxisAlignment.start,
          children: [
            Text(
              'Roll No: ${attendance.enrollmentNumber}',
            ),

            Text(
              'Marked by: ${attendance.markedBy}',
            ),

            if (attendance.recognitionScore != null)
              Text(
                'Recognition: '
                '${(attendance.recognitionScore! * 100).toStringAsFixed(1)}%',
              ),
          ],
        ),

        trailing: Text(
          attendance.status.toUpperCase(),
          style: TextStyle(
            color: statusColor,
            fontWeight: FontWeight.bold,
          ),
        ),
      ),
    );
  }
}
