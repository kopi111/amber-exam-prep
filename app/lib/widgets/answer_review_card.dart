import 'package:flutter/material.dart';

import '../models.dart';
import 'code_box.dart';

// This file shows one wrongly answered question with the right answer.

/// This class shows one missed or skipped question with the right answer.
class AnswerReviewCard extends StatelessWidget {
  final int number;
  final Question question;
  final int? chosenIndex;
  final String noChoiceText;

  const AnswerReviewCard({
    super.key,
    required this.number,
    required this.question,
    required this.chosenIndex,
    this.noChoiceText = 'Skipped',
  });

  @override
  Widget build(BuildContext context) {
    final choice = chosenIndex;
    final yours =
        choice == null || choice < 0 || choice >= question.options.length
        ? noChoiceText
        : 'You chose ${optionLetter(choice)}: ${question.options[choice]}';
    return Card(
      child: Padding(
        padding: const EdgeInsets.all(12),
        child: Column(
          crossAxisAlignment: CrossAxisAlignment.start,
          children: [
            if (question.scenario.isNotEmpty)
              Text(
                question.scenario,
                style: const TextStyle(fontStyle: FontStyle.italic),
              ),
            Text(
              'Q$number. ${question.prompt}',
              style: const TextStyle(fontWeight: FontWeight.bold),
            ),
            if (question.code.isNotEmpty) CodeBox(code: question.code),
            const SizedBox(height: 6),
            Text(
              yours,
              style: TextStyle(color: Theme.of(context).colorScheme.error),
            ),
            Text(
              'Answer ${optionLetter(question.answerIndex)}: '
              '${question.options[question.answerIndex]}',
              style: const TextStyle(color: Colors.green),
            ),
            const SizedBox(height: 6),
            Text(question.explanation),
            if (question.walkthrough.isNotEmpty)
              WalkthroughCard(steps: question.walkthrough),
          ],
        ),
      ),
    );
  }
}
