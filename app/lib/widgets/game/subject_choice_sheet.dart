import 'package:flutter/material.dart';

import '../../models.dart';

// This file asks which subject to play: one exam subject or all of them.

/// This function opens a sheet listing "All subjects" and each subject; returns the pick or null.
Future<List<Subject>?> pickGameSubjects(
  BuildContext context,
  List<Subject> subjects,
  String modeName,
) {
  return showModalBottomSheet<List<Subject>>(
    context: context,
    showDragHandle: true,
    builder: (sheetContext) => SafeArea(
      child: ListView(
        shrinkWrap: true,
        children: [
          Padding(
            padding: const EdgeInsets.fromLTRB(16, 0, 16, 8),
            child: Text(
              '$modeName: pick a subject',
              style: Theme.of(sheetContext).textTheme.titleMedium,
            ),
          ),
          ListTile(
            leading: const Icon(Icons.all_inclusive),
            title: const Text('All subjects mixed'),
            subtitle: Text(
              '${subjects.fold(0, (n, s) => n + s.questions.length)} questions',
            ),
            onTap: () => Navigator.pop(sheetContext, subjects),
          ),
          for (final subject in subjects)
            ListTile(
              leading: const Icon(Icons.menu_book),
              title: Text(subject.name),
              subtitle: Text(
                '${subject.questions.length} questions · ${subject.topics.length} topics',
              ),
              onTap: () => Navigator.pop(sheetContext, [subject]),
            ),
        ],
      ),
    ),
  );
}
