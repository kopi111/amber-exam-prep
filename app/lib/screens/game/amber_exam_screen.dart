import '../../theme/app_theme.dart';
import '../../widgets/colour_parts.dart';
import 'dart:async';

import 'package:flutter/material.dart';

import '../../game/amber_exam_builder.dart';
import '../../game/leaderboard.dart';
import '../../models.dart';
import '../../score_store.dart';
import '../../widgets/code_box.dart';
import 'amber_exam_result_screen.dart';
import 'game_session.dart';

// This file sits one Amber exam like the real paper: 60 questions, 90 minutes, marked at the end.

/// This class shows one exam question at a time with a clock and a question map.
class AmberExamScreen extends StatefulWidget {
  final Subject subject;
  final PracticeTest exam;

  const AmberExamScreen({super.key, required this.subject, required this.exam});

  @override
  State<AmberExamScreen> createState() => _AmberExamScreenState();
}

class _AmberExamScreenState extends State<AmberExamScreen> {
  final Map<int, int> _answers = {};
  final Set<int> _flagged = {};
  late final GameSession _session = GameSession(
    GameMode.exam,
    widget.subject.id,
  );
  late final Timer _clock;
  int _current = 0;
  int _secondsLeft = AmberExamBuilder.minutes * 60;
  bool _submitted = false;

  List<Question> get _questions => widget.exam.questions;
  Question get _question => _questions[_current];

  @override
  void initState() {
    super.initState();
    _clock = Timer.periodic(const Duration(seconds: 1), (_) => _tick());
    _session.start().then(
      (_) => _session.progress(0, '0/${_questions.length} answered'),
    );
  }

  @override
  void dispose() {
    _clock.cancel();
    if (!_submitted) _session.abandon();
    super.dispose();
  }

  /// This function counts the clock down and hands the paper in at zero.
  void _tick() {
    if (_submitted) return;
    setState(() => _secondsLeft--);
    if (_secondsLeft <= 0) _submit();
  }

  /// This function records the chosen option for the current question.
  void _choose(int index) {
    setState(() => _answers[_current] = index);
    _session.progress(
      _answers.length,
      '${_answers.length}/${_questions.length} answered',
    );
  }

  /// This function jumps to a question.
  void _goTo(int index) =>
      setState(() => _current = index.clamp(0, _questions.length - 1));

  /// This function asks to confirm before handing in with questions left blank.
  Future<void> _confirmSubmit() async {
    final blank = _questions.length - _answers.length;
    final ok = await showDialog<bool>(
      context: context,
      builder: (_) => AlertDialog(
        title: const Text('Hand in your paper?'),
        content: Text(
          blank == 0
              ? 'All questions answered.'
              : '$blank questions are still blank.',
        ),
        actions: [
          TextButton(
            onPressed: () => Navigator.pop(context, false),
            child: const Text('Keep going'),
          ),
          FilledButton(
            onPressed: () => Navigator.pop(context, true),
            child: const Text('Hand in'),
          ),
        ],
      ),
    );
    if (ok == true) _submit();
  }

  /// This function marks the paper, saves the best score and wrong answers, and opens the results.
  Future<void> _submit() async {
    if (_submitted) return;
    _submitted = true;
    final right = _rightCount();
    final percent = (right * 100 / _questions.length).round();
    _session.finish(
      right,
      '$right/${_questions.length} · $percent% · ${widget.subject.name}',
    );
    await _saveProgress(percent);
    if (!mounted) return;
    Navigator.pushReplacement(
      context,
      MaterialPageRoute(
        builder: (_) => AmberExamResultScreen(
          subject: widget.subject,
          exam: widget.exam,
          answers: Map.of(_answers),
          secondsUsed: AmberExamBuilder.minutes * 60 - _secondsLeft,
        ),
      ),
    );
  }

  /// This function counts the right answers.
  int _rightCount() => _answers.entries
      .where((e) => _questions[e.key].answerIndex == e.value)
      .length;

  /// This function keeps the best score and adds each wrong answer to the Wrong Answers list.
  Future<void> _saveProgress(int percent) async {
    final store = ScoreStore();
    await store.recordScore(widget.exam.key, percent);
    for (final entry in _answers.entries) {
      final question = _questions[entry.key];
      await store.recordAnswer(
        widget.subject.id,
        question.id,
        entry.value,
        correct: entry.value == question.answerIndex,
      );
    }
  }

