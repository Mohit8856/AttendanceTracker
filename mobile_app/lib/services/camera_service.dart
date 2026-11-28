
import 'dart:io';

import 'package:camera/camera.dart';

class CameraService {
  CameraController? _controller;

  CameraController? get controller => _controller;

  bool get isInitialized =>
      _controller != null &&
      _controller!.value.isInitialized;

  // Initialize device camera.
  Future<void> initializeCamera() async {
    final cameras = await availableCameras();

    if (cameras.isEmpty) {
      throw Exception('No camera available');
    }

    final selectedCamera = cameras.firstWhere(
      (camera) =>
          camera.lensDirection == CameraLensDirection.back,
      orElse: () => cameras.first,
    );

    await _controller?.dispose();

    _controller = CameraController(
      selectedCamera,
      ResolutionPreset.medium,
      enableAudio: false,
    );

    await _controller!.initialize();
  }

  // Capture an image from the camera.
  Future<File> captureImage() async {
    if (!isInitialized) {
      throw Exception('Camera is not initialized');
    }

    if (_controller!.value.isTakingPicture) {
      throw Exception('Camera is already capturing');
    }

    final XFile image = await _controller!.takePicture();

    return File(image.path);
  }

  // Start live image stream.
  Future<void> startImageStream(
    void Function(CameraImage image) onImage,
  ) async {
    if (!isInitialized) {
      throw Exception('Camera is not initialized');
    }

    if (_controller!.value.isStreamingImages) {
      return;
    }

    await _controller!.startImageStream(onImage);
  }

  // Stop live image stream.
  Future<void> stopImageStream() async {
    if (_controller != null &&
        _controller!.value.isStreamingImages) {
      await _controller!.stopImageStream();
    }
  }

  // Release camera resources.
  Future<void> dispose() async {
    await _controller?.dispose();
    _controller = null;
  }
}
