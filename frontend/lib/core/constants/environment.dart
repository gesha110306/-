/// Global Environment Configurations for HostPilot AI.
/// These values are injected at build/run time using --dart-define or --dart-define-from-file.
class Environment {
  Environment._();

  /// Environment mode: development, staging, production
  static const String appEnv = String.fromEnvironment(
    'APP_ENV',
    defaultValue: 'development',
  );

  /// Base URL of the FastAPI backend service.
  /// Standard local development points to localhost / 10.0.2.2 for Android Emulator.
  static const String apiBaseUrl = String.fromEnvironment(
    'API_BASE_URL',
    defaultValue: 'http://10.0.2.2:8000/api/v1',
  );

  /// Connection Timeout in milliseconds.
  static const int connectTimeout = int.fromEnvironment(
    'CONNECT_TIMEOUT',
    defaultValue: 15000,
  );

  /// Receive Timeout in milliseconds.
  static const int receiveTimeout = int.fromEnvironment(
    'RECEIVE_TIMEOUT',
    defaultValue: 15000,
  );
}
