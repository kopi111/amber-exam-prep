import 'dart:convert';
import 'dart:io';

import 'package:amber_exam_prep/key_points.dart';
import 'package:amber_exam_prep/screens/key_points_screen.dart';
import 'package:flutter/material.dart';
import 'package:flutter_test/flutter_test.dart';

// This file checks the key points file and the key points screen.

/// This function reads the key points file straight from the assets folder.
List<KeyPointSubject> readSubjects() {
  final json =
      jsonDecode(File('assets/keypoints/keypoints.json').readAsStringSync())
          as Map<String, dynamic>;
  return (json['subjects'] as List)
      .map(
        (subject) => KeyPointSubject.fromJson(subject as Map<String, dynamic>),
      )
      .toList();
}

/// This function reads the topic ids of one subject's question bank.
Set<String> bankTopicIds(String subjectId) {
  final bank =
      jsonDecode(File('assets/banks/$subjectId.json').readAsStringSync())
          as Map<String, dynamic>;
  return {for (final topic in bank['topics'] as List) topic['id'] as String};
}

void main() {
  final subjects = readSubjects();

  test('all five subjects have key points', () {
    expect(subjects.map((s) => s.subjectId).toSet(), {
      'communication',
      'ethics',
      'python',
      'intro_ai',
      'discrete_math',
    });
  });

  test('every exam topic has key points', () {
    for (final subject in subjects) {
      final covered = {for (final topic in subject.topics) topic.topicId};
      expect(
        covered,
        bankTopicIds(subject.subjectId),
        reason: subject.subjectId,
      );
      for (final topic in subject.topics) {
        expect(
          topic.points.length,
          greaterThanOrEqualTo(10),
          reason: '${subject.subjectId}/${topic.topicId}',
        );
      }
    }
  });

  test('every point names where it came from', () {
    for (final subject in subjects) {
      for (final topic in subject.topics) {
        for (final point in topic.points) {
          expect(point.source, isNotEmpty, reason: point.term);
        }
      }
    }
  });

  testWidgets('test-myself mode hides answers until a card is tapped', (
    tester,
  ) async {
    await tester.pumpWidget(
      const MaterialApp(home: KeyPointsScreen(subjectId: 'discrete_math')),
    );
    await tester.runAsync(() => Future.delayed(const Duration(seconds: 1)));
    await tester.pumpAndSettle();
    final first = subjects
        .firstWhere((s) => s.subjectId == 'discrete_math')
        .topics
        .first
        .points
        .first;
    expect(find.text(first.text), findsOneWidget);
    await tester.tap(find.text('Test myself'));
    await tester.pumpAndSettle();
    expect(find.text(first.text), findsNothing);
    await tester.tap(find.text(first.term));
    await tester.pumpAndSettle();
    expect(find.text(first.text), findsOneWidget);
  });
}
