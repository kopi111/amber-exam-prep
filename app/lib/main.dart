import 'package:flutter/material.dart';

import 'game/leaderboard.dart';
import 'screens/home_screen.dart';
import 'theme/app_theme.dart';

// This file starts the Amber Exam Prep app.

/// This function starts the live leaderboard, then launches the app.
Future<void> main() async {
  WidgetsFlutterBinding.ensureInitialized();
  await Leaderboard.instance.start();
  runApp(const ExamPrepApp());
}

/// This class sets the theme and opens the home screen.
class ExamPrepApp extends StatelessWidget {
  const ExamPrepApp({super.key});

  @override
  Widget build(BuildContext context) {
    return MaterialApp(
      title: 'Amber Exam Prep',
      debugShowCheckedModeBanner: false,
      theme: AppTheme.light(),
      darkTheme: AppTheme.dark(),
      home: const HomeScreen(),
    );
  }
}
