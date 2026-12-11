import '../theme/app_theme.dart';
import '../widgets/colour_parts.dart';
import 'package:flutter/material.dart';

import '../document_library.dart';
import 'document_reader_screen.dart';

// This file lists the course documents the study notes were taken from.

/// This class shows every document grouped by subject, with a search box.
/// When [subjectId] is given, only that subject's documents are shown.
class DocumentsScreen extends StatefulWidget {
  final String? subjectId;

  const DocumentsScreen({super.key, this.subjectId});

  @override
  State<DocumentsScreen> createState() => _DocumentsScreenState();
}

class _DocumentsScreenState extends State<DocumentsScreen> {
  late final Future<DocumentLibrary> _library = DocumentLibrary.load();
  String _search = '';

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: GradientAppBar(
        gradient: widget.subjectId == null
            ? const LinearGradient(colors: [AppColours.teal, Color(0xFF3DDC97)])
            : SubjectStyle.of(widget.subjectId!).gradient,
        title: const Text('Course Documents'),
      ),
      body: FutureBuilder<DocumentLibrary>(
        future: _library,
        builder: (context, snapshot) {
          if (snapshot.hasError) {
            return const Center(child: Text('Could not open the documents.'));
          }
          if (!snapshot.hasData) {
            return const Center(child: CircularProgressIndicator());
          }
          return _documentList(snapshot.data!);
        },
      ),
    );
  }

  /// This function builds the search box and the grouped document rows.
  Widget _documentList(DocumentLibrary library) {
    final subjectIds = widget.subjectId == null
        ? library.subjectNames.keys.toList()
        : [widget.subjectId!];
    return ListView(
      padding: const EdgeInsets.all(12),
      children: [
        _searchBox(),
        for (final subjectId in subjectIds)
          ..._subjectGroup(library, subjectId),
      ],
    );
  }

  /// This function builds the box that filters documents by words.
  Widget _searchBox() {
    return TextField(
      decoration: const InputDecoration(
        prefixIcon: Icon(Icons.search),
        hintText: 'Search titles and text',
        border: OutlineInputBorder(),
      ),
      onChanged: (value) => setState(() => _search = value),
    );
  }

  /// This function builds one subject heading and its document rows.
  List<Widget> _subjectGroup(DocumentLibrary library, String subjectId) {
    final documents = library.forSubject(subjectId, _search);
    if (documents.isEmpty) return const [];
    return [
      SectionHeading(
        library.subjectNames[subjectId] ?? subjectId,
        colour: SubjectStyle.of(subjectId).main,
      ),
      for (final document in documents)
        _documentTile(document, SubjectStyle.of(subjectId)),
    ];
  }

  /// This function builds the row for one document.
  Widget _documentTile(CourseDocument document, SubjectStyle style) {
    return ColourTile(
      icon: document.hasOriginal
          ? Icons.picture_as_pdf_rounded
          : Icons.article_rounded,
      gradient: style.gradient,
      title: document.title,
      subtitle: document.source,
      onTap: () => Navigator.push(
        context,
        MaterialPageRoute(
          builder: (_) =>
              DocumentReaderScreen(document: document, search: _search),
        ),
      ),
    );
  }
}
