import 'package:flutter/material.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';
import 'package:hostpilot_frontend/features/splash/splash_screen.dart';
import 'package:hostpilot_frontend/features/auth/login_screen.dart';
import 'package:hostpilot_frontend/features/dashboard/dashboard_screen.dart';

void main() {
  testWidgets('Splash Screen displays premium logo placeholder and title', (WidgetTester tester) async {
    // Build the Splash screen wrapped in ProviderScope
    await tester.pumpWidget(
      const ProviderScope(
        child: MaterialApp(
          home: SplashScreen(),
        ),
      ),
    );

    // Verify title and subtitle are rendered correctly
    expect(find.text('HostPilot AI'), findsOneWidget);
    expect(find.text('Your private property assistant'), findsOneWidget);

    // Verify logo container icon is present
    expect(find.byIcon(Icons.radar_rounded), findsOneWidget);

    // Verify linear loading progress indicator is present
    expect(find.byType(LinearProgressIndicator), findsOneWidget);

    // Advance the virtual clock so that the simulated 1.5s splash auth check can complete and clean up pending timers
    await tester.pump(const Duration(seconds: 2));
  });

  testWidgets('Login Screen displays credentials fields and sign-in button', (WidgetTester tester) async {
    await tester.pumpWidget(
      const ProviderScope(
        child: MaterialApp(
          home: LoginScreen(),
        ),
      ),
    );

    // Verify header title and description are present
    expect(find.text('Welcome back'), findsOneWidget);
    expect(find.text('Sign in to your private HostPilot AI assistant'), findsOneWidget);

    // Verify Form Fields
    expect(find.byType(TextFormField), findsNWidgets(2)); // Email and Password fields
    expect(find.text('Email Address'), findsOneWidget);
    expect(find.text('Password'), findsOneWidget);

    // Verify Login Button is present
    expect(find.byType(ElevatedButton), findsOneWidget);
    expect(find.text('Sign In'), findsOneWidget);
  });

  testWidgets('Dashboard Screen displays personalized header and statistics cards', (WidgetTester tester) async {
    await tester.pumpWidget(
      const ProviderScope(
        child: MaterialApp(
          home: DashboardScreen(),
        ),
      ),
    );

    // Verify premium user greeting header
    expect(find.text('Good morning, Georgy'), findsOneWidget);
    expect(find.text('Your workspace is ready and synced.'), findsOneWidget);

    // Verify Overview headers
    expect(find.text('OVERVIEW'), findsOneWidget);

    // Verify individual Statistics Cards and values
    expect(find.text('Listings found'), findsOneWidget);
    expect(find.text('Active leads'), findsOneWidget);
    expect(find.text('Videos created'), findsOneWidget);

    // All stats start with empty value '0'
    expect(find.text('0'), findsNWidgets(3));

    // Verify Quick Action Buttons exist
    expect(find.text('QUICK ACTIONS'), findsOneWidget);
    expect(find.text('Analyze Listing'), findsOneWidget);
    expect(find.text('Create Message'), findsOneWidget);
    expect(find.text('Generate Video'), findsOneWidget);

    // Verify Empty state Recent Activity is visible
    expect(find.text('RECENT ACTIVITY'), findsOneWidget);
    expect(find.text('No recent activity'), findsOneWidget);
    expect(find.text('Activity from listing scanning, CRM status changes, and AI workflows will appear here.'), findsOneWidget);
  });
}
