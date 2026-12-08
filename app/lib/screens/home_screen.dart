import 'package:flutter/material.dart';
import '../widgets/speed_button.dart';

import '../bank_repository.dart';
import '../models.dart';
import 'documents_screen.dart';
import 'key_points_subjects_screen.dart';
import 'subject_screen.dart';
import 'wrong_answers_screen.dart';

// This file shows the exam timetable as a list of subjects.

/// This class lists every exam subject with its date and topics.
class HomeScreen extends StatefulWidget {
  const HomeScreen({super.key});

  @override
  State<HomeScreen> createState() => _HomeScreenState();
}

class _HomeScreenState extends State<HomeScreen> {
  late final Future<List<Subject>> _subjects = BankRepository().loadSubjects();

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(
        title: const Text('December 2026 Exams'),
        actions: [
          const SpeedButton(),
          IconButton(
            tooltip: 'Course documents',
            icon: const Icon(Icons.library_books),
            onPressed: () => _openDocuments(context),
          ),
        ],
      ),
      body: FutureBuilder<List<Subject>>(
        future: _subjects,
        builder: (context, snapshot) {
          if (!snapshot.hasData) {
            return const Center(child: CircularProgressIndicator());
          }
          return ListView(
            padding: const EdgeInsets.all(12),
            children: [
              const _ExamFormatCard(),
              _ShortcutCard(
                icon: Icons.lightbulb,
                title: 'Key Points to Know',
                subtitle:
                    'Definitions, vital facts, formulas and traps for every exam topic',
                onTap: () => Navigator.push(
                  context,
                  MaterialPageRoute(
                    builder: (_) => const KeyPointsSubjectsScreen(),
                  ),
                ),
              ),
              _ShortcutCard(
                icon: Icons.cancel,
                title: 'Wrong Answers',
                subtitle:
                    'Every question you got wrong, with the right answer. Retry them here',
                onTap: () => Navigator.push(
                  context,
                  MaterialPageRoute(
                    builder: (_) =>
                        WrongAnswersScreen(subjects: snapshot.data!),
                  ),
                ),
              ),
              _ShortcutCard(
                icon: Icons.library_books,
                title: 'Course Documents',
                subtitle:
                    'Read the downloaded course files the notes came from, or have them read to you',
                onTap: () => _openDocuments(context),
              ),
              for (final subject in snapshot.data!)
                _SubjectCard(subject: subject),
            ],
          );
        },
      ),
    );
  }
}

/// This function opens the course documents library.
void _openDocuments(BuildContext context) {
  Navigator.push(
    context,
    MaterialPageRoute(builder: (_) => const DocumentsScreen()),
  );
}

/// This class is a highlighted card that opens one of the study sections.
class _ShortcutCard extends StatelessWidget {
  final IconData icon;
  final String title;
  final String subtitle;
  final VoidCallback onTap;

  const _ShortcutCard({
    required this.icon,
    required this.title,
    required this.subtitle,
    required this.onTap,
  });

  @override
  Widget build(BuildContext context) {
    final colors = Theme.of(context).colorScheme;
    return Card(
      color: colors.secondaryContainer,
      child: ListTile(
        leading: Icon(icon, size: 32),
        title: Text(title),
        subtitle: Text(subtitle),
        trailing: const Icon(Icons.chevron_right),
        onTap: onTap,
      ),
    );
  }
}

/// This class reminds the student how the real exam works.
class _ExamFormatCard extends StatelessWidget {
  const _ExamFormatCard();

  @override
  Widget build(BuildContext context) {
    return const Card(
      child: Padding(
        padding: EdgeInsets.all(14),
        child: Text(
          'Each exam is one scenario-based multiple choice paper on Moodle, '
          'using Safe Exam Browser. Practise with 25-question tests below. '
          'Tap the speaker to have questions read to you.',
        ),
      ),
    );
  }
}

/// This class is one subject row with its exam slot and topic list.
class _SubjectCard extends StatelessWidget {
  final Subject subject;

  const _SubjectCard({required this.subject});

  @override
  Widget build(BuildContext context) {
    final theme = Theme.of(context);
    return Card(
      clipBehavior: Clip.antiAlias,
      child: InkWell(
        onTap: () => Navigator.push(
          context,
          MaterialPageRoute(builder: (_) => SubjectScreen(subject: subject)),
        ),
        child: Padding(
          padding: const EdgeInsets.all(14),
          child: Column(
            crossAxisAlignment: CrossAxisAlignment.start,
            children: [
              Text(subject.name, style: theme.textTheme.titleMedium),
              const SizedBox(height: 4),
              Text(
                '${_friendlyDate(subject.examDate)} · ${subject.examTime}',
                style: TextStyle(color: theme.colorScheme.primary),
              ),
              const SizedBox(height: 8),
              for (final topic in subject.topics) Text('•  ${topic.name}'),
              const SizedBox(height: 6),
              Text(
                '${subject.questions.length} practice questions',
                style: theme.textTheme.bodySmall,
              ),
            ],
          ),
        ),
      ),
    );
  }

  /// This function turns 2026-12-07 into "Mon 7 Dec".
  String _friendlyDate(String isoDate) {
    const days = ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun'];
    final date = DateTime.parse(isoDate);
    return '${days[date.weekday - 1]} ${date.day} Dec';
  }
}
