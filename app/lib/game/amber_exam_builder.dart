import 'dart:math';

import '../models.dart';

// This file builds the five Amber exams: 60 questions each, every topic of the subject.

/// This class builds one fixed 60-question exam for a subject, shared out by topic size.
class AmberExamBuilder {
  static const questionCount = 60;
  static const minutes = 90;
  static const minimumPerTopic = 5;

  final Subject subject;

  const AmberExamBuilder(this.subject);

  /// This function returns the exam: the same questions every time, in topic-mixed order.
  PracticeTest build() {
    final random = Random(subject.id.hashCode ^ 60);
    final quotas = topicQuotas();
    final picked = <Question>[];
    for (final topic in subject.topics) {
      final pool = subject.questionsForTopic(topic.id)..shuffle(random);
      picked.addAll(pool.take(quotas[topic.id]!));
    }
    picked.shuffle(random);
    return PracticeTest(
      key: '${subject.id}-amber60',
      title: 'Amber Exam: ${subject.name}',
      questions: picked,
    );
  }

  /// This function shares the 60 places out in proportion to each topic's bank size.
  Map<String, int> topicQuotas() {
    final sizes = {
      for (final t in subject.topics)
        t.id: subject.questionsForTopic(t.id).length,
    };
    final total = sizes.values.fold(0, (a, b) => a + b);
    final quotas = {
      for (final e in sizes.entries)
        e.key: max(minimumPerTopic, questionCount * e.value ~/ total),
    };
    _balance(quotas, sizes);
    return quotas;
  }

  /// This function adds to the biggest topics or trims them until the total is exactly 60.
  void _balance(Map<String, int> quotas, Map<String, int> sizes) {
    final bySize = sizes.keys.toList()
      ..sort((a, b) => sizes[b]!.compareTo(sizes[a]!));
    var index = 0;
    while (_sum(quotas) != questionCount) {
      final id = bySize[index % bySize.length];
      final step = _sum(quotas) < questionCount ? 1 : -1;
      if (step > 0 && quotas[id]! < sizes[id]! ||
          step < 0 && quotas[id]! > minimumPerTopic) {
        quotas[id] = quotas[id]! + step;
      }
      index++;
    }
  }

  /// This function adds up the quotas.
  int _sum(Map<String, int> quotas) => quotas.values.fold(0, (a, b) => a + b);
}
