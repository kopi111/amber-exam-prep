import '../../theme/app_theme.dart';
import '../../widgets/colour_parts.dart';
import 'package:flutter/material.dart';

import '../../models.dart';
import '../../widgets/game/explanation_panel.dart';

// This file shows an Amber exam's mark, the score for each topic, and every wrong answer explained.

/// This class shows the marked paper.
class AmberExamResultScreen extends StatelessWidget {
  final Subject subject;
  final PracticeTest exam;
  final Map<int, int> answers;
  final int secondsUsed;

  const AmberExamResultScreen({
    super.key,
    required this.subject,
    required this.exam,
    required this.answers,
    required this.secondsUsed,
  });

  List<Question> get _questions => exam.questions;

  /// This function tells whether question [index] was answered right.
  bool _isRight(int index) => answers[index] == _questions[index].answerIndex;

  @override
  Widget build(BuildContext context) {
    final right = List.generate(
      _questions.length,
      _isRight,
    ).where((r) => r).length;
    final percent = (right * 100 / _questions.length).round();
    final missed = [
      for (var i = 0; i < _questions.length; i++)
        if (!_isRight(i)) i,
    ];
    return Scaffold(
      appBar: GradientAppBar(
        gradient: SubjectStyle.of(subject.id).gradient,
        title: Text('Results: ${subject.name}'),
      ),
      body: ListView(
        padding: const EdgeInsets.all(16),
        children: [
          _ScoreHeader(
            right: right,
            total: _questions.length,
            percent: percent,
            secondsUsed: secondsUsed,
          ),
          const SizedBox(height: 12),
          Text('By topic', style: Theme.of(context).textTheme.titleMedium),
          for (final topic in subject.topics) _topicBar(context, topic),
          const SizedBox(height: 16),
          Text(
            missed.isEmpty
                ? 'No wrong answers. Excellent!'
                : 'Learn from these ${missed.length}',
            style: Theme.of(context).textTheme.titleMedium,
          ),
          for (final index in missed)
            ExplanationPanel(
              question: _questions[index],
              topicName:
                  'Q${index + 1} · ${subject.topicById(_questions[index].topicId).name}',
              chosenIndex: answers[index],
              blankLabel: 'Left blank',
            ),
        ],
      ),
    );
  }

  /// This function draws one topic's score as a coloured bar.
  Widget _topicBar(BuildContext context, Topic topic) {
    final indexes = [
      for (var i = 0; i < _questions.length; i++)
        if (_questions[i].topicId == topic.id) i,
    ];
    final right = indexes.where(_isRight).length;
    final share = indexes.isEmpty ? 0.0 : right / indexes.length;
    return Padding(
      padding: const EdgeInsets.symmetric(vertical: 6),
      child: Column(
        crossAxisAlignment: CrossAxisAlignment.start,
        children: [
          Text('${topic.name}  ·  $right/${indexes.length}'),
          const SizedBox(height: 4),
          LinearProgressIndicator(
            value: share,
            minHeight: 10,
            borderRadius: BorderRadius.circular(5),
            color: share >= 0.7
                ? Colors.green
                : (share >= 0.5 ? Colors.orange : Colors.red),
          ),
        ],
      ),
    );
  }
}

/// This class shows the big mark, the grade word and the time taken.
class _ScoreHeader extends StatelessWidget {
  final int right;
  final int total;
  final int percent;
  final int secondsUsed;

  const _ScoreHeader({
    required this.right,
    required this.total,
    required this.percent,
    required this.secondsUsed,
  });

  @override
  Widget build(BuildContext context) {
    final verdict = percent >= 80
        ? 'Distinction'
        : (percent >= 65
              ? 'Pass, good work'
              : (percent >= 50 ? 'Pass' : 'Not yet, keep practising'));
    const white = TextStyle(color: Colors.white, fontWeight: FontWeight.w800);
    return Container(
      padding: const EdgeInsets.all(20),
      decoration: BoxDecoration(
        gradient: AppColours.brandGradient,
        borderRadius: BorderRadius.circular(26),
      ),
      child: Column(
        children: [
          ScoreRing(
            percent: percent,
            size: 120,
            colour: AppColours.amber,
            trackColour: Colors.white24,
          ),
          const SizedBox(height: 10),
          Text(
            verdict,
            style: const TextStyle(
              fontFamily: AppTheme.titleFont,
              color: Colors.white,
              fontSize: 24,
            ),
          ),
          Text('$right out of $total right', style: white),
          Text(
            'Time used: ${secondsUsed ~/ 60} min ${secondsUsed % 60} s',
            style: white,
          ),
        ],
      ),
    );
  }
}
