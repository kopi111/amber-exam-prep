import 'dart:convert';

import 'package:flutter/services.dart';

// This file loads the course documents bundled with the app.

/// This class is one course document: its title, subject and readable text.
class CourseDocument {
  final String id;
  final String title;
  final String subjectId;
  final String source;
  final String? pdfAsset;
  final List<String> paragraphs;

  const CourseDocument({
    required this.id,
    required this.title,
    required this.subjectId,
    required this.source,
    required this.pdfAsset,
    required this.paragraphs,
  });

  /// This function builds a document from its JSON entry.
  factory CourseDocument.fromJson(Map<String, dynamic> json) {
    return CourseDocument(
      id: json['id'] as String,
      title: json['title'] as String,
      subjectId: json['subjectId'] as String,
      source: json['source'] as String,
      pdfAsset: json['pdf'] as String?,
      paragraphs: List<String>.from(json['paragraphs'] as List),
    );
  }

  /// This function says whether the original file (PDF) can be shown.
  bool get hasOriginal => pdfAsset != null;

  /// This function says whether the title or text holds the search words.
  bool matches(String search) {
    final words = search.toLowerCase().trim();
    if (words.isEmpty) return true;
    if (title.toLowerCase().contains(words)) return true;
    return paragraphs.any(
      (paragraph) => paragraph.toLowerCase().contains(words),
    );
  }
}

/// This class holds every document and the subject names they belong to.
class DocumentLibrary {
  final Map<String, String> subjectNames;
  final List<CourseDocument> documents;

  const DocumentLibrary({required this.subjectNames, required this.documents});

  static const _libraryFile = 'assets/docs/documents.json';

  /// This function reads the library file from the app's assets.
  static Future<DocumentLibrary> load() async {
    final raw = await rootBundle.loadString(_libraryFile);
    final json = jsonDecode(raw) as Map<String, dynamic>;
    return DocumentLibrary(
      subjectNames: Map<String, String>.from(json['subjects'] as Map),
      documents: (json['documents'] as List)
          .map(
            (entry) => CourseDocument.fromJson(entry as Map<String, dynamic>),
          )
          .toList(),
    );
  }

  /// This function returns the documents of one subject that match the search.
  List<CourseDocument> forSubject(String subjectId, String search) {
    return documents
        .where(
          (document) =>
              document.subjectId == subjectId && document.matches(search),
        )
        .toList();
  }
}
