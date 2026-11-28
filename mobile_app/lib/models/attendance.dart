
class Attendance {
  final int? attendanceId;
  final int sessionId;
  final int studentId;
  final String studentName;
  final String enrollmentNumber;
  final String status;
  final String markedBy;
  final double? recognitionScore;
  final DateTime? markedAt;

  Attendance({
    this.attendanceId,
    required this.sessionId,
    required this.studentId,
    required this.studentName,
    required this.enrollmentNumber,
    required this.status,
    this.markedBy = 'manual',
    this.recognitionScore,
    this.markedAt,
  });

  factory Attendance.fromJson(Map<String, dynamic> json) {
    return Attendance(
      attendanceId: json['attendance_id'] as int?,
      sessionId: json['session_id'] as int,
      studentId: json['student_id'] as int,
      studentName: json['student_name'] as String,
      enrollmentNumber: json['enrollment_number'] as String,
      status: json['attendance_status'] as String,
      markedBy: json['marked_by'] as String? ?? 'manual',
      recognitionScore: (json['recognition_score'] as num?)?.toDouble(),
      markedAt: json['marked_at'] != null
          ? DateTime.tryParse(json['marked_at'] as String)
          : null,
    );
  }

  Map<String, dynamic> toJson() {
    return {
      'attendance_id': attendanceId,
      'session_id': sessionId,
      'student_id': studentId,
      'student_name': studentName,
      'enrollment_number': enrollmentNumber,
      'attendance_status': status,
      'marked_by': markedBy,
      'recognition_score': recognitionScore,
      'marked_at': markedAt?.toIso8601String(),
    };
  }

  bool get isPresent => status == 'present';

  bool get isAbsent => status == 'absent';
}
