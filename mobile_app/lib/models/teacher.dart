
class Teacher {
  final int? teacherId;
  final String name;
  final String email;
  final String? accessToken;

  Teacher({
    this.teacherId,
    required this.name,
    required this.email,
    this.accessToken,
  });

  factory Teacher.fromJson(Map<String, dynamic> json) {
    return Teacher(
      teacherId: json['teacher_id'] as int?,
      name: json['name'] as String,
      email: json['email'] as String,
      accessToken: json['access_token'] as String?,
    );
  }

  Map<String, dynamic> toJson() {
    return {
      'teacher_id': teacherId,
      'name': name,
      'email': email,
      'access_token': accessToken,
    };
  }
}
