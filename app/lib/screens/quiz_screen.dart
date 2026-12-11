import 'package:flutter/material.dart';
import '../widgets/speed_button.dart';

import '../models.dart';
import '../score_store.dart';
import '../speaker.dart';
import '../widgets/code_box.dart';
import 'result_screen.dart';
import '../theme/app_theme.dart';
import '../widgets/colour_parts.dart';

// This file runs a test one question at a time, with read-aloud.

/// This class shows a question, takes an answer and explains it.
class QuizScreen extends StatefulWidget {
  final Subject subject;
  final PracticeTest test;

  const QuizScreen({super.key, required this.subject, required this.test});

  @override
  State<QuizScreen> createState() => _QuizScreenState();
}

class _QuizScreenState extends State<QuizScreen> {
  final Map<int, int> _chosen = {};
  int _current = 0;
  bool _autoRead = Speaker.instance.autoRead;

  Question get _question => widget.test.questions[_current];
  bool get _answered => _chosen.containsKey(_current);

  /// This function counts the answers so far that were right.
  int get _rightCount => _chosen.entries
      .where((e) => widget.test.questions[e.key].answerIndex == e.value)
      .length;

  @override
  void initState() {
    super.initState();
    _loadAutoRead();
  }

  /// This function loads the saved auto-read choice, then reads the first question if on.
  Future<void> _loadAutoRead() async {
    await Speaker.instance.loadAutoRead();
    if (!mounted) return;
    setState(() => _autoRead = Speaker.instance.autoRead);
    _readQuestionIfAuto();
  }

  /// This function turns reading aloud on or off for every test, and says so.
  Future<void> _toggleAutoRead() async {
    final on = !_autoRead;
    setState(() => _autoRead = on);
    await Speaker.instance.setAutoRead(on);
    if (!mounted) return;
    ScaffoldMessenger.of(context)
      ..hideCurrentSnackBar()
      ..showSnackBar(
        SnackBar(
          duration: const Duration(seconds: 2),
          content: Text(
            on
                ? 'Reading aloud is ON'
                : 'Reading aloud is OFF. Tap "Read to me" to hear one question',
          ),
        ),
      );
  }

  @override
  void dispose() {
    Speaker.instance.stop();
    super.dispose();
  }

  /// This function reads the current question when auto-read is on.
  void _readQuestionIfAuto() {
    if (_autoRead) _readQuestion();
  }

  /// This function reads the current question and its options aloud.
  Future<void> _readQuestion() async {
    await Speaker.instance.stop();
    await Speaker.instance.say(
      Speaker.instance.questionScript(_question, _current + 1),
    );
  }

  /// This function records the answer and reads the feedback aloud.
  Future<void> _choose(int optionIndex) async {
    if (_answered) return;
    final question = _question;
    setState(() => _chosen[_current] = optionIndex);
    await ScoreStore().recordAnswer(
      widget.subject.id,
      question.id,
      optionIndex,
      correct: optionIndex == question.answerIndex,
    );
    await Speaker.instance.stop();
    if (_autoRead) {
      await Speaker.instance.say(
        Speaker.instance.feedbackScript(_question, optionIndex),
      );
    }
  }

  /// This function moves to the next question, or finishes the test.
  Future<void> _next() async {
    await Speaker.instance.stop();
    if (_current + 1 < widget.test.questions.length) {
      setState(() => _current++);
      _readQuestionIfAuto();
    } else {
      await _finish();
    }
  }

  /// This function saves the score and opens the results.
  Future<void> _finish() async {
    final questions = widget.test.questions;
    final percent = (_rightCount * 100 / questions.length).round();
    await ScoreStore().recordScore(widget.test.key, percent);
    if (!mounted) return;
    Navigator.pushReplacement(
      context,
      MaterialPageRoute(
        builder: (_) =>
            ResultScreen(test: widget.test, chosen: Map.of(_chosen)),
      ),
    );
  }

