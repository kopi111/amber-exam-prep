import 'dart:async';

import '../../game/leaderboard.dart';
import '../../game/player_profile.dart';

// This file links a game screen to the live leaderboard: progress while playing, score at the end.

/// This class posts one game's live progress and final score under the player's name.
class GameSession {
  final GameMode mode;
  final String subjectId;
  String _name = '';
  String _playerId = '';

  GameSession(this.mode, this.subjectId);

  /// This function loads the player's name and id before the first update.
  Future<void> start() async {
    final profile = PlayerProfile();
    _name = await profile.name();
    _playerId = await profile.playerId();
  }

  /// This function shows the current score under "Playing now" (does not wait for the network).
  void progress(int score, String detail) {
    if (_name.isEmpty) return;
    unawaited(
      Leaderboard.instance.updateLive(_entry(score, detail), _playerId),
    );
  }

  /// This function posts the final score and leaves "Playing now".
  void finish(int score, String detail) {
    if (_name.isEmpty) return;
    unawaited(Leaderboard.instance.postScore(_entry(score, detail), _playerId));
    unawaited(Leaderboard.instance.endLive(_playerId));
  }

  /// This function leaves "Playing now" without posting, e.g. when the player quits.
  void abandon() {
    if (_playerId.isEmpty) return;
    unawaited(Leaderboard.instance.endLive(_playerId));
  }

  /// This function builds the row sent to Firebase.
  ScoreEntry _entry(int score, String detail) => ScoreEntry(
    name: _name,
    mode: mode,
    subject: subjectId,
    score: score,
    detail: detail,
  );
}
