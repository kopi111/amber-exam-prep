import 'package:flutter/material.dart';

import '../models.dart';
import 'code_box.dart';
import '../theme/app_theme.dart';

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
              style: const TextStyle(fontWeight: FontWeight.w900, fontSize: 16),
            ),
            if (question.code.isNotEmpty) CodeBox(code: question.code),
            const SizedBox(height: 8),
            _pill(yours, AppColours.red, Icons.close_rounded),
            _pill(
              'Answer ${optionLetter(question.answerIndex)}: '
              '${question.options[question.answerIndex]}',
              AppColours.green,
              Icons.check_rounded,
            ),
            const SizedBox(height: 8),
            Text(question.explanation, style: const TextStyle(height: 1.4)),
            if (choice != null && question.whyOptionIsWrong(choice).isNotEmpty)
              Padding(
                padding: const EdgeInsets.only(top: 6),
                child: Text(
                  'Why ${optionLetter(choice)} is wrong: ${question.whyOptionIsWrong(choice)}',
                  style: TextStyle(
                    height: 1.4,
                    color: Theme.of(context).colorScheme.onSurfaceVariant,
                  ),
                ),
              ),
            if (question.walkthrough.isNotEmpty)
              WalkthroughCard(steps: question.walkthrough),
          ],
        ),
      ),
    );
  }

  /// This function draws one tinted line with an icon, red for your pick and green for the answer.
  Widget _pill(String text, Color colour, IconData icon) => Container(
    margin: const EdgeInsets.only(top: 4),
    padding: const EdgeInsets.symmetric(horizontal: 10, vertical: 7),
    decoration: BoxDecoration(
      color: colour.withValues(alpha: 0.1),
      borderRadius: BorderRadius.circular(12),
    ),
    child: Row(
      crossAxisAlignment: CrossAxisAlignment.start,
      children: [
        Icon(icon, color: colour, size: 18),
        const SizedBox(width: 6),
        Expanded(
          child: Text(
            text,
            style: TextStyle(color: colour, fontWeight: FontWeight.w800),
          ),
        ),
      ],
    ),
  );
}
