import 'package:flutter_riverpod/flutter_riverpod.dart';

/// Skeleton authentication state.
class AuthState {
  final bool isAuthenticated;
  final bool isLoading;
  final String? email;

  const AuthState({
    required this.isAuthenticated,
    required this.isLoading,
    this.email,
  });

  factory AuthState.initial() => const AuthState(isAuthenticated: false, isLoading: false);
  factory AuthState.loading() => const AuthState(isAuthenticated: false, isLoading: true);
  factory AuthState.authenticated(String email) => AuthState(isAuthenticated: true, isLoading: false, email: email);
  factory AuthState.unauthenticated() => const AuthState(isAuthenticated: false, isLoading: false);
}

/// Dynamic Notifier managing user session authentication state.
class AuthNotifier extends Notifier<AuthState> {
  @override
  AuthState build() {
    // Default to unauthenticated initially (or splash will trigger check)
    return AuthState.initial();
  }

  /// Checks existing authentication session (e.g. reading from local secure storage).
  Future<void> checkAuth() async {
    state = AuthState.loading();
    // Simulate short network/storage check latency
    await Future.delayed(const Duration(milliseconds: 1500));

    // Default to unauthenticated for now.
    // In future, if a valid JWT is saved, we set AuthState.authenticated(...)
    state = AuthState.unauthenticated();
  }

  /// Authenticate with email/password placeholder.
  Future<bool> login(String email, String password) async {
    state = AuthState.loading();
    await Future.delayed(const Duration(milliseconds: 1000));

    if (email.isNotEmpty && password.isNotEmpty) {
      state = AuthState.authenticated(email);
      return true;
    } else {
      state = AuthState.unauthenticated();
      return false;
    }
  }

  /// Terminate the active session.
  void logout() {
    state = AuthState.unauthenticated();
  }
}

/// Provider exposing our [AuthNotifier] and current [AuthState].
final authProvider = NotifierProvider<AuthNotifier, AuthState>(() {
  return AuthNotifier();
});
