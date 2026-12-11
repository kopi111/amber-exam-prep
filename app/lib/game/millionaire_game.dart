import 'dart:math';

import 'question_pool.dart';

// This file holds the rules of the Millionaire mode: 15 questions up a prize ladder.

/// The three helps a player can use once each.
enum Lifeline { fiftyFifty, askTheClass, phoneATutor }

/// Where the game stands after an answer.
enum MillionaireState { playing, won, lost, walkedAway }

/// This class is what the tutor says on the phone: a pick and how sure they are.
class TutorAdvice {
  final int optionIndex;
  final int confidence;

  const TutorAdvice(this.optionIndex, this.confidence);
}

/// This class runs one Millionaire game: ladder, safe levels, lifelines and walking away.
class MillionaireGame {
  /// The prize for each of the 15 questions, lowest first.
  static const ladder = [
    100,
    200,
    300,
    500,
    1000,
    2000,
    4000,
    8000,
    16000,
    32000,
    64000,
    125000,
    250000,
    500000,
    1000000,
  ];

  /// The question numbers (1-based) whose prize is kept even after a wrong answer.
  static const safeLevels = {5, 10};

  final List<GameQuestion> questions;
  final Random _random;
  final Set<Lifeline> _used = {};
  final Map<int, Set<int>> _hidden = {};
  int _level = 0;
  MillionaireState _state = MillionaireState.playing;

  MillionaireGame(this.questions, {Random? random})
    : assert(questions.length == ladder.length),
      _random = random ?? Random();

  /// This function returns the current question, numbered from 0.
  int get level => _level;
  MillionaireState get state => _state;
  GameQuestion get current => questions[_level];

  /// This function returns the prize for answering the current question right.
  int get prizeForCurrent => ladder[_level];

  /// This function returns what the player has banked by answering so far.
  int get banked => _level == 0 ? 0 : ladder[_level - 1];

  /// This function returns the prize kept if the current question is answered wrong.
  int get safeAmount {
    var safe = 0;
    for (var number = 1; number <= _level; number++) {
      if (safeLevels.contains(number)) safe = ladder[number - 1];
    }
    return safe;
  }

  /// This function returns the money the player leaves with now that the game is over.
  int get finalPrize => switch (_state) {
    MillionaireState.won => ladder.last,
    MillionaireState.walkedAway => banked,
    MillionaireState.lost => safeAmount,
    MillionaireState.playing => banked,
  };

  /// This function returns the shop coins paid at the end: 1 per 1,000 won plus 2 per question passed.
  int get coinsEarned => finalPrize ~/ 1000 + _level * 2;

  /// This function gives the seconds allowed: 30 for questions 1-5, 45 for 6-10, 60 after.
  int get secondsAllowed => _level < 5 ? 30 : (_level < 10 ? 45 : 60);

  /// This function tells whether a lifeline is still unused.
  bool canUse(Lifeline lifeline) =>
      _state == MillionaireState.playing && !_used.contains(lifeline);

  /// This function returns the options taken away by 50:50 on the current question.
  Set<int> get hiddenOptions => _hidden[_level] ?? const {};

  /// This function locks in an answer, moving up the ladder or ending the game.
  bool answer(int optionIndex) {
    _requirePlaying();
    final right = optionIndex == current.question.answerIndex;
    if (!right) {
      _state = MillionaireState.lost;
    } else if (_level == ladder.length - 1) {
      _state = MillionaireState.won;
    } else {
      _level++;
    }
    return right;
  }

  /// This function ends the game as a wrong answer when the clock runs out.
  void timeUp() {
    _requirePlaying();
    _state = MillionaireState.lost;
  }

  /// This function leaves with the money banked so far.
  void walkAway() {
    _requirePlaying();
    _state = MillionaireState.walkedAway;
  }

  /// This function removes two wrong options from the current question.
  Set<int> useFiftyFifty() {
    _spend(Lifeline.fiftyFifty);
    final wrong = _wrongOptions()..shuffle(_random);
    final removed = wrong.take(2).toSet();
    _hidden[_level] = removed;
    return removed;
  }

  /// This function polls the class: the right option usually gets the biggest share.
  List<int> useAskTheClass() {
    _spend(Lifeline.askTheClass);
    final options = current.question.options.length;
    final votes = List<int>.filled(options, 0);
    final rightShare = _level < 5 ? 65 : (_level < 10 ? 50 : 38);
    final favoured = _random.nextInt(100) < 85
        ? current.question.answerIndex
        : _randomVisibleWrong();
    votes[favoured] = rightShare + _random.nextInt(15);
    _shareRest(votes, favoured);
    return votes;
  }

  /// This function phones the tutor, who is right most of the time but not always.
  TutorAdvice usePhoneATutor() {
    _spend(Lifeline.phoneATutor);
    final accuracy = _level < 5 ? 90 : (_level < 10 ? 80 : 65);
    final right = _random.nextInt(100) < accuracy;
    final pick = right ? current.question.answerIndex : _randomVisibleWrong();
    final confidence = right
        ? 70 + _random.nextInt(26)
        : 40 + _random.nextInt(30);
    return TutorAdvice(pick, confidence);
  }

  /// This function marks a lifeline used, refusing one already spent.
  void _spend(Lifeline lifeline) {
    if (!canUse(lifeline)) throw StateError('$lifeline already used');
    _used.add(lifeline);
  }

  /// This function stops moves once the game has ended.
  void _requirePlaying() {
    if (_state != MillionaireState.playing) throw StateError('Game is over');
  }

  /// This function lists the wrong options still showing on screen.
  List<int> _wrongOptions() => [
    for (var i = 0; i < current.question.options.length; i++)
      if (i != current.question.answerIndex && !hiddenOptions.contains(i)) i,
  ];

  /// This function picks one wrong option that is still showing.
  int _randomVisibleWrong() {
    final wrong = _wrongOptions();
    return wrong[_random.nextInt(wrong.length)];
  }

  /// This function shares the leftover votes among the other visible options so the total is 100.
  void _shareRest(List<int> votes, int favoured) {
    final others = [
      for (var i = 0; i < votes.length; i++)
        if (i != favoured && !hiddenOptions.contains(i)) i,
    ];
    var left = 100 - votes[favoured];
    for (var n = 0; n < others.length; n++) {
      final share = n == others.length - 1 ? left : _random.nextInt(left + 1);
      votes[others[n]] = share;
      left -= share;
    }
  }
}
