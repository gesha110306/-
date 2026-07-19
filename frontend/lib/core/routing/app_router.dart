import 'package:flutter/material.dart';
import 'package:go_router/go_router.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';

import '../../features/auth/auth_provider.dart';
import '../../features/auth/login_screen.dart';
import '../../features/dashboard/dashboard_screen.dart';
import '../../features/splash/splash_screen.dart';

/// Routes constants
class AppRoutes {
  AppRoutes._();
  static const String splash = '/splash';
  static const String login = '/login';
  static const String dashboard = '/dashboard';
}

/// Provider exposing GoRouter configuration with dynamic auth-based redirects.
final routerProvider = Provider<GoRouter>((ref) {
  // Listen to auth state changes to trigger GoRouter redirects automatically
  final authState = ref.watch(authProvider);

  return GoRouter(
    initialLocation: AppRoutes.splash,
    redirect: (BuildContext context, GoRouterState state) {
      final isLoggingIn = state.matchedLocation == AppRoutes.login;
      final isSplashing = state.matchedLocation == AppRoutes.splash;

      // If in initial loading state, stay on Splash
      if (authState.isLoading && isSplashing) {
        return null;
      }

      // If not authenticated, redirect to Login unless already there or on Splash
      if (!authState.isAuthenticated) {
        if (isLoggingIn || isSplashing) {
          return null;
        }
        return AppRoutes.login;
      }

      // If authenticated, prevent access to Splash or Login, direct to Dashboard
      if (isLoggingIn || isSplashing) {
        return AppRoutes.dashboard;
      }

      // No redirect required
      return null;
    },
    routes: [
      GoRoute(
        path: AppRoutes.splash,
        builder: (context, state) => const SplashScreen(),
      ),
      GoRoute(
        path: AppRoutes.login,
        builder: (context, state) => const LoginScreen(),
      ),
      GoRoute(
        path: AppRoutes.dashboard,
        builder: (context, state) => const DashboardScreen(),
      ),
    ],
    errorBuilder: (context, state) => Scaffold(
      body: Center(
        child: Text('Route not found: ${state.uri}'),
      ),
    ),
  );
});
