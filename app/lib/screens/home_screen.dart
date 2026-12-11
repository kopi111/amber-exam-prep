import 'package:flutter/material.dart';

import '../bank_repository.dart';
import '../game/player_profile.dart';
import '../game/wallet.dart';
import '../models.dart';
import '../score_store.dart';
import '../theme/app_theme.dart';
import '../widgets/colour_parts.dart';
import '../widgets/game/game_theme.dart';
import '../widgets/speed_button.dart';
import 'documents_screen.dart';
import 'game/game_zone_screen.dart';
import 'game/leaderboard_screen.dart';
import 'key_points_subjects_screen.dart';
import 'subject_screen.dart';
import 'wrong_answers_screen.dart';

// This file is the home page: a colourful header, the Game Zone, study shortcuts and the five subjects.

/// This class shows the home page.
class HomeScreen extends StatefulWidget {
  const HomeScreen({super.key});

  @override
  State<HomeScreen> createState() => _HomeScreenState();
}

/// This class holds the numbers shown in the header.
class _HomeStats {
  final String name;
  final int wrong;
  final int coins;

  const _HomeStats({this.name = '', this.wrong = 0, this.coins = 0});
}

class _HomeScreenState extends State<HomeScreen> {
  late final Future<List<Subject>> _subjects = BankRepository().loadSubjects();
  _HomeStats _stats = const _HomeStats();

  @override
  void initState() {
    super.initState();
    _subjects.then(_loadStats);
  }

  /// This function reads the player's name, wrong-answer total and coins.
  Future<void> _loadStats(List<Subject> subjects) async {
    var wrong = 0;
    for (final subject in subjects) {
      wrong += (await ScoreStore().wrongAnswers(subject.id)).length;
    }
    final stats = _HomeStats(
      name: await PlayerProfile().name(),
      wrong: wrong,
      coins: await Wallet().coins(),
    );
    if (mounted) setState(() => _stats = stats);
  }

  /// This function opens a page, then refreshes the header numbers when it closes.
  Future<void> _open(Widget page) async {
    await Navigator.push(context, MaterialPageRoute(builder: (_) => page));
    _loadStats(await _subjects);
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      body: FutureBuilder<List<Subject>>(
        future: _subjects,
        builder: (context, snapshot) {
          if (!snapshot.hasData) {
            return const Center(child: CircularProgressIndicator());
          }
          final subjects = snapshot.data!;
          return CustomScrollView(
            slivers: [
              SliverToBoxAdapter(
                child: _Hero(
                  stats: _stats,
                  questionCount: _questionCount(subjects),
                ),
              ),
              SliverPadding(
                padding: const EdgeInsets.fromLTRB(14, 14, 14, 24),
                sliver: SliverList.list(
                  children: [
                    _GameZoneBanner(
                      onTap: () => _open(GameZoneScreen(subjects: subjects)),
                    ),
                    const SectionHeading('Study tools'),
                    _toolGrid(subjects),
                    const SectionHeading('Your subjects'),
                    for (final subject in subjects)
                      _SubjectCard(
                        subject: subject,
                        onTap: () => _open(SubjectScreen(subject: subject)),
                      ),
                  ],
                ),
              ),
            ],
          );
        },
      ),
    );
  }

  /// This function adds up every question in every bank.
  int _questionCount(List<Subject> subjects) =>
      subjects.fold(0, (sum, s) => sum + s.questions.length);

  /// This function lays out the four study tools two by two.
  Widget _toolGrid(List<Subject> subjects) {
    final tools = [
      _ToolTile(
        icon: Icons.lightbulb_rounded,
        title: 'Key Points',
        note: 'Facts, formulas, traps',
        colours: const [AppColours.amber, AppColours.orange],
        onTap: () => _open(const KeyPointsSubjectsScreen()),
      ),
      _ToolTile(
        icon: Icons.replay_circle_filled_rounded,
        title: 'Wrong Answers',
        note: '${_stats.wrong} to fix',
        colours: const [AppColours.pink, AppColours.red],
        onTap: () => _open(WrongAnswersScreen(subjects: subjects)),
      ),
      _ToolTile(
        icon: Icons.auto_stories_rounded,
        title: 'Documents',
        note: 'Course files, read aloud',
        colours: const [AppColours.teal, Color(0xFF3DDC97)],
        onTap: () => _open(const DocumentsScreen()),
      ),
      _ToolTile(
        icon: Icons.leaderboard_rounded,
        title: 'Leaderboard',
        note: 'Live scores',
        colours: const [AppColours.blue, Color(0xFF7C5CFF)],
        onTap: () => _open(const LeaderboardScreen()),
      ),
    ];
    return GridView.count(
      crossAxisCount: 2,
      shrinkWrap: true,
      physics: const NeverScrollableScrollPhysics(),
      mainAxisSpacing: 10,
      crossAxisSpacing: 10,
      childAspectRatio: 1.45,
      children: tools,
    );
  }
}

