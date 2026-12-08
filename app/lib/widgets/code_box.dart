import 'package:flutter/material.dart';

// This file draws program code in a dark editor-style box.

/// This class shows code with line numbers; long lines scroll sideways.
class CodeBox extends StatelessWidget {
  final String code;
  final String label;

  const CodeBox({super.key, required this.code, this.label = 'Python'});

  static const _background = Color(0xFF1E1E2E);
  static const _textStyle = TextStyle(
    fontFamily: 'monospace',
    fontSize: 14,
    height: 1.45,
    color: Color(0xFFE6E6F0),
  );

  @override
  Widget build(BuildContext context) {
    final lines = code.split('\n');
    final numbers = List.generate(lines.length, (i) => '${i + 1}').join('\n');
    return Container(
      margin: const EdgeInsets.symmetric(vertical: 8),
      decoration: BoxDecoration(
        color: _background,
        borderRadius: BorderRadius.circular(10),
      ),
      child: Column(
        crossAxisAlignment: CrossAxisAlignment.start,
        children: [
          Padding(
            padding: const EdgeInsets.fromLTRB(12, 8, 12, 0),
            child: Text(
              label,
              style: const TextStyle(color: Color(0xFFFFC440), fontSize: 12),
            ),
          ),
          Padding(
            padding: const EdgeInsets.all(12),
            child: Row(
              crossAxisAlignment: CrossAxisAlignment.start,
              children: [
                Text(
                  numbers,
                  style: _textStyle.copyWith(color: Colors.white38),
                ),
                const SizedBox(width: 12),
                Expanded(
                  child: SingleChildScrollView(
                    scrollDirection: Axis.horizontal,
                    child: SelectableText(code, style: _textStyle),
                  ),
                ),
              ],
            ),
          ),
        ],
      ),
    );
  }
}

/// This class shows what a program prints, in a console-style box.
class OutputBox extends StatelessWidget {
  final String output;

  const OutputBox({super.key, required this.output});

  @override
  Widget build(BuildContext context) {
    return Container(
      width: double.infinity,
      padding: const EdgeInsets.all(12),
      decoration: BoxDecoration(
        color: Colors.black,
        borderRadius: BorderRadius.circular(10),
      ),
      child: Column(
        crossAxisAlignment: CrossAxisAlignment.start,
        children: [
          const Text(
            'Output',
            style: TextStyle(color: Color(0xFF7CFC9A), fontSize: 12),
          ),
          const SizedBox(height: 4),
          Text(
            output,
            style: CodeBox._textStyle.copyWith(color: const Color(0xFF7CFC9A)),
          ),
        ],
      ),
    );
  }
}

/// This class lists the step-by-step explanation of a piece of code.
class WalkthroughCard extends StatelessWidget {
  final List<String> steps;

  const WalkthroughCard({super.key, required this.steps});

  @override
  Widget build(BuildContext context) {
    final theme = Theme.of(context);
    return Card(
      color: theme.colorScheme.secondaryContainer,
      child: Padding(
        padding: const EdgeInsets.all(12),
        child: Column(
          crossAxisAlignment: CrossAxisAlignment.start,
          children: [
            Text('Code explained', style: theme.textTheme.titleSmall),
            const SizedBox(height: 6),
            for (var i = 0; i < steps.length; i++)
              Padding(
                padding: const EdgeInsets.only(bottom: 6),
                child: Text('${i + 1}.  ${steps[i]}'),
              ),
          ],
        ),
      ),
    );
  }
}
