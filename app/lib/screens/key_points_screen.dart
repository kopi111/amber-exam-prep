import '../theme/app_theme.dart';
import '../widgets/colour_parts.dart';
import 'package:flutter/material.dart';
import '../widgets/speed_button.dart';

import '../key_points.dart';
import '../speaker.dart';
import '../widgets/code_box.dart';

// This file shows the key points to know for one subject, topic by topic.

/// This class lists a subject's key points with filters, a self-test mode and read-aloud.
class KeyPointsScreen extends StatefulWidget {
  final String subjectId;

  const KeyPointsScreen({super.key, required this.subjectId});

  @override
  State<KeyPointsScreen> createState() => _KeyPointsScreenState();
}

/// The filter choices: the kind stored in the file, and the label shown.
const _kindFilters = [
  ('', 'All'),
  ('definition', 'Definitions'),
  ('key fact', 'Key facts'),
  ('formula', 'Formulas'),
  ('compare', 'Compare'),
  ('watch out', 'Watch out'),
  ('code', 'Code'),
];

class _KeyPointsScreenState extends State<KeyPointsScreen> {
  late final Future<KeyPointSubject> _subject = KeyPointsRepository.loadSubject(
    widget.subjectId,
  );
  final Set<KeyPoint> _revealed = {};
  String _kind = '';
  bool _testMyself = false;
  bool _playing = false;
  KeyPoint? _speaking;

  @override
  void dispose() {
    _playing = false;
    Speaker.instance.stop();
    super.dispose();
  }

  /// This function reads the shown points aloud in order, starting from [start].
  Future<void> _readFrom(List<KeyPoint> points, int start) async {
    await Speaker.instance.stop();
    setState(() => _playing = true);
    for (var i = start; i < points.length && _playing; i++) {
      if (!mounted) return;
      setState(() => _speaking = points[i]);
      await Speaker.instance.say(points[i].spokenText);
    }
    if (mounted) setState(() => _playing = false);
  }

  /// This function stops reading.
  Future<void> _stop() async {
    setState(() => _playing = false);
    await Speaker.instance.stop();
  }

  /// This function handles a tap: reveal in self-test mode, otherwise read from that point.
  void _onPointTap(List<KeyPoint> shown, KeyPoint point) {
    if (_testMyself && !_revealed.contains(point)) {
      setState(() => _revealed.add(point));
      return;
    }
    _readFrom(shown, shown.indexOf(point));
  }

  /// This function switches self-test mode and hides every answer again.
  void _toggleTestMyself(bool on) {
    setState(() {
      _testMyself = on;
      _revealed.clear();
    });
  }

  @override
  Widget build(BuildContext context) {
    return FutureBuilder<KeyPointSubject>(
      future: _subject,
      builder: (context, snapshot) {
        if (snapshot.hasError) {
          return Scaffold(
            appBar: AppBar(),
            body: const Center(child: Text('Could not open the key points.')),
          );
        }
        if (!snapshot.hasData) {
          return Scaffold(
            appBar: AppBar(),
            body: const Center(child: CircularProgressIndicator()),
          );
        }
        return _page(snapshot.data!);
      },
    );
  }

  /// This function builds the page for a loaded subject.
  Widget _page(KeyPointSubject subject) {
    final shown = [
      for (final topic in subject.topics) ...topic.pointsOfKind(_kind),
    ];
    return Scaffold(
      appBar: GradientAppBar(
        gradient: SubjectStyle.of(widget.subjectId).gradient,
        title: Text('Key Points · ${subject.name}'),
        actions: const [SpeedButton()],
      ),
      floatingActionButton: FloatingActionButton.extended(
        onPressed: _playing ? _stop : () => _readFrom(shown, 0),
        icon: Icon(_playing ? Icons.stop : Icons.volume_up),
        label: Text(_playing ? 'Stop' : 'Read to me'),
      ),
      body: ListView(
        padding: const EdgeInsets.fromLTRB(12, 8, 12, 90),
        children: [
          _filterChips(),
          _testMyselfSwitch(),
          for (final topic in subject.topics) ..._topicSection(topic, shown),
        ],
      ),
    );
  }

