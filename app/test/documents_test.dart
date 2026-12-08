import 'dart:convert';
import 'dart:io';

import 'package:amber_exam_prep/document_library.dart';
import 'package:amber_exam_prep/screens/document_reader_screen.dart';
import 'package:amber_exam_prep/screens/documents_screen.dart';
import 'package:flutter/material.dart';
import 'package:flutter_test/flutter_test.dart';

// This file checks the bundled course documents library.

/// This function reads the library file straight from the assets folder.
DocumentLibrary readLibrary() {
  final json =
      jsonDecode(File('assets/docs/documents.json').readAsStringSync())
          as Map<String, dynamic>;
  return DocumentLibrary(
    subjectNames: Map<String, String>.from(json['subjects'] as Map),
    documents: (json['documents'] as List)
        .map((entry) => CourseDocument.fromJson(entry as Map<String, dynamic>))
        .toList(),
  );
}

void main() {
  final library = readLibrary();

  test('every subject has at least one document', () {
    for (final subjectId in library.subjectNames.keys) {
      expect(library.forSubject(subjectId, ''), isNotEmpty, reason: subjectId);
    }
  });

  test('every original PDF named in the library is in the assets folder', () {
    for (final document in library.documents.where((d) => d.hasOriginal)) {
      expect(
        File(document.pdfAsset!).existsSync(),
        isTrue,
        reason: document.title,
      );
    }
  });

  test('search finds documents by words in their text', () {
    final found = library.forSubject('intro_ai', 'forward chaining');
    expect(
      found.map((d) => d.title),
      contains('Knowledge Representation and Reasoning'),
    );
  });

  testWidgets('the documents screen lists a subject and its documents', (
    tester,
  ) async {
    await tester.pumpWidget(
      const MaterialApp(home: DocumentsScreen(subjectId: 'python')),
    );
    await tester.runAsync(() => Future.delayed(const Duration(seconds: 1)));
    await tester.pumpAndSettle();
    expect(find.text('Python Programming'), findsOneWidget);
    expect(
      find.text('Unit 1 - Basic Python Program Structure'),
      findsOneWidget,
    );
  });

  testWidgets('the reader shows the text of a notes document', (tester) async {
    final document = library.forSubject('discrete_math', '').first;
    await tester.pumpWidget(
      MaterialApp(home: DocumentReaderScreen(document: document)),
    );
    expect(find.text(document.paragraphs.first), findsOneWidget);
    expect(find.text('Read to me'), findsOneWidget);
  });
}
