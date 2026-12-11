import 'package:flutter/material.dart';

import '../models.dart';
import '../score_store.dart';
import '../test_builder.dart';
import '../theme/app_theme.dart';
import '../widgets/colour_parts.dart';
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

  SubjectStyle get _style => SubjectStyle.of(widget.subject.id);

  @override
  Widget build(BuildContext context) {
    final subject = widget.subject;
    return Scaffold(
      body: CustomScrollView(
        slivers: [
          _header(subject),
          SliverPadding(
            padding: const EdgeInsets.fromLTRB(14, 8, 14, 30),
            sliver: SliverList.list(
              children: [
                ColourTile(
                  icon: Icons.lightbulb_rounded,
                  gradient: const LinearGradient(
                    colors: [AppColours.amber, AppColours.orange],
                  ),
                  title: 'Key points to know',
                  subtitle: 'Definitions, vital facts and traps for this exam',
                  onTap: () => Navigator.push(
                    context,
                    MaterialPageRoute(
                      builder: (_) => KeyPointsScreen(subjectId: subject.id),
                    ),
                  ),
                ),
                ColourTile(
                  icon: Icons.replay_circle_filled_rounded,
                  gradient: const LinearGradient(
                    colors: [AppColours.pink, AppColours.red],
                  ),
                  title: 'Wrong answers',
                  subtitle: '$_wrongCount saved to study and retry',
                  onTap: _openWrongAnswers,
                ),
                SectionHeading(
                  'Topics: tap to study, ▶ to drill',
                  colour: _style.main,
                ),
                for (final topic in subject.topics) _topicTile(topic),
                SectionHeading(
                  'Practice tests (25 questions)',
                  colour: _style.main,
                ),
                _testGrid(),
                const SizedBox(height: 8),
                ColourTile(
                  icon: Icons.shuffle_rounded,
                  gradient: _style.gradient,
                  title: 'Random 25',
                  subtitle: 'A fresh mix from the whole bank',
                  onTap: () => _start(_builder.randomTest()),
                ),
                ColourTile(
                  icon: Icons.auto_stories_rounded,
                  gradient: const LinearGradient(
                    colors: [AppColours.teal, Color(0xFF3DDC97)],
                  ),
                  title: 'Course documents',
                  subtitle: 'The files these notes came from',
                  onTap: () => Navigator.push(
                    context,
                    MaterialPageRoute(
                      builder: (_) => DocumentsScreen(subjectId: subject.id),
                    ),
                  ),
                ),
              ],
            ),
          ),
        ],
      ),
    );
  }

  /// This function builds the tall gradient header with the subject's icon and numbers.
  Widget _header(Subject subject) {
    return SliverAppBar(
      pinned: true,
      expandedHeight: 190,
      backgroundColor: _style.main,
      foregroundColor: Colors.white,
      flexibleSpace: FlexibleSpaceBar(
        titlePadding: const EdgeInsetsDirectional.only(
          start: 54,
          bottom: 14,
          end: 16,
        ),
        title: Text(
          subject.name,
          style: const TextStyle(
            fontFamily: AppTheme.titleFont,
            fontSize: 18,
            color: Colors.white,
          ),
        ),
        background: DecoratedBox(
          decoration: BoxDecoration(gradient: _style.gradient),
          child: Stack(
            children: [
              Positioned(
                right: -10,
                top: 20,
                child: Icon(
                  _style.icon,
                  size: 150,
                  color: Colors.white.withValues(alpha: 0.16),
                ),
              ),
              Positioned(
                left: 18,
                bottom: 52,
                child: Text(
                  '${subject.topics.length} topics  ·  ${subject.questions.length} questions  ·  ${_tests.length} tests',
                  style: const TextStyle(
                    color: Colors.white,
                    fontWeight: FontWeight.w800,
                  ),
                ),
              ),
            ],
          ),
        ),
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

  /// This function builds the row for one topic with notes and a drill button.
  Widget _topicTile(Topic topic) {
    final count = widget.subject.questionsForTopic(topic.id).length;
    final number = widget.subject.topics.indexOf(topic) + 1;
    return Card(
      clipBehavior: Clip.antiAlias,
      child: InkWell(
        onTap: () => Navigator.push(
          context,
          MaterialPageRoute(builder: (_) => NotesScreen(topic: topic)),
        ),
        child: Padding(
          padding: const EdgeInsets.all(12),
          child: Row(
            children: [
              CircleAvatar(
                backgroundColor: _style.main.withValues(alpha: 0.12),
                child: Text(
                  '$number',
                  style: TextStyle(
                    color: _style.main,
                    fontWeight: FontWeight.w900,
                  ),
                ),
              ),
              const SizedBox(width: 12),
              Expanded(
                child: Column(
                  crossAxisAlignment: CrossAxisAlignment.start,
                  children: [
                    Text(
                      topic.name,
                      style: const TextStyle(
                        fontWeight: FontWeight.w800,
                        fontSize: 15,
                      ),
                    ),
                    Text(
                      '${topic.notes.length} notes${topic.examples.isEmpty ? '' : ' · ${topic.examples.length} code examples'} · $count questions',
                      style: TextStyle(
                        color: Theme.of(context).colorScheme.onSurfaceVariant,
                        fontSize: 13,
                      ),
                    ),
                  ],
                ),
              ),
              IconButton.filled(
                tooltip: 'Drill this topic',
                style: IconButton.styleFrom(backgroundColor: _style.main),
                icon: const Icon(Icons.play_arrow_rounded, color: Colors.white),
                onPressed: () => _start(_builder.topicDrill(topic)),
              ),
            ],
          ),
        ),
      ),
    );
  }

  /// This function lays the numbered tests out as score cards, three to a row.
  Widget _testGrid() => GridView.count(
    crossAxisCount: 3,
    shrinkWrap: true,
    physics: const NeverScrollableScrollPhysics(),
    mainAxisSpacing: 8,
    crossAxisSpacing: 8,
    childAspectRatio: 0.95,
    children: [for (final test in _tests) _testTile(test)],
  );

  /// This function builds one test card with its best score ring.
  Widget _testTile(PracticeTest test) {
    final best = _best[test.key] ?? -1;
    return Card(
      margin: EdgeInsets.zero,
      clipBehavior: Clip.antiAlias,
      child: InkWell(
        onTap: () => _start(test),
        child: Column(
          mainAxisAlignment: MainAxisAlignment.center,
          children: [
            ScoreRing(percent: best, colour: best < 0 ? _style.main : null),
            const SizedBox(height: 6),
            Text(
              test.title,
              style: const TextStyle(fontWeight: FontWeight.w900),
            ),
            Text(
              best < 0 ? 'Start' : 'Best',
              style: TextStyle(
                color: _style.main,
                fontSize: 12,
                fontWeight: FontWeight.w700,
              ),
            ),
          ],
        ),
      ),
    );
  }
}
