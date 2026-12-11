import 'dart:convert';
import 'dart:io';
import 'dart:math';

import 'package:amber_exam_prep/game/amber_exam_builder.dart';
import 'package:amber_exam_prep/game/lives_game.dart';
import 'package:amber_exam_prep/game/millionaire_game.dart';
import 'package:amber_exam_prep/game/question_pool.dart';
import 'package:amber_exam_prep/game/wallet.dart';
import 'package:amber_exam_prep/models.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:shared_preferences/shared_preferences.dart';

// These tests check the game rules: Millionaire ladder and lifelines, Lives, Amber exams, the shop.

/// This function loads one real bank file from the assets folder.
Subject loadBank(String name) =>
    Subject.fromJson(jsonDecode(File('assets/banks/$name.json').readAsStringSync()) as Map<String, dynamic>);

const banks = ['communication', 'ethics', 'python', 'intro_ai', 'discrete_math'];

/// This function starts a Millionaire game on a seeded pool so results repeat.
MillionaireGame newMillionaire() =>
    MillionaireGame(QuestionPool([loadBank('ethics')], random: Random(1)).take(15), random: Random(2));

void main() {
  group('Millionaire', () {
    test('15 right answers win the million', () {
      final game = newMillionaire();
      for (var i = 0; i < 15; i++) {
        expect(game.answer(game.current.question.answerIndex), isTrue);
      }
      expect(game.state, MillionaireState.won);
      expect(game.finalPrize, 1000000);
    });

    test('a wrong answer after question 7 drops to the 1,000 safe level', () {
      final game = newMillionaire();
      for (var i = 0; i < 7; i++) {
        game.answer(game.current.question.answerIndex);
      }
      game.answer((game.current.question.answerIndex + 1) % 4);
      expect(game.state, MillionaireState.lost);
      expect(game.finalPrize, 1000);
    });

    test('walking away keeps everything banked', () {
      final game = newMillionaire();
      for (var i = 0; i < 3; i++) {
        game.answer(game.current.question.answerIndex);
      }
      game.walkAway();
      expect(game.finalPrize, 300);
    });

    test('50:50 hides two wrong options and never the right one', () {
      final game = newMillionaire();
      final hidden = game.useFiftyFifty();
      expect(hidden.length, 2);
      expect(hidden.contains(game.current.question.answerIndex), isFalse);
      expect(game.canUse(Lifeline.fiftyFifty), isFalse);
      expect(game.useFiftyFifty, throwsStateError);
    });

    test('the class poll adds up to 100 and skips hidden options', () {
      final game = newMillionaire();
      final hidden = game.useFiftyFifty();
      final votes = game.useAskTheClass();
      expect(votes.reduce((a, b) => a + b), 100);
      for (final index in hidden) {
        expect(votes[index], 0);
      }
    });

    test('the tutor names an option still on screen', () {
      final game = newMillionaire();
      final hidden = game.useFiftyFifty();
      final advice = game.usePhoneATutor();
      expect(hidden.contains(advice.optionIndex), isFalse);
    });
  });

  group('Lives', () {
    test('three wrong answers end the game', () {
      final game = LivesGame();
      for (var i = 0; i < 3; i++) {
        game.answer(right: false);
      }
      expect(game.isOver, isTrue);
      expect(() => game.answer(right: true), throwsStateError);
    });

    test('five right in a row earn a life and streak bonus points', () {
      final game = LivesGame();
      LivesOutcome? last;
      for (var i = 0; i < 5; i++) {
        last = game.answer(right: true);
      }
      expect(last!.lifeEarned, isTrue);
      expect(game.lives, 4);
      expect(game.points, 10 + 12 + 14 + 16 + 18);
    });

    test('a second chance gives one life back, once', () {
      final game = LivesGame(startingLives: 1)..answer(right: false);
      game.useSecondChance();
      expect(game.lives, 1);
      game.answer(right: false);
      expect(game.useSecondChance, throwsStateError);
    });
  });

  group('Amber exams', () {
    for (final name in banks) {
      test('$name exam has 60 different questions covering every topic', () {
        final subject = loadBank(name);
        final exam = AmberExamBuilder(subject).build();
        expect(exam.questions.length, 60);
        expect(exam.questions.map((q) => q.id).toSet().length, 60);
        final topics = exam.questions.map((q) => q.topicId).toSet();
        expect(topics, subject.topics.map((t) => t.id).toSet());
        for (final topic in subject.topics) {
          expect(exam.questions.where((q) => q.topicId == topic.id).length,
              greaterThanOrEqualTo(AmberExamBuilder.minimumPerTopic));
        }
      });
    }

    test('the same exam comes out every time', () {
      final subject = loadBank('intro_ai');
      final first = AmberExamBuilder(subject).build().questions.map((q) => q.id).toList();
      final second = AmberExamBuilder(subject).build().questions.map((q) => q.id).toList();
      expect(second, first);
    });
  });

  group('Shop', () {
    setUp(() => SharedPreferences.setMockInitialValues({}));

    test('a life upgrade needs enough coins', () async {
      final wallet = Wallet();
      await expectLater(wallet.buyLifeUpgrade(), throwsStateError);
      await wallet.addCoins(200);
      await wallet.buyLifeUpgrade();
      expect(await wallet.startingLives(), 4);
      expect(await wallet.coins(), 50);
    });
  });

  test('the question pool never repeats until the bank is used up', () {
    final subject = loadBank('discrete_math');
    final pool = QuestionPool([subject]);
    final ids = pool.take(subject.questions.length).map((q) => q.question.id).toSet();
    expect(ids.length, subject.questions.length);
  });
}
