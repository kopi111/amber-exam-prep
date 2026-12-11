import 'package:flutter/material.dart';

// This file holds the colours shared by the game screens: deep purple stage, gold highlights.

/// This class names the game colours in one place.
class GameColours {
  static const stageTop = Color(0xFF1A0B3D);
  static const stageBottom = Color(0xFF3B1172);
  static const gold = Color(0xFFFFC94A);
  static const option = Color(0xFF241256);
  static const optionEdge = Color(0xFF7E5CD9);
  static const picked = Color(0xFFF5A524);
  static const right = Color(0xFF2EAF62);
  static const wrong = Color(0xFFD64545);
  static const heart = Color(0xFFFF4D6D);

  /// The dark gradient behind every game screen.
  static const stage = BoxDecoration(
    gradient: LinearGradient(
      begin: Alignment.topCenter,
      end: Alignment.bottomCenter,
      colors: [stageTop, stageBottom],
    ),
  );
}

/// This function formats 125000 as "125,000".
String withCommas(int value) {
  final digits = value.toString();
  final out = StringBuffer();
  for (var i = 0; i < digits.length; i++) {
    if (i > 0 && (digits.length - i) % 3 == 0) out.write(',');
    out.write(digits[i]);
  }
  return out.toString();
}
