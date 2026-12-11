import 'package:cloud_firestore/cloud_firestore.dart';
import 'package:firebase_core/firebase_core.dart';
import 'package:flutter/foundation.dart';

import '../firebase_options.dart';

// This file sends scores to Firebase and reads the live leaderboard back.

/// The game modes that post scores.
enum GameMode { millionaire, lives, exam }

/// This class is one row on the board: a finished game or a game in progress.
class ScoreEntry {
  final String name;
  final GameMode mode;
  final String subject;
  final int score;
  final String detail;
  final DateTime? at;

  const ScoreEntry({
    required this.name,
    required this.mode,
    required this.subject,
    required this.score,
    this.detail = '',
    this.at,
  });

  /// This function reads a row from a Firestore document.
  factory ScoreEntry.fromMap(Map<String, dynamic> data) => ScoreEntry(
    name: data['name'] as String? ?? '?',
    mode: GameMode.values.byName(data['mode'] as String? ?? 'lives'),
    subject: data['subject'] as String? ?? '',
    score: (data['score'] as num?)?.toInt() ?? 0,
    detail: data['detail'] as String? ?? '',
    at: (data['at'] as Timestamp?)?.toDate(),
  );

  /// This function writes the row for Firestore, stamped with the server time.
  Map<String, dynamic> toMap() => {
    'name': name,
    'mode': mode.name,
    'subject': subject,
    'score': score,
    'detail': detail,
    'at': FieldValue.serverTimestamp(),
  };
}

/// This class wraps Firestore so the game keeps working when the phone is offline.
class Leaderboard {
  Leaderboard._();

  static final instance = Leaderboard._();
  static const liveWindow = Duration(minutes: 3);

  bool _ready = false;

  /// This function tells whether Firebase started.
  bool get isOnline => _ready;

  /// This function starts Firebase once; if it fails, games still run without the board.
  Future<void> start() async {
    if (_ready) return;
    try {
      await Firebase.initializeApp(
        options: AmberFirebaseOptions.currentPlatform,
      );
      _ready = true;
    } on Object catch (error) {
      debugPrint('Leaderboard offline: $error');
    }
  }

  /// This function posts a finished game's score.
  Future<void> postScore(ScoreEntry entry, String playerId) async {
    if (!_ready) return;
    await _guard(
      () =>
          _db.collection('scores').add({...entry.toMap(), 'player': playerId}),
    );
  }

  /// This function shows the player's game in progress to everyone.
  Future<void> updateLive(ScoreEntry entry, String playerId) async {
    if (!_ready) return;
    await _guard(() => _db.collection('live').doc(playerId).set(entry.toMap()));
  }

  /// This function removes the player from "Playing now" when their game ends.
  Future<void> endLive(String playerId) async {
    if (!_ready) return;
    await _guard(() => _db.collection('live').doc(playerId).delete());
  }

  /// This function streams the top 25 finished scores for one mode, updating live.
  Stream<List<ScoreEntry>> topScores(GameMode mode) {
    if (!_ready) return Stream.value(const []);
    return _db
        .collection('scores')
        .where('mode', isEqualTo: mode.name)
        .orderBy('score', descending: true)
        .limit(25)
        .snapshots()
        .map(_rows);
  }

  /// This function streams the games being played in the last 3 minutes.
  Stream<List<ScoreEntry>> playingNow() {
    if (!_ready) return Stream.value(const []);
    return _db
        .collection('live')
        .orderBy('at', descending: true)
        .limit(30)
        .snapshots()
        .map(_rows)
        .map(_recentOnly);
  }

  FirebaseFirestore get _db => FirebaseFirestore.instance;

  /// This function turns query results into rows.
  List<ScoreEntry> _rows(QuerySnapshot<Map<String, dynamic>> snapshot) =>
      snapshot.docs.map((doc) => ScoreEntry.fromMap(doc.data())).toList();

  /// This function drops games that have gone quiet for over 3 minutes.
  List<ScoreEntry> _recentOnly(List<ScoreEntry> rows) {
    final cutoff = DateTime.now().subtract(liveWindow);
    return rows
        .where((row) => row.at == null || row.at!.isAfter(cutoff))
        .toList();
  }

  /// This function runs a Firestore write and logs, rather than crashes on, a network failure.
  Future<void> _guard(Future<void> Function() write) async {
    try {
      await write();
    } on Object catch (error) {
      debugPrint('Leaderboard write failed: $error');
    }
  }
}
