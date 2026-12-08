import 'dart:convert';

import 'package:flutter/services.dart';

// This file loads the key points to know for each exam subject.

/// This class is one thing to know: a definition, fact, formula or trap.
class KeyPoint {
  final String kind;
  final String term;
  final String text;
  final String code;
  final String source;

  const KeyPoint({
    required this.kind,
    required this.term,
    required this.text,
    this.code = '',
    this.source = '',
  });

  /// This function builds a key point from JSON.
  factory KeyPoint.fromJson(Map<String, dynamic> json) {
    return KeyPoint(
      kind: json['kind'] as String,
      term: json['term'] as String,
      text: json['text'] as String,
      code: (json['code'] ?? '') as String,
      source: (json['source'] ?? '') as String,
    );
  }

  /// This function says whether the point came from outside the captured course notes.
  bool get isGeneralKnowledge => source.startsWith('General knowledge');

  /// This function builds the words read aloud for this point.
  String get spokenText {
    final codeHint = code.isEmpty ? '' : ' Look at the code on screen.';
    return '$term. $text$codeHint';
  }
}

/// This class is one exam topic and its key points.
class KeyPointTopic {
  final String topicId;
  final String name;
  final List<KeyPoint> points;

  const KeyPointTopic({
    required this.topicId,
    required this.name,
    required this.points,
  });

  /// This function builds a topic from JSON.
  factory KeyPointTopic.fromJson(Map<String, dynamic> json) {
    return KeyPointTopic(
      topicId: json['topicId'] as String,
      name: json['name'] as String,
      points: (json['points'] as List)
          .map((point) => KeyPoint.fromJson(point as Map<String, dynamic>))
          .toList(),
    );
  }

  /// This function returns the points of one kind, or all points when [kind] is empty.
  List<KeyPoint> pointsOfKind(String kind) {
    if (kind.isEmpty) return points;
    return points.where((point) => point.kind == kind).toList();
  }
}

/// This class holds the key points of one subject.
class KeyPointSubject {
  final String subjectId;
  final String name;
  final List<KeyPointTopic> topics;

  const KeyPointSubject({
    required this.subjectId,
    required this.name,
    required this.topics,
  });

  /// This function builds a subject from JSON.
  factory KeyPointSubject.fromJson(Map<String, dynamic> json) {
    return KeyPointSubject(
      subjectId: json['subjectId'] as String,
      name: json['name'] as String,
      topics: (json['topics'] as List)
          .map((topic) => KeyPointTopic.fromJson(topic as Map<String, dynamic>))
          .toList(),
    );
  }

  /// This function counts every point in the subject.
  int get pointCount =>
      topics.fold(0, (total, topic) => total + topic.points.length);
}

/// This class reads the key points file bundled with the app.
class KeyPointsRepository {
  static const _file = 'assets/keypoints/keypoints.json';

  /// This function loads every subject's key points.
  static Future<List<KeyPointSubject>> load() async {
    final json =
        jsonDecode(await rootBundle.loadString(_file)) as Map<String, dynamic>;
    return (json['subjects'] as List)
        .map(
          (subject) =>
              KeyPointSubject.fromJson(subject as Map<String, dynamic>),
        )
        .toList();
  }

  /// This function loads the key points of one subject.
  static Future<KeyPointSubject> loadSubject(String subjectId) async {
    final subjects = await load();
    return subjects.firstWhere((subject) => subject.subjectId == subjectId);
  }
}
