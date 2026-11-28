
import '../models/attendance.dart';
import '../services/api_service.dart';

class AttendanceService {
  final ApiService apiService;

  AttendanceService({ApiService? apiService})
      : apiService = apiService ?? ApiService();

  // Create a new attendance session.
  Future<int> createSession({
    required int classId,
    required int subjectId,
    required int teacherId,
    String? token,
  }) async {
    final response = await apiService.post(
      '/attendance/sessions',
      {
        'class_id': classId,
        'subject_id': subjectId,
        'teacher_id': teacherId,
      },
      token: token,
    );

    if (response is! Map || response['session_id'] == null) {
      throw Exception('Invalid session response');
    }

    return response['session_id'] as int;
  }

  // Submit attendance record.
  Future<void> markAttendance({
    required int sessionId,
    required int studentId,
    required String status,
    String markedBy = 'manual',
    double? recognitionScore,
    String? token,
  }) async {
    if (!['present', 'absent', 'late', 'excused']
        .contains(status)) {
      throw ArgumentError('Invalid attendance status');
    }

    if (!['manual', 'automatic'].contains(markedBy)) {
      throw ArgumentError('Invalid attendance marking method');
    }

    await apiService.post(
      '/attendance/records',
      {
        'session_id': sessionId,
        'student_id': studentId,
        'attendance_status': status,
        'marked_by': markedBy,
        'recognition_score': recognitionScore,
      },
      token: token,
    );
  }

  // Retrieve all attendance records for a session.
  Future<List<Attendance>> getAttendanceRecords({
    required int sessionId,
    String? token,
  }) async {
    final response = await apiService.get(
      '/attendance/sessions/$sessionId/records',
      token: token,
    );

    if (response is! List) {
      throw Exception('Invalid attendance response');
    }

    return response.map((item) {
      return Attendance.fromJson(
        Map<String, dynamic>.from(item as Map),
      );
    }).toList();
  }

  // Retrieve present students.
  Future<List<Attendance>> getPresentStudents({
    required int sessionId,
    String? token,
  }) async {
    final records = await getAttendanceRecords(
      sessionId: sessionId,
      token: token,
    );

    return records.where((record) {
      return record.isPresent;
    }).toList();
  }

  // Retrieve absent students.
  Future<List<Attendance>> getAbsentStudents({
    required int sessionId,
    String? token,
  }) async {
    final records = await getAttendanceRecords(
      sessionId: sessionId,
      token: token,
    );

    return records.where((record) {
      return record.isAbsent;
    }).toList();
  }

  // Retrieve attendance summary.
  Future<Map<String, dynamic>> getAttendanceSummary({
    required int sessionId,
    String? token,
  }) async {
    final records = await getAttendanceRecords(
      sessionId: sessionId,
      token: token,
    );

    final present = records.where((r) => r.isPresent).length;
    final absent = records.where((r) => r.isAbsent).length;

    final total = records.length;

    return {
      'total': total,
      'present': present,
      'absent': absent,
      'percentage': total == 0
          ? 0.0
          : (present / total) * 100,
    };
  }

  // Confirm an attendance session.
  Future<void> confirmSession({
    required int sessionId,
    String? token,
  }) async {
    await apiService.put(
      '/attendance/sessions/$sessionId/confirm',
      {},
      token: token,
    );
  }
}