/// This class is the gradient header: greeting, speed button and three stats.
class _Hero extends StatelessWidget {
  final _HomeStats stats;
  final int questionCount;

  const _Hero({required this.stats, required this.questionCount});

  @override
  Widget build(BuildContext context) {
    final hello = stats.name.isEmpty ? 'Hi there!' : 'Hi ${stats.name}!';
    return Container(
      decoration: const BoxDecoration(
        gradient: AppColours.brandGradient,
        borderRadius: BorderRadius.vertical(bottom: Radius.circular(30)),
      ),
      padding: EdgeInsets.fromLTRB(
        20,
        MediaQuery.of(context).padding.top + 14,
        12,
        22,
      ),
      child: Column(
        crossAxisAlignment: CrossAxisAlignment.start,
        children: [
          Row(
            children: [
              const Icon(
                Icons.school_rounded,
                color: AppColours.amber,
                size: 28,
              ),
              const SizedBox(width: 8),
              const Expanded(
                child: Text(
                  'Amber Exam Prep',
                  style: TextStyle(
                    color: Colors.white70,
                    fontWeight: FontWeight.w800,
                  ),
                ),
              ),
              const IconTheme(
                data: IconThemeData(color: Colors.white),
                child: SpeedButton(),
              ),
            ],
          ),
          const SizedBox(height: 10),
          Text(
            hello,
            style: const TextStyle(
              fontFamily: AppTheme.titleFont,
              color: Colors.white,
              fontSize: 32,
              fontWeight: FontWeight.w600,
            ),
          ),
          const Text(
            'Ready to learn something today?',
            style: TextStyle(color: Colors.white, fontSize: 16),
          ),
          const SizedBox(height: 16),
          Row(
            children: [
              _StatBubble(
                value: '$questionCount',
                label: 'questions',
                icon: Icons.quiz_rounded,
              ),
              const SizedBox(width: 8),
              _StatBubble(
                value: '${stats.wrong}',
                label: 'to fix',
                icon: Icons.flag_rounded,
              ),
              const SizedBox(width: 8),
              _StatBubble(
                value: '${stats.coins}',
                label: 'coins',
                icon: Icons.monetization_on_rounded,
              ),
            ],
          ),
        ],
      ),
    );
  }
}

/// This class is one frosted number bubble in the header.
class _StatBubble extends StatelessWidget {
  final String value;
  final String label;
  final IconData icon;

  const _StatBubble({
    required this.value,
    required this.label,
    required this.icon,
  });

  @override
  Widget build(BuildContext context) {
    return Expanded(
      child: Container(
        padding: const EdgeInsets.symmetric(vertical: 10, horizontal: 8),
        decoration: BoxDecoration(
          color: Colors.white.withValues(alpha: 0.16),
          borderRadius: BorderRadius.circular(16),
          border: Border.all(color: Colors.white24),
        ),
        child: Column(
          children: [
            Icon(icon, color: AppColours.amber, size: 20),
            Text(
              value,
              style: const TextStyle(
                color: Colors.white,
                fontSize: 20,
                fontWeight: FontWeight.w900,
              ),
            ),
            Text(
              label,
              style: const TextStyle(color: Colors.white70, fontSize: 12),
            ),
          ],
        ),
      ),
    );
  }
}

/// This class is the big dark-and-gold banner that opens the Game Zone.
class _GameZoneBanner extends StatelessWidget {
  final VoidCallback onTap;

  const _GameZoneBanner({required this.onTap});

  @override
  Widget build(BuildContext context) {
    return Material(
      borderRadius: BorderRadius.circular(22),
      clipBehavior: Clip.antiAlias,
      child: InkWell(
        onTap: onTap,
        child: Ink(
          decoration: const BoxDecoration(
            gradient: LinearGradient(
              colors: [
                GameColours.stageTop,
                GameColours.stageBottom,
                Color(0xFF7A1FA2),
              ],
            ),
          ),
          padding: const EdgeInsets.all(16),
          child: Row(
            children: [
              const Icon(
                Icons.emoji_events_rounded,
                color: GameColours.gold,
                size: 54,
              ),
              const SizedBox(width: 12),
              const Expanded(
                child: Column(
                  crossAxisAlignment: CrossAxisAlignment.start,
                  children: [
                    Text(
                      'GAME ZONE',
                      style: TextStyle(
                        fontFamily: AppTheme.titleFont,
                        color: GameColours.gold,
                        fontSize: 24,
                        fontWeight: FontWeight.w700,
                      ),
                    ),
                    Text(
                      'Millionaire · 3 Lives · 5 Amber exams',
                      style: TextStyle(
                        color: Colors.white,
                        fontWeight: FontWeight.w700,
                      ),
                    ),
                  ],
                ),
              ),
              Container(
                padding: const EdgeInsets.symmetric(
                  horizontal: 14,
                  vertical: 8,
                ),
                decoration: BoxDecoration(
                  color: GameColours.gold,
                  borderRadius: BorderRadius.circular(20),
                ),
                child: const Text(
                  'PLAY',
                  style: TextStyle(
                    fontWeight: FontWeight.w900,
                    color: Colors.black,
                  ),
                ),
              ),
            ],
          ),
        ),
      ),
    );
  }
}