  @override
  Widget build(BuildContext context) {
    return PopScope(
      canPop: false,
      onPopInvokedWithResult: (didPop, _) => didPop ? null : _confirmLeave(),
      child: Scaffold(
        appBar: GradientAppBar(
          gradient: SubjectStyle.of(widget.subject.id).gradient,
          title: Text('Q${_current + 1} of ${_questions.length}'),
          actions: [
            _ClockChip(secondsLeft: _secondsLeft),
            IconButton(
              tooltip: 'Question map',
              icon: const Icon(Icons.grid_view),
              onPressed: _showMap,
            ),
            TextButton(
              style: TextButton.styleFrom(foregroundColor: Colors.white),
              onPressed: _confirmSubmit,
              child: const Text('Hand in'),
            ),
          ],
          bottom: PreferredSize(
            preferredSize: const Size.fromHeight(4),
            child: LinearProgressIndicator(
              value: _answers.length / _questions.length,
              color: AppColours.amber,
              backgroundColor: Colors.white24,
            ),
          ),
        ),
        body: ListView(
          padding: const EdgeInsets.all(16),
          children: [
            Text(
              widget.subject.topicById(_question.topicId).name,
              style: TextStyle(color: Theme.of(context).colorScheme.primary),
            ),
            if (_question.scenario.isNotEmpty)
              Card(
                child: Padding(
                  padding: const EdgeInsets.all(12),
                  child: Text(
                    _question.scenario,
                    style: const TextStyle(fontStyle: FontStyle.italic),
                  ),
                ),
              ),
            const SizedBox(height: 6),
            Text(
              _question.prompt,
              style: Theme.of(context).textTheme.titleMedium,
            ),
            if (_question.code.isNotEmpty) CodeBox(code: _question.code),
            const SizedBox(height: 10),
            for (var i = 0; i < _question.options.length; i++) _optionTile(i),
            const SizedBox(height: 80),
          ],
        ),
        bottomNavigationBar: _navBar(),
      ),
    );
  }

  /// This function draws one option as a radio choice, like Moodle.
  Widget _optionTile(int index) {
    final selected = _answers[_current] == index;
    return Card(
      color: selected ? Theme.of(context).colorScheme.primaryContainer : null,
      child: ListTile(
        leading: Icon(
          selected ? Icons.radio_button_checked : Icons.radio_button_unchecked,
        ),
        title: Text(
          '${optionLetter(index)}. ${_question.options[index]}',
          style: _question.code.isEmpty
              ? null
              : const TextStyle(fontFamily: 'monospace'),
        ),
        onTap: () => _choose(index),
      ),
    );
  }

  /// This function draws Back, Flag and Next along the bottom.
  Widget _navBar() => SafeArea(
    child: Padding(
      padding: const EdgeInsets.all(8),
      child: Row(
        children: [
          OutlinedButton(
            onPressed: _current == 0 ? null : () => _goTo(_current - 1),
            child: const Text('Back'),
          ),
          const Spacer(),
          IconButton(
            tooltip: 'Flag to come back to',
            icon: Icon(
              _flagged.contains(_current) ? Icons.flag : Icons.outlined_flag,
              color: Colors.orange,
            ),
            onPressed: () => setState(
              () => _flagged.contains(_current)
                  ? _flagged.remove(_current)
                  : _flagged.add(_current),
            ),
          ),
          const Spacer(),
          _current + 1 < _questions.length
              ? FilledButton(
                  onPressed: () => _goTo(_current + 1),
                  child: const Text('Next'),
                )
              : FilledButton(
                  onPressed: _confirmSubmit,
                  child: const Text('Hand in'),
                ),
        ],
      ),
    ),
  );

  /// This function shows every question number: answered, flagged or blank.
  void _showMap() {
    showModalBottomSheet(
      context: context,
      showDragHandle: true,
      builder: (sheetContext) => Padding(
        padding: const EdgeInsets.all(12),
        child: Wrap(
          spacing: 6,
          runSpacing: 6,
          children: [
            for (var i = 0; i < _questions.length; i++)
              ActionChip(
                avatar: _flagged.contains(i)
                    ? const Icon(Icons.flag, size: 16, color: Colors.orange)
                    : null,
                backgroundColor: _answers.containsKey(i)
                    ? Theme.of(context).colorScheme.primaryContainer
                    : null,
                label: Text('${i + 1}'),
                onPressed: () {
                  Navigator.pop(sheetContext);
                  _goTo(i);
                },
              ),
          ],
        ),
      ),
    );
  }

  /// This function asks before leaving, since leaving loses the paper.
  Future<void> _confirmLeave() async {
    final leave = await showDialog<bool>(
      context: context,
      builder: (_) => AlertDialog(
        title: const Text('Leave the exam?'),
        content: const Text('Your answers will not be marked.'),
        actions: [
          TextButton(
            onPressed: () => Navigator.pop(context, false),
            child: const Text('Stay'),
          ),
          TextButton(
            onPressed: () => Navigator.pop(context, true),
            child: const Text('Leave'),
          ),
        ],
      ),
    );
    if (leave == true && mounted) Navigator.pop(context);
  }
}

/// This class shows the minutes and seconds left, red in the last 5 minutes.
class _ClockChip extends StatelessWidget {
  final int secondsLeft;

  const _ClockChip({required this.secondsLeft});

  @override
  Widget build(BuildContext context) {
    final minutes = secondsLeft ~/ 60;
    final seconds = (secondsLeft % 60).toString().padLeft(2, '0');
    return Center(
      child: Text(
        '⏱ $minutes:$seconds',
        style: TextStyle(
          fontWeight: FontWeight.bold,
          color: secondsLeft < 300 ? Colors.red : null,
        ),
      ),
    );
  }
}
