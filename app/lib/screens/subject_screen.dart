import 'package:flutter/material.dart';

import '../models.dart';
import '../score_store.dart';
import '../test_builder.dart';
import 'documents_screen.dart';
import 'key_points_screen.dart';
import 'notes_screen.dart';
import 'quiz_screen.dart';
import 'wrong_answers_screen.dart';

// This file shows one subject: its topics, notes and practice tests.

/// This class lists the topics and the 25-question tests for a subject.
class SubjectScreen extends StatefulWidget {
  final Subject subject;

  const SubjectScreen({super.key, required this.subject});

  @override
  State<SubjectScreen> createState() => _SubjectScreenState();
}

class _SubjectScreenState extends State<SubjectScreen> {
  final _store = ScoreStore();
  late final TestBuilder _builder = TestBuilder(widget.subject);
  late final List<PracticeTest> _tests = _builder.fixedTests();
  Map<String, int> _best = {};
  int _wrongCount = 0;

  @override
  void initState() {
    super.initState();
    _loadProgress();
  }

  /// This function reads best scores and the wrong-answer count from storage.
  Future<void> _loadProgress() async {
    final best = <String, int>{};
    for (final test in _tests) {
      best[test.key] = await _store.bestScore(test.key);
    }
    final wrong = await _store.wrongAnswers(widget.subject.id);
    if (!mounted) return;
    setState(() {
      _best = best;
      _wrongCount = wrong.length;
    });
  }

  /// This function opens a test and refreshes progress when it closes.
  Future<void> _start(PracticeTest test) async {
    if (test.questions.isEmpty) return;
    await Navigator.push(
      context,
      MaterialPageRoute(
        builder: (_) => QuizScreen(subject: widget.subject, test: test),
      ),
    );
    _loadProgress();
  }

  @override
  Widget build(BuildContext context) {
    final subject = widget.subject;
    return Scaffold(
      appBar: AppBar(title: Text(subject.name)),
      body: ListView(
        padding: const EdgeInsets.all(12),
        children: [
          Card(
            color: Theme.of(context).colorScheme.secondaryContainer,
            child: ListTile(
              leading: const Icon(Icons.lightbulb),
              title: const Text('Key points to know'),
              subtitle: const Text(
                'Definitions, vital facts and traps for this exam',
              ),
              trailing: const Icon(Icons.chevron_right),
              onTap: () => Navigator.push(
                context,
                MaterialPageRoute(
                  builder: (_) => KeyPointsScreen(subjectId: subject.id),
                ),
              ),
            ),
          ),
          const _Heading('Exam topics — tap to study notes'),
          for (final topic in subject.topics) _topicTile(topic),
          Card(
            child: ListTile(
              leading: const Icon(Icons.library_books),
              title: const Text('Course documents'),
              subtitle: const Text('The files these notes came from'),
              trailing: const Icon(Icons.chevron_right),
              onTap: () => Navigator.push(
                context,
                MaterialPageRoute(
                  builder: (_) => DocumentsScreen(subjectId: subject.id),
                ),
              ),
            ),
          ),
          const _Heading('Practice tests (25 questions each)'),
          for (final test in _tests) _testTile(test),
          ListTile(
            leading: const Icon(Icons.shuffle),
            title: const Text('Random 25'),
            subtitle: const Text('A fresh mix from the whole bank'),
            onTap: () => _start(_builder.randomTest()),
          ),
          Card(
            color: Theme.of(context).colorScheme.errorContainer,
            child: ListTile(
              leading: const Icon(Icons.cancel),
              title: const Text('Wrong answers'),
              subtitle: Text('$_wrongCount saved to study and retry'),
              trailing: const Icon(Icons.chevron_right),
              onTap: _openWrongAnswers,
            ),
          ),
        ],
      ),
    );
  }

  /// This function opens this subject's wrong answers and refreshes the count after.
  Future<void> _openWrongAnswers() async {
    await Navigator.push(
      context,
      MaterialPageRoute(
        builder: (_) => WrongAnswersScreen(subjects: [widget.subject]),
      ),
    );
    _loadProgress();
  }

  /// This function builds the row for one topic with notes and a drill.
  Widget _topicTile(Topic topic) {
    final count = widget.subject.questionsForTopic(topic.id).length;
    return Card(
      child: ListTile(
        leading: const Icon(Icons.menu_book),
        title: Text(topic.name),
        subtitle: Text(
          '${topic.notes.length} notes${topic.examples.isEmpty ? '' : ' · ${topic.examples.length} code examples'} · $count questions',
        ),
        onTap: () => Navigator.push(
          context,
          MaterialPageRoute(builder: (_) => NotesScreen(topic: topic)),
        ),
        trailing: IconButton(
          tooltip: 'Drill this topic',
          icon: const Icon(Icons.play_circle),
          onPressed: () => _start(_builder.topicDrill(topic)),
        ),
      ),
    );
  }

  /// This function builds the row for one numbered test with its best score.
  Widget _testTile(PracticeTest test) {
    final best = _best[test.key] ?? -1;
    return Card(
      child: ListTile(
        leading: const Icon(Icons.assignment),
        title: Text(test.title),
        subtitle: Text(best < 0 ? 'Not taken yet' : 'Best score: $best%'),
        trailing: const Icon(Icons.chevron_right),
        onTap: () => _start(test),
      ),
    );
  }
}

/// This class is a small section heading.
class _Heading extends StatelessWidget {
  final String text;

  const _Heading(this.text);

  @override
  Widget build(BuildContext context) {
    return Padding(
      padding: const EdgeInsets.fromLTRB(4, 16, 4, 6),
      child: Text(text, style: Theme.of(context).textTheme.titleSmall),
    );
  }
}
