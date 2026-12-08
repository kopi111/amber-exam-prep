import 'package:flutter/material.dart';

import '../key_points.dart';
import 'key_points_screen.dart';

// This file lets the student pick a subject to see its key points.

/// This class lists every subject with how many key points it has.
class KeyPointsSubjectsScreen extends StatefulWidget {
  const KeyPointsSubjectsScreen({super.key});

  @override
  State<KeyPointsSubjectsScreen> createState() =>
      _KeyPointsSubjectsScreenState();
}

class _KeyPointsSubjectsScreenState extends State<KeyPointsSubjectsScreen> {
  late final Future<List<KeyPointSubject>> _subjects =
      KeyPointsRepository.load();

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(title: const Text('Key Points to Know')),
      body: FutureBuilder<List<KeyPointSubject>>(
        future: _subjects,
        builder: (context, snapshot) {
          if (snapshot.hasError) {
            return const Center(child: Text('Could not open the key points.'));
          }
          if (!snapshot.hasData) {
            return const Center(child: CircularProgressIndicator());
          }
          return ListView(
            padding: const EdgeInsets.all(12),
            children: [
              for (final subject in snapshot.data!) _subjectTile(subject),
            ],
          );
        },
      ),
    );
  }

  /// This function builds the row for one subject.
  Widget _subjectTile(KeyPointSubject subject) {
    return Card(
      child: ListTile(
        leading: const Icon(Icons.lightbulb),
        title: Text(subject.name),
        subtitle: Text(
          '${subject.pointCount} key points · ${subject.topics.length} topics',
        ),
        trailing: const Icon(Icons.chevron_right),
        onTap: () => Navigator.push(
          context,
          MaterialPageRoute(
            builder: (_) => KeyPointsScreen(subjectId: subject.subjectId),
          ),
        ),
      ),
    );
  }
}
