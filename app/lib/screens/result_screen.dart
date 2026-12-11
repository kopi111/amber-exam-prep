import 'package:flutter/material.dart';

import '../models.dart';
import '../theme/app_theme.dart';
import '../widgets/answer_review_card.dart';
import '../widgets/colour_parts.dart';

// This file shows the score with a big coloured ring and lets the student review each wrong answer.

/// This class shows the final score and a review of wrong answers.
class ResultScreen extends StatelessWidget {
  final PracticeTest test;
  final Map<int, int> chosen;

  const ResultScreen({super.key, required this.test, required this.chosen});

  @override
  Widget build(BuildContext context) {
    final questions = test.questions;
    final correct = chosen.entries
        .where((e) => questions[e.key].answerIndex == e.value)
        .length;
    final percent = (correct * 100 / questions.length).round();
    final wrongIndexes = [
      for (var i = 0; i < questions.length; i++)
        if (chosen[i] != questions[i].answerIndex) i,
    ];
    return Scaffold(
      appBar: GradientAppBar(title: Text('${test.title}: results')),
      body: ListView(
        padding: const EdgeInsets.all(16),
        children: [
          _ScoreCard(
            percent: percent,
            correct: correct,
            total: questions.length,
          ),
          if (wrongIndexes.isNotEmpty)
            SectionHeading(
              'Learn from these ${wrongIndexes.length}',
              colour: AppColours.pink,
            ),
          for (final index in wrongIndexes)
            AnswerReviewCard(
              number: index + 1,
              question: questions[index],
              chosenIndex: chosen[index],
            ),
        ],
      ),
    );
  }
}

/// This class is the big score card: ring, cheer and the pass mark.
class _ScoreCard extends StatelessWidget {
  final int percent;
  final int correct;
  final int total;

  const _ScoreCard({
    required this.percent,
    required this.correct,
    required this.total,
  });

  /// This function picks a cheer and emoji for the score.
  (String, String) get _cheer => percent >= 80
      ? ('Superstar!', '🏆')
      : percent >= 60
      ? ('You passed!', '🎉')
      : percent >= 40
      ? ('Getting there!', '💪')
      : ('Keep going!', '📚');

  @override
  Widget build(BuildContext context) {
    final (words, emoji) = _cheer;
    return Container(
      padding: const EdgeInsets.all(20),
      decoration: BoxDecoration(
        gradient: AppColours.brandGradient,
        borderRadius: BorderRadius.circular(26),
      ),
      child: Column(
        children: [
          Text(emoji, style: const TextStyle(fontSize: 44)),
          Text(
            words,
            style: const TextStyle(
              fontFamily: AppTheme.titleFont,
              color: Colors.white,
              fontSize: 28,
              fontWeight: FontWeight.w600,
            ),
          ),
          const SizedBox(height: 14),
          ScoreRing(
            percent: percent,
            size: 120,
            colour: AppColours.amber,
            trackColour: Colors.white24,
          ),
          const SizedBox(height: 12),
          Text(
            '$correct of $total correct · pass mark is 60%',
            style: const TextStyle(
              color: Colors.white,
              fontWeight: FontWeight.w800,
            ),
          ),
        ],
      ),
    );
  }
}
