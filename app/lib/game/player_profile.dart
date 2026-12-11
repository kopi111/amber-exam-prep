import 'dart:math';

import 'package:shared_preferences/shared_preferences.dart';

// This file remembers the player's game name and a private id for live scores.

/// This class saves the name shown on the leaderboard.
class PlayerProfile {
  /// This function returns the saved name, or an empty string the first time.
  Future<String> name() async =>
      (await SharedPreferences.getInstance()).getString('game-name') ?? '';

  /// This function saves a new name, trimmed to 20 letters.
  Future<void> setName(String name) async {
    final clean = name.trim();
    final short = clean.length > 20 ? clean.substring(0, 20) : clean;
    await (await SharedPreferences.getInstance()).setString('game-name', short);
  }

  /// This function returns this phone's player id, making one the first time.
  Future<String> playerId() async {
    final prefs = await SharedPreferences.getInstance();
    final saved = prefs.getString('game-player-id');
    if (saved != null) return saved;
    final made = _randomId();
    await prefs.setString('game-player-id', made);
    return made;
  }

  /// This function makes a random 16-letter id.
  String _randomId() {
    const letters = 'abcdefghijklmnopqrstuvwxyz0123456789';
    final random = Random.secure();
    return List.generate(
      16,
      (_) => letters[random.nextInt(letters.length)],
    ).join();
  }
}