/// This class is one bright study tool square.
class _ToolTile extends StatelessWidget {
  final IconData icon;
  final String title;
  final String note;
  final List<Color> colours;
  final VoidCallback onTap;

  const _ToolTile({
    required this.icon,
    required this.title,
    required this.note,
    required this.colours,
    required this.onTap,
  });

  @override
  Widget build(BuildContext context) {
    return Material(
      borderRadius: BorderRadius.circular(20),
      clipBehavior: Clip.antiAlias,
      child: InkWell(
        onTap: onTap,
        child: Ink(
          decoration: BoxDecoration(
            gradient: LinearGradient(
              begin: Alignment.topLeft,
              end: Alignment.bottomRight,
              colors: colours,
            ),
          ),
          padding: const EdgeInsets.all(12),
          child: Column(
            crossAxisAlignment: CrossAxisAlignment.start,
            children: [
              Icon(icon, color: Colors.white, size: 30),
              const Spacer(),
              Text(
                title,
                style: const TextStyle(
                  color: Colors.white,
                  fontWeight: FontWeight.w900,
                  fontSize: 16,
                ),
              ),
              Text(
                note,
                style: const TextStyle(color: Colors.white, fontSize: 12),
                maxLines: 1,
                overflow: TextOverflow.ellipsis,
              ),
            ],
          ),
        ),
      ),
    );
  }
}

/// This class is one subject card painted in the subject's own colours.
class _SubjectCard extends StatelessWidget {
  final Subject subject;
  final VoidCallback onTap;

  const _SubjectCard({required this.subject, required this.onTap});

  @override
  Widget build(BuildContext context) {
    final style = SubjectStyle.of(subject.id);
    return Padding(
      padding: const EdgeInsets.only(bottom: 12),
      child: Material(
        borderRadius: BorderRadius.circular(22),
        clipBehavior: Clip.antiAlias,
        child: InkWell(
          onTap: onTap,
          child: Ink(
            decoration: BoxDecoration(gradient: style.gradient),
            child: Stack(
              children: [
                Positioned(
                  right: -18,
                  bottom: -22,
                  child: Icon(
                    style.icon,
                    size: 130,
                    color: Colors.white.withValues(alpha: 0.14),
                  ),
                ),
                Padding(
                  padding: const EdgeInsets.all(16),
                  child: Column(
                    crossAxisAlignment: CrossAxisAlignment.start,
                    children: [
                      Row(
                        children: [
                          Icon(style.icon, color: Colors.white, size: 26),
                          const SizedBox(width: 8),
                          Expanded(
                            child: Text(
                              subject.name,
                              style: const TextStyle(
                                fontFamily: AppTheme.titleFont,
                                color: Colors.white,
                                fontSize: 20,
                                fontWeight: FontWeight.w600,
                              ),
                            ),
                          ),
                        ],
                      ),
                      const SizedBox(height: 4),
                      Text(
                        '${_friendlyDate(subject.examDate)} · ${subject.examTime}',
                        style: const TextStyle(
                          color: Colors.white70,
                          fontWeight: FontWeight.w700,
                        ),
                      ),
                      const SizedBox(height: 10),
                      Wrap(
                        spacing: 6,
                        runSpacing: 6,
                        children: [
                          for (final topic in subject.topics)
                            _topicChip(topic.name),
                        ],
                      ),
                      const SizedBox(height: 10),
                      Text(
                        '${subject.questions.length} questions  ·  tap to study',
                        style: const TextStyle(
                          color: Colors.white,
                          fontWeight: FontWeight.w800,
                        ),
                      ),
                    ],
                  ),
                ),
              ],
            ),
          ),
        ),
      ),
    );
  }

  /// This function draws one see-through topic chip.
  Widget _topicChip(String name) => Container(
    padding: const EdgeInsets.symmetric(horizontal: 10, vertical: 4),
    decoration: BoxDecoration(
      color: Colors.white.withValues(alpha: 0.2),
      borderRadius: BorderRadius.circular(20),
    ),
    child: Text(
      name,
      style: const TextStyle(
        color: Colors.white,
        fontSize: 12,
        fontWeight: FontWeight.w700,
      ),
    ),
  );

  /// This function turns 2026-12-07 into "Mon 7 Dec".
  String _friendlyDate(String isoDate) {
    const days = ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun'];
    final date = DateTime.parse(isoDate);
    return '${days[date.weekday - 1]} ${date.day} Dec';
  }
}
