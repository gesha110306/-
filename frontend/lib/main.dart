import 'package:flutter/material.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';
import 'core/routing/app_router.dart';
import 'core/theme/app_theme.dart';

void main() {
  WidgetsFlutterBinding.ensureInitialized();
  runApp(
    const ProviderScope(
      child: HostPilotApp(),
    ),
  );
}

class HostPilotApp extends ConsumerWidget {
  const HostPilotApp({super.key});

  @override
  Widget build(BuildContext context, WidgetRef ref) {
    final router = ref.watch(routerProvider);

    return MaterialApp.router(
      title: 'HostPilot AI',
      debugShowCheckedModeBanner: false,

      // Theme Configuration - Premium modern Dark theme as primary
      themeMode: ThemeMode.dark,
      theme: AppTheme.lightTheme,
      darkTheme: AppTheme.darkTheme,

      // Connect our robust declarative routing layer
      routerConfig: router,
    );
  }
}
