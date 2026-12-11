import 'package:flutter/material.dart';

import '../../models.dart';
import '../code_box.dart';
import 'game_theme.dart';

// This file explains an answer: what you picked, the right answer, and why.

/// This class shows the lesson after an answer, in plain words.
class ExplanationPanel extends StatelessWidget {
  final Question question;
  final String topicName;
  final int? chosenIndex;
  final String blankLabel;

  const ExplanationPanel({
    super.key,
    required this.question,
    required this.topicName,
    required this.chosenIndex,
    this.blankLabel = 'Time ran out',
  });

  bool get _right => chosenIndex == question.answerIndex;

  @override
  Widget build(BuildContext context) {
    return Card(
      color: Colors.white,
      margin: const EdgeInsets.symmetric(vertical: 10),
      child: Padding(
        padding: const EdgeInsets.all(14),
        child: Column(
          crossAxisAlignment: CrossAxisAlignment.start,
          children: [
            _heading,
            const SizedBox(height: 8),
            if (!_right) _yourPick,
            _rightAnswer,
            const SizedBox(height: 10),
            const Text(
              'Why',
              style: TextStyle(
                fontWeight: FontWeight.bold,
                color: Colors.black87,
              ),
            ),
            Text(
              question.explanation,
              style: const TextStyle(color: Colors.black87, height: 1.35),
            ),
            if (!_right) _whyNotYours,
            if (question.walkthrough.isNotEmpty)
              WalkthroughCard(steps: question.walkthrough),
            const SizedBox(height: 6),
            Text(
              'Topic: $topicName',
              style: const TextStyle(color: Colors.black54, fontSize: 12),
            ),
          ],
        ),
      ),
    );
  }

  /// This function shows "Correct!", "Not quite" or "Time ran out" in colour.
  Widget get _heading {
    final text = _right
        ? 'Correct!'
        : (chosenIndex == null ? blankLabel : 'Not quite. Learn this one');
    return Row(
      children: [
        Icon(
          _right ? Icons.check_circle : Icons.school,
          color: _right ? GameColours.right : GameColours.wrong,
        ),
        const SizedBox(width: 8),
        Text(
          text,
          style: TextStyle(
            fontSize: 17,
            fontWeight: FontWeight.bold,
            color: _right ? GameColours.right : GameColours.wrong,
          ),
        ),
      ],
    );
  }

  /// This function repeats the wrong pick in red.
  Widget get _yourPick => _line(
    'You picked ${optionLetter(chosenIndex ?? 0)}: ${question.options[chosenIndex ?? 0]}',
    GameColours.wrong,
    Icons.close,
    show: chosenIndex != null,
  );

  /// This function shows the right answer in green.
  Widget get _rightAnswer => _line(
    'Right answer ${optionLetter(question.answerIndex)}: ${question.options[question.answerIndex]}',
    GameColours.right,
    Icons.check,
  );

  /// This function says why the picked option does not fit, pointing back at the key idea.
  Widget get _whyNotYours {
    final written = chosenIndex == null
        ? ''
        : question.whyOptionIsWrong(chosenIndex!);
    final picked = chosenIndex == null
        ? 'No answer was given ($blankLabel).'
        : written.isNotEmpty
        ? written
        : '"${question.options[chosenIndex!]}" does not match what the question asks. '
              'Compare it with the reason above: the right answer is the only option that fits it.';
    return Padding(
      padding: const EdgeInsets.only(top: 8),
      child: Text(
        'Why yours is wrong: $picked',
        style: const TextStyle(color: Colors.black54, height: 1.35),
      ),
    );
  }

  /// This function draws one coloured line with an icon.
  Widget _line(String text, Color colour, IconData icon, {bool show = true}) {
    if (!show) return const SizedBox.shrink();
    return Padding(
      padding: const EdgeInsets.only(top: 4),
      child: Row(
        crossAxisAlignment: CrossAxisAlignment.start,
        children: [
          Icon(icon, color: colour, size: 18),
          const SizedBox(width: 6),
          Expanded(
            child: Text(
              text,
              style: TextStyle(color: colour, fontWeight: FontWeight.w600),
            ),
          ),
        ],
      ),
    );
  }
}