  @override
  Widget build(BuildContext context) {
    final total = widget.test.questions.length;
    final topic = widget.subject.topicById(_question.topicId);
    return Scaffold(
      appBar: GradientAppBar(
        gradient: _style.gradient,
        title: Row(
          children: [
            _ScoreBadge(right: _rightCount, answered: _chosen.length),
            const SizedBox(width: 10),
            Flexible(
              child: Text(
                '${_current + 1}/$total · ${widget.test.title}',
                overflow: TextOverflow.ellipsis,
              ),
            ),
          ],
        ),
        actions: [
          const SpeedButton(),
          IconButton(
            tooltip: _autoRead
                ? 'Turn reading aloud off'
                : 'Turn reading aloud on',
            icon: Icon(_autoRead ? Icons.volume_up : Icons.volume_off),
            onPressed: _toggleAutoRead,
          ),
          TextButton(
            style: TextButton.styleFrom(foregroundColor: Colors.white),
            onPressed: _finish,
            child: const Text('End'),
          ),
        ],
        bottom: PreferredSize(
          preferredSize: const Size.fromHeight(6),
          child: LinearProgressIndicator(
            value: (_current + 1) / total,
            minHeight: 6,
            color: AppColours.amber,
            backgroundColor: Colors.white24,
          ),
        ),
      ),
      body: ListView(
        padding: const EdgeInsets.all(16),
        children: [
          _topicPill(topic.name),
          const SizedBox(height: 10),
          if (_question.scenario.isNotEmpty) _scenarioCard(),
          const SizedBox(height: 10),
          Text(
            _question.prompt,
            style: const TextStyle(
              fontFamily: AppTheme.titleFont,
              fontSize: 20,
              fontWeight: FontWeight.w600,
            ),
          ),
          if (_question.code.isNotEmpty) CodeBox(code: _question.code),
          const SizedBox(height: 12),
          for (var i = 0; i < _question.options.length; i++) _optionTile(i),
          if (_answered) _explanationCard(),
          if (_answered && _question.walkthrough.isNotEmpty)
            WalkthroughCard(steps: _question.walkthrough),
          const SizedBox(height: 80),
        ],
      ),
      floatingActionButtonLocation: FloatingActionButtonLocation.centerFloat,
      floatingActionButton: Row(
        mainAxisAlignment: MainAxisAlignment.spaceEvenly,
        children: [
          FloatingActionButton.extended(
            heroTag: 'read',
            onPressed: _readQuestion,
            icon: const Icon(Icons.volume_up),
            label: const Text('Read to me'),
          ),
          FloatingActionButton.extended(
            heroTag: 'next',
            onPressed: _answered ? _next : null,
            backgroundColor: _answered ? null : Theme.of(context).disabledColor,
            icon: const Icon(Icons.arrow_forward),
            label: Text(_current + 1 < total ? 'Next' : 'Finish'),
          ),
        ],
      ),
    );
  }

  SubjectStyle get _style => SubjectStyle.of(widget.subject.id);

  /// This function draws the topic name as a small coloured pill.
  Widget _topicPill(String name) => Align(
    alignment: Alignment.centerLeft,
    child: Container(
      padding: const EdgeInsets.symmetric(horizontal: 12, vertical: 5),
      decoration: BoxDecoration(
        color: _style.main.withValues(alpha: 0.12),
        borderRadius: BorderRadius.circular(20),
      ),
      child: Row(
        mainAxisSize: MainAxisSize.min,
        children: [
          Icon(_style.icon, size: 16, color: _style.main),
          const SizedBox(width: 6),
          Flexible(
            child: Text(
              name,
              style: TextStyle(
                color: _style.main,
                fontWeight: FontWeight.w800,
                fontSize: 13,
              ),
            ),
          ),
        ],
      ),
    ),
  );

  /// This function draws the scenario in a tinted box with a coloured edge.
  Widget _scenarioCard() => Container(
    padding: const EdgeInsets.all(14),
    decoration: BoxDecoration(
      color: _style.light.withValues(alpha: 0.12),
      borderRadius: BorderRadius.circular(16),
      border: Border(left: BorderSide(color: _style.main, width: 5)),
    ),
    child: Text(
      _question.scenario,
      style: const TextStyle(
        fontStyle: FontStyle.italic,
        fontSize: 15,
        height: 1.35,
      ),
    ),
  );

