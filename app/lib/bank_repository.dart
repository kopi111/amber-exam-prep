import 'dart:convert';

import 'package:flutter/foundation.dart';
import 'package:flutter/services.dart';

import 'models.dart';

// This file loads the question banks bundled with the app.

/// This class reads every subject bank from the app's assets.
class BankRepository {
  /// The bank files, in exam-timetable order.
  static const bankFiles = [
    'assets/banks/communication.json',
    'assets/banks/ethics.json',
    'assets/banks/python.json',
    'assets/banks/intro_ai.json',
    'assets/banks/discrete_math.json',
  ];

  /// This function loads every bank that is present, skipping missing ones.
  Future<List<Subject>> loadSubjects() async {
    final subjects = <Subject>[];
    for (final file in bankFiles) {
      try {
        final raw = await rootBundle.loadString(file);
        subjects.add(Subject.fromJson(jsonDecode(raw) as Map<String, dynamic>));
      } on FlutterError {
        continue;
      }
    }
    return subjects;
  }
}
