
class Student {
  final int? studentId;
  final String name;
  final String enrollmentNumber;
  final String? email;
  final int classId;

  Student({
    this.studentId,
    required this.name,
    required this.enrollmentNumber,
    this.email,
    required this.classId,
  });

  // Convert JSON data into Student object
  factory Student.fromJson(Map<String, dynamic> json) {
    return Student(
      studentId: json['student_id'] as int?,
      name: json['name'] as String,
      enrollmentNumber: json['enrollment_number'] as String,
      email: json['email'] as String?,
      classId: json['class_id'] as int,
    );
  }

  // Convert Student object into JSON
  Map<String, dynamic> toJson() {
    return {
      'student_id': studentId,
      'name': name,
      'enrollment_number': enrollmentNumber,
      'email': email,
      'class_id': classId,
    };
  }
}