  /// This function builds one answer choice: a coloured letter, then green or red once answered.
  Widget _optionTile(int index) {
    final right = _answered && index == _question.answerIndex;
    final wrong =
        _answered &&
        index == _chosen[_current] &&
        index != _question.answerIndex;
    final edge = right
        ? AppColours.green
        : (wrong ? AppColours.red : _style.main.withValues(alpha: 0.25));
    final fill = right
        ? AppColours.green.withValues(alpha: 0.14)
        : (wrong
              ? AppColours.red.withValues(alpha: 0.12)
              : Theme.of(context).cardTheme.color);
    final badge = right
        ? AppColours.green
        : (wrong ? AppColours.red : _style.main);
    return Padding(
      padding: const EdgeInsets.symmetric(vertical: 5),
      child: Material(
        color: fill,
        borderRadius: BorderRadius.circular(16),
        child: InkWell(
          borderRadius: BorderRadius.circular(16),
          onTap: () => _choose(index),
          child: Container(
            padding: const EdgeInsets.all(12),
            decoration: BoxDecoration(
              borderRadius: BorderRadius.circular(16),
              border: Border.all(color: edge, width: 2),
            ),
            child: Row(
              children: [
                CircleAvatar(
                  radius: 17,
                  backgroundColor: badge,
                  child: right
                      ? const Icon(Icons.check_rounded, color: Colors.white)
                      : (wrong
                            ? const Icon(
                                Icons.close_rounded,
                                color: Colors.white,
                              )
                            : Text(
                                optionLetter(index),
                                style: const TextStyle(
                                  color: Colors.white,
                                  fontWeight: FontWeight.w900,
                                ),
                              )),
                ),
                const SizedBox(width: 12),
                Expanded(
                  child: Text(
                    _question.options[index],
                    style: TextStyle(
                      fontSize: 15,
                      fontWeight: FontWeight.w700,
                      fontFamily: _question.code.isEmpty ? null : 'monospace',
                    ),
                  ),
                ),
              ],
            ),
          ),
        ),
      ),
    );
  }

  /// This function shows whether the answer was right and why, in a green or red card.
  Widget _explanationCard() {
    final chosen = _chosen[_current]!;
    final correct = chosen == _question.answerIndex;
    final colour = correct ? AppColours.green : AppColours.red;
    final whyWrong = correct ? '' : _question.whyOptionIsWrong(chosen);
    return Container(
      margin: const EdgeInsets.only(top: 12),
      padding: const EdgeInsets.all(14),
      decoration: BoxDecoration(
        color: colour.withValues(alpha: 0.08),
        borderRadius: BorderRadius.circular(18),
        border: Border.all(color: colour.withValues(alpha: 0.5), width: 1.5),
      ),
      child: Column(
        crossAxisAlignment: CrossAxisAlignment.start,
        children: [
          Row(
            children: [
              Icon(
                correct ? Icons.celebration_rounded : Icons.school_rounded,
                color: colour,
              ),
              const SizedBox(width: 8),
              Text(
                correct
                    ? 'Correct! Nice one'
                    : 'Answer: ${optionLetter(_question.answerIndex)}',
                style: TextStyle(
                  fontFamily: AppTheme.titleFont,
                  fontSize: 19,
                  color: colour,
                  fontWeight: FontWeight.w600,
                ),
              ),
            ],
          ),
          const SizedBox(height: 8),
          Text(
            _question.explanation,
            style: const TextStyle(height: 1.4, fontSize: 15),
          ),
          if (whyWrong.isNotEmpty) ...[
            const SizedBox(height: 8),
            Text(
              'Why ${optionLetter(chosen)} is wrong: $whyWrong',
              style: TextStyle(
                height: 1.4,
                color: Theme.of(context).colorScheme.onSurfaceVariant,
              ),
            ),
          ],
        ],
      ),
    );
  }
}

/// This class shows how many answers are right so far, e.g. "7/9 right".
class _ScoreBadge extends StatelessWidget {
  final int right;
  final int answered;

  const _ScoreBadge({required this.right, required this.answered});

  @override
  Widget build(BuildContext context) {
    final wrong = answered - right;
    return Tooltip(
      message: '$right right, $wrong wrong so far',
      child: Container(
        padding: const EdgeInsets.symmetric(horizontal: 10, vertical: 4),
        decoration: BoxDecoration(
          color: Colors.white.withValues(alpha: 0.2),
          borderRadius: BorderRadius.circular(20),
        ),
        child: Row(
          mainAxisSize: MainAxisSize.min,
          children: [
            const Icon(Icons.check_circle, color: AppColours.amber, size: 18),
            const SizedBox(width: 4),
            Text(
              '$right/$answered right',
              style: const TextStyle(fontSize: 15, fontWeight: FontWeight.bold),
            ),
          ],
        ),
      ),
    );
  }
}
