import 'package:flutter/material.dart';

import 'screens/home_screen.dart';

// This file starts the Amber Exam Prep app.

/// This function launches the app.
void main() => runApp(const ExamPrepApp());

/// This class sets the theme and opens the home screen.
class ExamPrepApp extends StatelessWidget {
  const ExamPrepApp({super.key});

  static const amber = Color(0xFF6A1B9A);

  @override
  Widget build(BuildContext context) {
    return MaterialApp(
      title: 'Amber Exam Prep',
      debugShowCheckedModeBanner: false,
      theme: ThemeData(
        colorScheme: ColorScheme.fromSeed(seedColor: amber),
        useMaterial3: true,
      ),
      darkTheme: ThemeData(
        colorScheme: ColorScheme.fromSeed(
          seedColor: amber,
          brightness: Brightness.dark,
        ),
        useMaterial3: true,
      ),
      home: const HomeScreen(),
    );
  }
}
