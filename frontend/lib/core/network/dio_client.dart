import 'package:dio/dio.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';
import '../constants/environment.dart';

/// Provider for the [DioClient] instance.
final dioClientProvider = Provider<DioClient>((ref) {
  return DioClient();
});

/// A robust wrapper around [Dio] for handling HTTP communication.
/// Configured with standard timeouts, environment-defined base URL,
/// robust interceptors, and typed error handling.
class DioClient {
  late final Dio _dio;

  DioClient() {
    _dio = Dio(
      BaseOptions(
        baseUrl: Environment.apiBaseUrl,
        connectTimeout: const Duration(milliseconds: Environment.connectTimeout),
        receiveTimeout: const Duration(milliseconds: Environment.receiveTimeout),
        contentType: Headers.jsonContentType,
        responseType: ResponseType.json,
      ),
    );

    _setupInterceptors();
  }

  Dio get dio => _dio;

  void _setupInterceptors() {
    _dio.interceptors.addAll([
      // Log requests and responses in development
      LogInterceptor(
        requestHeader: true,
        requestBody: true,
        responseHeader: false,
        responseBody: true,
        error: true,
      ),

      // Authentication Interceptor Placeholder (injects token)
      InterceptorsWrapper(
        onRequest: (options, handler) {
          // Future task: Read JWT token from a local storage secure vault
          const String? token = null;
          if (token != null) {
            options.headers['Authorization'] = 'Bearer $token';
          }
          return handler.next(options);
        },
        onError: (DioException e, handler) {
          final networkError = NetworkError.fromDioException(e);
          return handler.next(
            DioException(
              requestOptions: e.requestOptions,
              response: e.response,
              type: e.type,
              error: networkError,
              message: networkError.message,
            ),
          );
        },
      ),
    ]);
  }
}

/// Structured network errors wrapping different types of failure modes.
class NetworkError implements Exception {
  final String message;
  final int? statusCode;
  final String? errorCode;

  NetworkError({
    required this.message,
    this.statusCode,
    this.errorCode,
  });

  factory NetworkError.fromDioException(DioException dioException) {
    String message = "An unexpected error occurred";
    int? statusCode = dioException.response?.statusCode;
    String? errorCode;

    if (dioException.response?.data is Map<String, dynamic>) {
      final data = dioException.response!.data as Map<String, dynamic>;
      message = data['detail'] ?? message;
      errorCode = data['error_code'];
    }

    switch (dioException.type) {
      case DioExceptionType.connectionTimeout:
        message = "Connection to server timed out. Please check your internet connection.";
        break;
      case DioExceptionType.sendTimeout:
        message = "Failed to send data to the server in time.";
        break;
      case DioExceptionType.receiveTimeout:
        message = "Failed to receive response from the server in time.";
        break;
      case DioExceptionType.badResponse:
        // Already extracted from response body above if available
        break;
      case DioExceptionType.cancel:
        message = "Request was cancelled.";
        break;
      case DioExceptionType.connectionError:
        message = "Unable to connect to the server. Ensure the backend is active.";
        break;
      default:
        break;
    }

    return NetworkError(
      message: message,
      statusCode: statusCode,
      errorCode: errorCode,
    );
  }

  @override
  String toString() => 'NetworkError(message: $message, statusCode: $statusCode, errorCode: $errorCode)';
}
