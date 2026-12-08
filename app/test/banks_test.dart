import 'dart:convert';
import 'dart:io';

import 'package:amber_exam_prep/bank_repository.dart';
import 'package:amber_exam_prep/models.dart';
import 'package:flutter_test/flutter_test.dart';

// This file checks every bundled question bank loads and is complete.

/// This function reads one bank file from disk into a subject.
Subject loadBank(String path) => Subject.fromJson(
  jsonDecode(File(path).readAsStringSync()) as Map<String, dynamic>,
);

void main() {
  for (final path in BankRepository.bankFiles) {
    test('$path loads with valid questions', () {
      final subject = loadBank(path);
      expect(subject.questions.length, greaterThanOrEqualTo(150));
      for (final question in subject.questions) {
        expect(question.options.length, 4);
        expect(question.answerIndex, inInclusiveRange(0, 3));
        expect(subject.topics.map((t) => t.id), contains(question.topicId));
      }
    });
  }

  test('every Python question shows code with a walkthrough', () {
    final python = loadBank('assets/banks/python.json');
    expect(
      python.questions.every(
        (q) => q.code.isNotEmpty && q.walkthrough.isNotEmpty,
      ),
      isTrue,
    );
    expect(python.topics.every((t) => t.examples.isNotEmpty), isTrue);
  });
}
