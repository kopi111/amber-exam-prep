// This file holds the rules of the 3 Lives mode: answer until your lives run out.

/// This class is what happened after one answer in the Lives mode.
class LivesOutcome {
  final bool right;
  final int pointsGained;
  final bool lifeEarned;

  const LivesOutcome({
    required this.right,
    required this.pointsGained,
    required this.lifeEarned,
  });
}

/// This class keeps lives, points and the right-answer streak for one Lives game.
class LivesGame {
  static const pointsPerRight = 10;
  static const streakForLife = 5;
  static const maxLives = 6;

  int _lives;
  int _points = 0;
  int _streak = 0;
  int _right = 0;
  int _answered = 0;
  bool _secondChanceUsed = false;

  LivesGame({int startingLives = 3}) : _lives = startingLives;

  int get lives => _lives;
  int get points => _points;
  int get streak => _streak;
  int get rightCount => _right;
  int get answered => _answered;
  bool get isOver => _lives <= 0;
  bool get secondChanceUsed => _secondChanceUsed;

  /// This function scores one answer: points and a streak bonus when right, a life lost when wrong.
  LivesOutcome answer({required bool right}) {
    if (isOver) throw StateError('No lives left');
    _answered++;
    return right ? _scoreRight() : _scoreWrong();
  }

  /// This function brings the player back with one life, once per game.
  void useSecondChance() {
    if (!isOver || _secondChanceUsed) {
      throw StateError('Second chance not allowed');
    }
    _secondChanceUsed = true;
    _lives = 1;
  }

  /// This function adds points for a right answer and a life for every 5 in a row.
  LivesOutcome _scoreRight() {
    _right++;
    _streak++;
    final gained = pointsPerRight + (_streak - 1) * 2;
    _points += gained;
    final earned = _streak % streakForLife == 0 && _lives < maxLives;
    if (earned) _lives++;
    return LivesOutcome(right: true, pointsGained: gained, lifeEarned: earned);
  }

  /// This function takes a life and resets the streak for a wrong or timed-out answer.
  LivesOutcome _scoreWrong() {
    _lives--;
    _streak = 0;
    return const LivesOutcome(right: false, pointsGained: 0, lifeEarned: false);
  }
}
