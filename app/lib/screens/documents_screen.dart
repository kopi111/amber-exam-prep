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
      appBar: AppBar(title: const Text('Course Documents')),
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
      Padding(
        padding: const EdgeInsets.fromLTRB(4, 18, 4, 6),
        child: Text(
          library.subjectNames[subjectId] ?? subjectId,
          style: Theme.of(context).textTheme.titleMedium,
        ),
      ),
      for (final document in documents) _documentTile(document),
    ];
  }

  /// This function builds the row for one document.
  Widget _documentTile(CourseDocument document) {
    return Card(
      child: ListTile(
        leading: Icon(
          document.hasOriginal ? Icons.picture_as_pdf : Icons.article,
        ),
        title: Text(document.title),
        subtitle: Text(document.source),
        trailing: const Icon(Icons.chevron_right),
        onTap: () => Navigator.push(
          context,
          MaterialPageRoute(
            builder: (_) =>
                DocumentReaderScreen(document: document, search: _search),
          ),
        ),
      ),
    );
  }
}