  /// This function builds the row of chips that filter points by kind.
  Widget _filterChips() {
    return SingleChildScrollView(
      scrollDirection: Axis.horizontal,
      child: Row(
        children: [
          for (final (kind, label) in _kindFilters)
            Padding(
              padding: const EdgeInsets.only(right: 6),
              child: ChoiceChip(
                label: Text(label),
                selected: _kind == kind,
                onSelected: (_) => setState(() => _kind = kind),
              ),
            ),
        ],
      ),
    );
  }

  /// This function builds the switch that hides answers so the student can test themselves.
  Widget _testMyselfSwitch() {
    return SwitchListTile(
      contentPadding: const EdgeInsets.symmetric(horizontal: 4),
      title: const Text('Test myself'),
      subtitle: const Text('Hide the answers; tap a card to show it'),
      value: _testMyself,
      onChanged: _toggleTestMyself,
    );
  }

  /// This function builds a topic heading and its point cards.
  List<Widget> _topicSection(KeyPointTopic topic, List<KeyPoint> shown) {
    final points = topic.pointsOfKind(_kind);
    if (points.isEmpty) return const [];
    return [
      Padding(
        padding: const EdgeInsets.fromLTRB(4, 16, 4, 6),
        child: Text(
          '${topic.name} (${points.length})',
          style: Theme.of(context).textTheme.titleMedium,
        ),
      ),
      for (final point in points) _pointCard(point, shown),
    ];
  }

  /// This function builds the card for one key point.
  Widget _pointCard(KeyPoint point, List<KeyPoint> shown) {
    final theme = Theme.of(context);
    final hidden = _testMyself && !_revealed.contains(point);
    final speaking = _playing && identical(point, _speaking);
    return Card(
      color: speaking ? theme.colorScheme.primaryContainer : null,
      child: InkWell(
        onTap: () => _onPointTap(shown, point),
        child: Padding(
          padding: const EdgeInsets.all(12),
          child: Column(
            crossAxisAlignment: CrossAxisAlignment.start,
            children: [
              Row(
                children: [
                  _KindBadge(kind: point.kind),
                  const SizedBox(width: 8),
                  Expanded(
                    child: Text(point.term, style: theme.textTheme.titleSmall),
                  ),
                ],
              ),
              const SizedBox(height: 8),
              if (hidden)
                Text(
                  'Tap to show the answer',
                  style: TextStyle(
                    color: theme.colorScheme.outline,
                    fontStyle: FontStyle.italic,
                  ),
                )
              else
                ..._answer(point),
            ],
          ),
        ),
      ),
    );
  }

  /// This function builds the answer part of a card: text, code and source.
  List<Widget> _answer(KeyPoint point) {
    final theme = Theme.of(context);
    return [
      Text(point.text, style: const TextStyle(fontSize: 15, height: 1.4)),
      if (point.code.isNotEmpty) CodeBox(code: point.code),
      const SizedBox(height: 6),
      Text(
        point.isGeneralKnowledge
            ? 'General knowledge (not in the course notes)'
            : 'From: ${point.source}',
        style: theme.textTheme.bodySmall?.copyWith(
          color: theme.colorScheme.outline,
        ),
      ),
    ];
  }
}

/// This class is the small coloured label that names a point's kind.
class _KindBadge extends StatelessWidget {
  final String kind;

  const _KindBadge({required this.kind});

  static const _colors = {
    'definition': Color(0xFF1565C0),
    'key fact': Color(0xFF2E7D32),
    'formula': Color(0xFF6A1B9A),
    'compare': Color(0xFFEF6C00),
    'watch out': Color(0xFFC62828),
    'code': Color(0xFF37474F),
  };

  @override
  Widget build(BuildContext context) {
    final color = _colors[kind] ?? Colors.grey;
    return Container(
      padding: const EdgeInsets.symmetric(horizontal: 8, vertical: 2),
      decoration: BoxDecoration(
        color: color.withValues(alpha: 0.12),
        border: Border.all(color: color),
        borderRadius: BorderRadius.circular(12),
      ),
      child: Text(
        kind.toUpperCase(),
        style: TextStyle(
          color: color,
          fontSize: 11,
          fontWeight: FontWeight.bold,
        ),
      ),
    );
  }
}
