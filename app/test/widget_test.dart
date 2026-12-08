import 'package:amber_exam_prep/models.dart';
import 'package:amber_exam_prep/test_builder.dart';
import 'package:flutter_test/flutter_test.dart';

// This file checks that banks are cut into full 25-question tests.

/// This function makes a fake subject with [count] questions.
Subject fakeSubject(int count) => Subject(
  id: 'demo',
  name: 'Demo',
  examDate: '2026-12-07',
  examTime: '9',
  topics: const [Topic(id: 't', name: 'T', notes: [])],
  questions: List.generate(
    count,
    (i) => Question(
      id: 'q$i',
      topicId: 't',
      scenario: '',
      prompt: 'p',
      options: const ['a', 'b', 'c', 'd'],
      answerIndex: 0,
      explanation: '',
    ),
  ),
);

void main() {
  test('160 questions make 7 full tests covering every question', () {
    final tests = TestBuilder(fakeSubject(160)).fixedTests();
    expect(tests.length, 7);
    expect(tests.every((t) => t.questions.length == 25), isTrue);
    expect(
      tests.expand((t) => t.questions).map((q) => q.id).toSet().length,
      160,
    );
  });

  test('a small bank gives one test of all its questions', () {
    final tests = TestBuilder(fakeSubject(20)).fixedTests();
    expect(tests.single.questions.length, 20);
  });
}
