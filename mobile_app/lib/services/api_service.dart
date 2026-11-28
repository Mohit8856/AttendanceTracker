
import 'dart:convert';
import 'dart:io';

import 'package:http/http.dart' as http;

import '../utils/constants.dart';

class ApiService {
  final http.Client _client;

  ApiService({http.Client? client})
      : _client = client ?? http.Client();

  Map<String, String> _headers({String? token}) {
    return {
      'Content-Type': 'application/json',
      'Accept': 'application/json',
      if (token != null) 'Authorization': 'Bearer $token',
    };
  }

  Uri _uri(String endpoint) {
    return Uri.parse(
      '${AppConstants.baseUrl}$endpoint',
    );
  }

  dynamic _decodeResponse(http.Response response) {
    final body = response.body.isEmpty
        ? null
        : jsonDecode(response.body);

    if (response.statusCode >= 200 &&
        response.statusCode < 300) {
      return body;
    }

    throw Exception(
      'API Error ${response.statusCode}: '
      '${body is Map ? body['detail'] ?? body : response.body}',
    );
  }

  Future<dynamic> get(
    String endpoint, {
    String? token,
  }) async {
    try {
      final response = await _client.get(
        _uri(endpoint),
        headers: _headers(token: token),
      );

      return _decodeResponse(response);
    } on SocketException {
      throw Exception('Unable to connect to the server');
    } on FormatException {
      throw Exception('Invalid server response');
    }
  }

  Future<dynamic> post(
    String endpoint,
    Map<String, dynamic> data, {
    String? token,
  }) async {
    try {
      final response = await _client.post(
        _uri(endpoint),
        headers: _headers(token: token),
        body: jsonEncode(data),
      );

      return _decodeResponse(response);
    } on SocketException {
      throw Exception('Unable to connect to the server');
    } on FormatException {
      throw Exception('Invalid server response');
    }
  }

  Future<dynamic> put(
    String endpoint,
    Map<String, dynamic> data, {
    String? token,
  }) async {
    try {
      final response = await _client.put(
        _uri(endpoint),
        headers: _headers(token: token),
        body: jsonEncode(data),
      );

      return _decodeResponse(response);
    } on SocketException {
      throw Exception('Unable to connect to the server');
    } on FormatException {
      throw Exception('Invalid server response');
    }
  }

  Future<dynamic> delete(
    String endpoint, {
    String? token,
  }) async {
    try {
      final response = await _client.delete(
        _uri(endpoint),
        headers: _headers(token: token),
      );

      return _decodeResponse(response);
    } on SocketException {
      throw Exception('Unable to connect to the server');
    } on FormatException {
      throw Exception('Invalid server response');
    }
  }

  Future<dynamic> uploadImage(
    String endpoint,
    File image, {
    String? token,
  }) async {
    try {
      final request = http.MultipartRequest(
        'POST',
        _uri(endpoint),
      );

      if (token != null) {
        request.headers['Authorization'] = 'Bearer $token';
      }

      request.files.add(
        await http.MultipartFile.fromPath(
          'file',
          image.path,
        ),
      );

      final streamedResponse = await _client.send(request);

      final response = await http.Response.fromStream(
        streamedResponse,
      );

      return _decodeResponse(response);
    } on SocketException {
      throw Exception('Unable to connect to the server');
    } on FormatException {
      throw Exception('Invalid server response');
    }
  }

  void dispose() {
    _client.close();
  }
}
