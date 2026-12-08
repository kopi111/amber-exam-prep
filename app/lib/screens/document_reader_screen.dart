import 'package:flutter/material.dart';
import 'package:pdfrx/pdfrx.dart';
import '../widgets/speed_button.dart';

import '../document_library.dart';
import '../speaker.dart';

// This file opens one course document: the original pages, and the text read aloud.

/// This class shows a document as the original PDF and as readable text.
class DocumentReaderScreen extends StatefulWidget {
  final CourseDocument document;
  final String search;

  const DocumentReaderScreen({
    super.key,
    required this.document,
    this.search = '',
  });

  @override
  State<DocumentReaderScreen> createState() => _DocumentReaderScreenState();
}

class _DocumentReaderScreenState extends State<DocumentReaderScreen> {
  final Map<int, GlobalKey> _paragraphKeys = {};
  int _speakingIndex = -1;
  bool _playing = false;
  double _fontSize = 16;

  List<String> get _paragraphs => widget.document.paragraphs;

  @override
  void dispose() {
    _playing = false;
    Speaker.instance.stop();
    super.dispose();
  }

  /// This function reads the paragraphs aloud in order, starting from [from].
  Future<void> _readFrom(int from) async {
    await Speaker.instance.stop();
    setState(() => _playing = true);
    for (var i = from; i < _paragraphs.length && _playing; i++) {
      if (!mounted) return;
      setState(() => _speakingIndex = i);
      if (i != from) _keepInView(i);
      await Speaker.instance.say(_paragraphs[i]);
    }
    if (mounted) setState(() => _playing = false);
  }

  /// This function stops reading.
  Future<void> _stop() async {
    setState(() => _playing = false);
    await Speaker.instance.stop();
  }

  /// This function scrolls only when the paragraph being read goes past the bottom of the screen.
  /// It leaves the screen still when the paragraph can already be seen.
  void _keepInView(int index) {
    final itemContext = _paragraphKeys[index]?.currentContext;
    if (itemContext == null) return;
    Scrollable.ensureVisible(
      itemContext,
      alignmentPolicy: ScrollPositionAlignmentPolicy.keepVisibleAtEnd,
      duration: const Duration(milliseconds: 300),
    );
  }

  /// This function makes the text bigger or smaller within sensible limits.
  void _changeFontSize(double step) {
    setState(() => _fontSize = (_fontSize + step).clamp(12, 30));
  }

  @override
  Widget build(BuildContext context) {
    final document = widget.document;
    if (!document.hasOriginal) {
      return Scaffold(
        appBar: _appBar(null),
        floatingActionButton: _readButton(),
        body: _textView(),
      );
    }
    return DefaultTabController(
      length: 2,
      child: Scaffold(
        appBar: _appBar(
          const TabBar(
            tabs: [
              Tab(icon: Icon(Icons.picture_as_pdf), text: 'Original'),
              Tab(icon: Icon(Icons.record_voice_over), text: 'Read to me'),
            ],
          ),
        ),
        body: TabBarView(
          physics: const NeverScrollableScrollPhysics(),
          children: [
            PdfViewer.asset(document.pdfAsset!),
            Scaffold(floatingActionButton: _readButton(), body: _textView()),
          ],
        ),
      ),
    );
  }

  /// This function builds the top bar with the title and text-size buttons.
  AppBar _appBar(PreferredSizeWidget? tabs) {
    return AppBar(
      title: Text(widget.document.title),
      bottom: tabs,
      actions: [
        const SpeedButton(),
        IconButton(
          tooltip: 'Smaller text',
          icon: const Icon(Icons.text_decrease),
          onPressed: () => _changeFontSize(-2),
        ),
        IconButton(
          tooltip: 'Bigger text',
          icon: const Icon(Icons.text_increase),
          onPressed: () => _changeFontSize(2),
        ),
      ],
    );
  }

  /// This function builds the button that starts or stops reading aloud.
  Widget _readButton() {
    return FloatingActionButton.extended(
      onPressed: _playing
          ? _stop
          : () => _readFrom(_speakingIndex < 0 ? 0 : _speakingIndex),
      icon: Icon(_playing ? Icons.stop : Icons.volume_up),
      label: Text(_playing ? 'Stop' : 'Read to me'),
    );
  }

  /// This function builds the scrolling list of paragraphs.
  Widget _textView() {
    return ListView.builder(
      padding: const EdgeInsets.fromLTRB(12, 12, 12, 90),
      itemCount: _paragraphs.length + 1,
      itemBuilder: (context, index) {
        if (index == 0) return _hintCard();
        return _paragraphTile(index - 1);
      },
    );
  }

  /// This function builds the tip shown above the text.
  Widget _hintCard() {
    final search = widget.search.trim();
    final tip = search.isEmpty
        ? 'Tap any paragraph to hear it read from there.'
        : 'Paragraphs with "$search" are marked. Tap any paragraph to hear it.';
    return Padding(
      padding: const EdgeInsets.only(bottom: 8),
      child: Text(tip, style: Theme.of(context).textTheme.bodySmall),
    );
  }

  /// This function builds one paragraph, marked when it is read or matches the search.
  Widget _paragraphTile(int index) {
    final colors = Theme.of(context).colorScheme;
    final key = _paragraphKeys.putIfAbsent(index, GlobalKey.new);
    final speaking = _playing && index == _speakingIndex;
    final search = widget.search.trim().toLowerCase();
    final found =
        search.isNotEmpty && _paragraphs[index].toLowerCase().contains(search);
    return Container(
      key: key,
      margin: const EdgeInsets.symmetric(vertical: 2),
      decoration: BoxDecoration(
        color: speaking
            ? colors.primaryContainer
            : (found ? colors.tertiaryContainer : null),
        borderRadius: BorderRadius.circular(8),
      ),
      child: InkWell(
        borderRadius: BorderRadius.circular(8),
        onTap: () => _readFrom(index),
        child: Padding(
          padding: const EdgeInsets.all(8),
          child: Text(
            _paragraphs[index],
            style: TextStyle(fontSize: _fontSize, height: 1.4),
          ),
        ),
      ),
    );
  }
}
