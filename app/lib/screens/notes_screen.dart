import 'package:flutter/material.dart';
import '../widgets/speed_button.dart';

import '../models.dart';
import '../speaker.dart';
import '../widgets/code_box.dart';

// This file shows a topic's revision notes and worked code examples, read aloud.

/// This class lists the notes and examples and can read them one after another.
class NotesScreen extends StatefulWidget {
  final Topic topic;

  const NotesScreen({super.key, required this.topic});

  @override
  State<NotesScreen> createState() => _NotesScreenState();
}

class _NotesScreenState extends State<NotesScreen> {
  int _speakingIndex = -1;
  bool _playing = false;

  /// The spoken lines: every note, then each example's title and explanation.
  late final List<String> _script = [
    ...widget.topic.notes,
    for (final example in widget.topic.examples)
      'Example: ${example.title}. Look at the code on screen. ${example.explanation}',
  ];

  @override
  void dispose() {
    _playing = false;
    Speaker.instance.stop();
    super.dispose();
  }

  /// This function reads the script in order, starting from [from].
  Future<void> _readFrom(int from) async {
    await Speaker.instance.stop();
    setState(() => _playing = true);
    for (var i = from; i < _script.length && _playing; i++) {
      if (mounted) setState(() => _speakingIndex = i);
      await Speaker.instance.say(_script[i]);
    }
    if (mounted) setState(() => _playing = false);
  }

  /// This function stops reading.
  Future<void> _stop() async {
    setState(() => _playing = false);
    await Speaker.instance.stop();
  }

  /// This function tells whether line [index] is the one being read now.
  bool _isSpeaking(int index) => _playing && index == _speakingIndex;

  @override
  Widget build(BuildContext context) {
    final notes = widget.topic.notes;
    final examples = widget.topic.examples;
    return Scaffold(
      appBar: AppBar(
        title: Text(widget.topic.name),
        actions: const [SpeedButton()],
      ),
      floatingActionButton: FloatingActionButton.extended(
        onPressed: _playing ? _stop : () => _readFrom(0),
        icon: Icon(_playing ? Icons.stop : Icons.volume_up),
        label: Text(_playing ? 'Stop' : 'Read all to me'),
      ),
      body: ListView(
        padding: const EdgeInsets.fromLTRB(12, 12, 12, 90),
        children: [
          for (var i = 0; i < notes.length; i++) _noteCard(i, notes[i]),
          if (examples.isNotEmpty)
            Padding(
              padding: const EdgeInsets.fromLTRB(4, 16, 4, 6),
              child: Text(
                'Worked code examples',
                style: Theme.of(context).textTheme.titleMedium,
              ),
            ),
          for (var i = 0; i < examples.length; i++)
            _exampleCard(notes.length + i, examples[i]),
        ],
      ),
    );
  }

  /// This function builds the card for one revision note.
  Widget _noteCard(int index, String note) {
    return Card(
      color: _isSpeaking(index)
          ? Theme.of(context).colorScheme.primaryContainer
          : null,
      child: ListTile(
        leading: CircleAvatar(child: Text('${index + 1}')),
        title: Text(note),
        onTap: () => _readFrom(index),
      ),
    );
  }

  /// This function builds the card for one worked code example.
  Widget _exampleCard(int index, CodeExample example) {
    final theme = Theme.of(context);
    return Card(
      color: _isSpeaking(index) ? theme.colorScheme.primaryContainer : null,
      child: InkWell(
        onTap: () => _readFrom(index),
        child: Padding(
          padding: const EdgeInsets.all(12),
          child: Column(
            crossAxisAlignment: CrossAxisAlignment.start,
            children: [
              Text(example.title, style: theme.textTheme.titleSmall),
              CodeBox(code: example.code),
              if (example.output.isNotEmpty) OutputBox(output: example.output),
              const SizedBox(height: 8),
              Text(example.explanation),
            ],
          ),
        ),
      ),
    );
  }
}
