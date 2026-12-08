import 'dart:math';

import 'models.dart';

// This file cuts a subject's question bank into 25-question tests.

/// This class builds the fixed tests, random tests and topic drills.
class TestBuilder {
  static const questionsPerTest = 25;

  final Subject subject;

  const TestBuilder(this.subject);

  /// This function returns the numbered tests; every question appears in one.
  List<PracticeTest> fixedTests() {
    final pool = List<Question>.from(subject.questions)
      ..shuffle(Random(subject.id.hashCode));
    final testCount = (pool.length / questionsPerTest).ceil();
    return List.generate(testCount, (testIndex) {
      final start = testIndex * questionsPerTest;
      final questions = _takeWrapping(pool, start, questionsPerTest);
      return PracticeTest(
        key: '${subject.id}-test25-${testIndex + 1}',
        title: 'Test ${testIndex + 1}',
        questions: questions,
      );
    });
  }

  /// This function returns 25 questions picked at random from the whole bank.
  PracticeTest randomTest() {
    final pool = List<Question>.from(subject.questions)..shuffle();
    return PracticeTest(
      key: '${subject.id}-random',
      title: 'Random 25',
      questions: pool.take(questionsPerTest).toList(),
    );
  }

  /// This function returns every question for one topic, shuffled.
  PracticeTest topicDrill(Topic topic) {
    final pool = subject.questionsForTopic(topic.id)..shuffle();
    return PracticeTest(
      key: '${subject.id}-topic-${topic.id}',
      title: topic.name,
      questions: pool,
    );
  }

  /// This function returns a retry test made of the questions answered wrongly.
  PracticeTest wrongAnswersTest(Set<String> wrongIds) {
    final pool =
        subject.questions.where((q) => wrongIds.contains(q.id)).toList()
          ..shuffle();
    return PracticeTest(
      key: '${subject.id}-wrong',
      title: 'Wrong answers',
      questions: pool,
    );
  }

  /// This function takes [count] items from [start], wrapping round so the last test is full.
  List<Question> _takeWrapping(List<Question> pool, int start, int count) {
    final size = min(count, pool.length);
    return List.generate(
      size,
      (offset) => pool[(start + offset) % pool.length],
    );
  }
}
