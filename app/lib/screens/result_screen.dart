import 'package:flutter/material.dart';

import '../models.dart';
import '../widgets/answer_review_card.dart';

// This file shows the score and lets the student review each answer.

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
      appBar: AppBar(title: Text('${test.title} — results')),
      body: ListView(
        padding: const EdgeInsets.all(16),
        children: [
          Center(
            child: Text(
              '$percent%',
              style: Theme.of(context).textTheme.displayMedium,
            ),
          ),
          Center(
            child: Text(
              '$correct of ${questions.length} correct · pass mark is 60%',
            ),
          ),
          const SizedBox(height: 16),
          if (wrongIndexes.isNotEmpty)
            Text(
              'Review (${wrongIndexes.length})',
              style: Theme.of(context).textTheme.titleMedium,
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
