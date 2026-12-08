import 'dart:convert';

import 'package:shared_preferences/shared_preferences.dart';

// This file remembers best scores and wrong answers on the phone.

/// This class saves and reads progress with shared preferences.
class ScoreStore {
  /// The option saved for wrong answers kept from before choices were stored.
  static const unknownChoice = -1;

  /// This function returns the best percentage for a test, or -1 if never sat.
  Future<int> bestScore(String testKey) async {
    final prefs = await SharedPreferences.getInstance();
    return prefs.getInt('best-$testKey') ?? -1;
  }

  /// This function keeps the new score only if it beats the old best.
  Future<void> recordScore(String testKey, int percent) async {
    final prefs = await SharedPreferences.getInstance();
    final best = prefs.getInt('best-$testKey') ?? -1;
    if (percent > best) await prefs.setInt('best-$testKey', percent);
  }

  /// This function returns each wrongly answered question id with the option picked.
  Future<Map<String, int>> wrongAnswers(String subjectId) async {
    final prefs = await SharedPreferences.getInstance();
    final saved = prefs.getString('wrong-$subjectId');
    if (saved != null) {
      return Map<String, int>.from(jsonDecode(saved) as Map<String, dynamic>);
    }
    final older = prefs.getStringList('missed-$subjectId') ?? const [];
    return {for (final id in older) id: unknownChoice};
  }

  /// This function keeps a wrong answer, or clears it once answered right.
  Future<void> recordAnswer(
    String subjectId,
    String questionId,
    int chosenIndex, {
    required bool correct,
  }) async {
    final wrong = await wrongAnswers(subjectId);
    if (correct) {
      wrong.remove(questionId);
    } else {
      wrong[questionId] = chosenIndex;
    }
    final prefs = await SharedPreferences.getInstance();
    await prefs.setString('wrong-$subjectId', jsonEncode(wrong));
  }
}
