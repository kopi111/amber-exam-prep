import '../theme/app_theme.dart';
import '../widgets/colour_parts.dart';
import 'package:flutter/material.dart';

import '../models.dart';
import '../score_store.dart';
import '../test_builder.dart';
import '../widgets/answer_review_card.dart';
import 'quiz_screen.dart';

// This file keeps every question answered wrongly, so it can be studied and retried.

/// This class lists the wrong answers for one or more subjects.
class WrongAnswersScreen extends StatefulWidget {
  final List<Subject> subjects;

  const WrongAnswersScreen({super.key, required this.subjects});

  @override
  State<WrongAnswersScreen> createState() => _WrongAnswersScreenState();
}

class _WrongAnswersScreenState extends State<WrongAnswersScreen> {
  final _store = ScoreStore();
  Map<String, Map<String, int>>? _wrongBySubject;

  @override
  void initState() {
    super.initState();
    _load();
  }

  /// This function reads the saved wrong answers for every subject shown.
  Future<void> _load() async {
    final wrongBySubject = <String, Map<String, int>>{};
    for (final subject in widget.subjects) {
      wrongBySubject[subject.id] = await _store.wrongAnswers(subject.id);
    }
    if (!mounted) return;
    setState(() => _wrongBySubject = wrongBySubject);
  }

  /// This function starts a retry test of one subject's wrong answers.
  Future<void> _retry(Subject subject, Set<String> wrongIds) async {
    await Navigator.push(
      context,
      MaterialPageRoute(
        builder: (_) => QuizScreen(
          subject: subject,
          test: TestBuilder(subject).wrongAnswersTest(wrongIds),
        ),
      ),
    );
    _load();
  }

  @override
  Widget build(BuildContext context) {
    final wrongBySubject = _wrongBySubject;
    return Scaffold(
      appBar: const GradientAppBar(
        gradient: LinearGradient(colors: [AppColours.red, AppColours.pink]),
        title: Text('Wrong Answers'),
      ),
      body: wrongBySubject == null
          ? const Center(child: CircularProgressIndicator())
          : _body(wrongBySubject),
    );
  }

  /// This function builds the list, or a message when nothing is wrong yet.
  Widget _body(Map<String, Map<String, int>> wrongBySubject) {
    final total = wrongBySubject.values.fold(0, (sum, w) => sum + w.length);
    if (total == 0) {
      return const Center(
        child: Padding(
          padding: EdgeInsets.all(24),
          child: Text(
            'No wrong answers saved.\nQuestions you get wrong in any test appear here.',
            textAlign: TextAlign.center,
          ),
        ),
      );
    }
    return ListView(
      padding: const EdgeInsets.all(12),
      children: [
        Text(
          '$total question${total == 1 ? '' : 's'} to learn. '
          'A question leaves this list once you answer it right.',
        ),
        for (final subject in widget.subjects)
          ..._subjectSection(subject, wrongBySubject[subject.id]!),
      ],
    );
  }

  /// This function builds one subject's heading, retry button and questions.
  List<Widget> _subjectSection(Subject subject, Map<String, int> wrong) {
    if (wrong.isEmpty) return const [];
    final questions = subject.questions
        .where((q) => wrong.containsKey(q.id))
        .toList();
    return [
      SectionHeading(
        '${subject.name} (${questions.length})',
        colour: SubjectStyle.of(subject.id).main,
      ),
      FilledButton.icon(
        style: FilledButton.styleFrom(
          backgroundColor: SubjectStyle.of(subject.id).main,
        ),
        onPressed: () => _retry(subject, wrong.keys.toSet()),
        icon: const Icon(Icons.replay),
        label: Text('Retry these ${questions.length}'),
      ),
      for (var i = 0; i < questions.length; i++)
        AnswerReviewCard(
          number: i + 1,
          question: questions[i],
          chosenIndex: wrong[questions[i].id],
          noChoiceText: 'You got this wrong before',
        ),
    ];
  }
}
