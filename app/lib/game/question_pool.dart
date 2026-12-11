import 'dart:math';

import '../models.dart';

// This file deals out game questions from one subject or from every subject.

/// This class is one question together with the subject it came from.
class GameQuestion {
  final Subject subject;
  final Question question;

  const GameQuestion(this.subject, this.question);

  /// This function names the topic the question belongs to.
  String get topicName => subject.topicById(question.topicId).name;
}

/// This class hands out shuffled questions and refills itself when it runs dry.
class QuestionPool {
  final List<Subject> subjects;
  final Random _random;
  final List<GameQuestion> _deck = [];

  QuestionPool(this.subjects, {Random? random}) : _random = random ?? Random();

  /// This function names the pool: one subject's name or "All subjects".
  String get label =>
      subjects.length == 1 ? subjects.first.name : 'All subjects';

  /// This function gives a short id for scores: the subject id or "mixed".
  String get subjectId => subjects.length == 1 ? subjects.first.id : 'mixed';

  /// This function returns the next question, reshuffling the bank once all are used.
  GameQuestion next() {
    if (_deck.isEmpty) _refill();
    return _deck.removeLast();
  }

  /// This function returns [count] different questions.
  List<GameQuestion> take(int count) => List.generate(count, (_) => next());

  /// This function puts every question of the chosen subjects back, shuffled.
  void _refill() {
    for (final subject in subjects) {
      _deck.addAll(subject.questions.map((q) => GameQuestion(subject, q)));
    }
    _deck.shuffle(_random);
  }
}
