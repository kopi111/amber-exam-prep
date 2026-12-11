import 'package:flutter/material.dart';

import '../../game/amber_exam_builder.dart';
import '../../game/leaderboard.dart';
import '../../game/player_profile.dart';
import '../../game/question_pool.dart';
import '../../game/wallet.dart';
import '../../models.dart';
import '../../score_store.dart';
import '../../widgets/game/game_theme.dart';
import '../../widgets/game/subject_choice_sheet.dart';
import '../subject_screen.dart';
import 'amber_exam_screen.dart';
import 'leaderboard_screen.dart';
import 'lives_screen.dart';
import 'millionaire_screen.dart';

// This file is the Game Zone: pick Millionaire, 3 Lives, an Amber exam, practice, or the leaderboard.

/// This class lists the game modes with the player's name, coins and lives.
class GameZoneScreen extends StatefulWidget {
  final List<Subject> subjects;

  const GameZoneScreen({super.key, required this.subjects});

  @override
  State<GameZoneScreen> createState() => _GameZoneScreenState();
}

class _GameZoneScreenState extends State<GameZoneScreen> {
  String _name = '';
  int _coins = 0;
  int _lives = Wallet.baseLives;
  Map<String, int> _bestExam = {};

  @override
  void initState() {
    super.initState();
    _refresh().then((_) => _askNameIfMissing());
  }

  /// This function reloads name, coins, lives and best exam scores.
  Future<void> _refresh() async {
    final wallet = Wallet();
    final name = await PlayerProfile().name();
    final coins = await wallet.coins();
    final lives = await wallet.startingLives();
    final best = <String, int>{};
    for (final subject in widget.subjects) {
      best[subject.id] = await ScoreStore().bestScore(
        AmberExamBuilder(subject).build().key,
      );
    }
    if (!mounted) return;
    setState(() {
      _name = name;
      _coins = coins;
      _lives = lives;
      _bestExam = best;
    });
  }

  /// This function asks for a leaderboard name the first time.
  Future<void> _askNameIfMissing() async {
    if (_name.isEmpty) await _editName();
  }

  /// This function lets the player type the name shown on the leaderboard.
  Future<void> _editName() async {
    final controller = TextEditingController(text: _name);
    final name = await showDialog<String>(
      context: context,
      builder: (dialogContext) => AlertDialog(
        title: const Text('Your player name'),
        content: TextField(
          controller: controller,
          autofocus: true,
          maxLength: 20,
          decoration: const InputDecoration(
            hintText: 'e.g. Kopi',
            helperText: 'Shown on the live leaderboard',
          ),
        ),
        actions: [
          FilledButton(
            onPressed: () => Navigator.pop(dialogContext, controller.text),
            child: const Text('Save'),
          ),
        ],
      ),
    );
    if (name == null || name.trim().length < 2) return;
    await PlayerProfile().setName(name);
    await _refresh();
  }

  /// This function opens a game screen, then refreshes coins when it closes.
  Future<void> _open(Widget screen) async {
    await Navigator.push(context, MaterialPageRoute(builder: (_) => screen));
    await _refresh();
  }

  /// This function picks a subject and starts Millionaire.
  Future<void> _playMillionaire() async {
    final picked = await pickGameSubjects(
      context,
      widget.subjects,
      'Millionaire',
    );
    if (picked == null || !mounted) return;
    await _open(MillionaireScreen(pool: QuestionPool(picked)));
  }

  /// This function picks a subject and starts a Lives game.
  Future<void> _playLives() async {
    final picked = await pickGameSubjects(context, widget.subjects, '3 Lives');
    if (picked == null || !mounted) return;
    await _open(LivesScreen(pool: QuestionPool(picked), startingLives: _lives));
  }

  /// This function picks a subject and opens its normal practice page.
  Future<void> _practise() async {
    final picked = await pickGameSubjects(
      context,
      widget.subjects,
      'Normal practice',
    );
    if (picked == null || picked.length != 1 || !mounted) return;
    await _open(SubjectScreen(subject: picked.first));
  }

  /// This function buys the next starting life, or says why it cannot.
  Future<void> _buyLife() async {
    final messenger = ScaffoldMessenger.of(context);
    try {
      await Wallet().buyLifeUpgrade();
      messenger.showSnackBar(
        const SnackBar(
          content: Text(
            'Upgrade bought! Lives games start with one more life.',
          ),
        ),
      );
    } on StateError catch (error) {
      messenger.showSnackBar(SnackBar(content: Text(error.message)));
    }
    await _refresh();
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      backgroundColor: GameColours.stageTop,
      appBar: AppBar(
        backgroundColor: GameColours.stageTop,
        foregroundColor: Colors.white,
        title: const Text('Game Zone'),
        actions: [
          IconButton(
            tooltip: 'Live leaderboard',
            icon: const Icon(Icons.leaderboard, color: GameColours.gold),
            onPressed: () => _open(const LeaderboardScreen()),
          ),
        ],
      ),
      body: Container(
        decoration: GameColours.stage,
        child: ListView(
          padding: const EdgeInsets.all(14),
          children: [
            _playerCard(),
            _ModeCard(
              icon: Icons.emoji_events,
              title: 'Millionaire',
              text:
                  '15 questions up the ladder to \$1,000,000. Lifelines: 50:50, Ask the class, '
                  'Phone a tutor. Safe at \$1,000 and \$32,000. Walk away any time.',
              onTap: _playMillionaire,
            ),
            _ModeCard(
              icon: Icons.favorite,
              title: '3 Lives',
              text:
                  'Answer until your lives run out. 5 right in a row wins a life. '
                  'Start with $_lives lives. Buy upgrades with coins.',
              onTap: _playLives,
              extra: _shopRow(),
            ),
            _ModeCard(
              icon: Icons.assignment,
              title: '5 Amber Exams',
              text:
                  '60 questions each, every topic, 90-minute clock, marked at the end with each wrong answer explained.',
              extra: _examList(),
            ),
            _ModeCard(
              icon: Icons.self_improvement,
              title: 'Normal Practice',
              text:
                  'No lives, no clock. Tests and topic drills with the answer explained after each question.',
              onTap: _practise,
            ),
            _ModeCard(
              icon: Icons.leaderboard,
              title: 'Live Leaderboard',
              text:
                  'See who is playing right now and the top scores in every mode.',
              onTap: () => _open(const LeaderboardScreen()),
            ),
          ],
        ),
      ),
    );
  }

  /// This function shows the player's name, coins and starting lives.
  Widget _playerCard() => Card(
    color: Colors.black26,
    child: ListTile(
      leading: const CircleAvatar(
        backgroundColor: GameColours.gold,
        child: Icon(Icons.person, color: Colors.black),
      ),
      title: Text(
        _name.isEmpty ? 'Tap to set your name' : _name,
        style: const TextStyle(
          color: Colors.white,
          fontWeight: FontWeight.bold,
        ),
      ),
      subtitle: Text(
        '🪙 $_coins coins   ❤ $_lives starting lives'
        '${Leaderboard.instance.isOnline ? '' : '   (leaderboard offline)'}',
        style: const TextStyle(color: Colors.white70),
      ),
      trailing: const Icon(Icons.edit, color: Colors.white54),
      onTap: _editName,
    ),
  );

  /// This function shows the life upgrade on sale.
  Widget _shopRow() => FutureBuilder<ShopItem?>(
    future: Wallet().nextLifeUpgrade(),
    builder: (context, snapshot) {
      final item = snapshot.data;
      if (item == null) {
        return const Text(
          'All life upgrades bought.',
          style: TextStyle(color: Colors.white70),
        );
      }
      return Align(
        alignment: Alignment.centerLeft,
        child: OutlinedButton.icon(
          style: OutlinedButton.styleFrom(foregroundColor: GameColours.gold),
          onPressed: _buyLife,
          icon: const Icon(Icons.upgrade),
          label: Text('${item.title}: ${item.cost} coins'),
        ),
      );
    },
  );

  /// This function lists the five exams with their best scores.
  Widget _examList() => Column(
    children: [
      for (var i = 0; i < widget.subjects.length; i++)
        _examRow(i + 1, widget.subjects[i]),
    ],
  );

  /// This function draws one exam row; tapping starts the exam.
  Widget _examRow(int number, Subject subject) {
    final best = _bestExam[subject.id] ?? -1;
    return ListTile(
      dense: true,
      contentPadding: EdgeInsets.zero,
      leading: CircleAvatar(
        radius: 14,
        backgroundColor: GameColours.gold,
        child: Text('$number'),
      ),
      title: Text(subject.name, style: const TextStyle(color: Colors.white)),
      subtitle: Text(
        '${subject.topics.length} topics · ${best < 0 ? 'not sat yet' : 'best $best%'}',
        style: const TextStyle(color: Colors.white60),
      ),
      trailing: const Icon(Icons.play_arrow, color: GameColours.gold),
      onTap: () => _open(
        AmberExamScreen(
          subject: subject,
          exam: AmberExamBuilder(subject).build(),
        ),
      ),
    );
  }
}

/// This class is one game mode card on the stage.
class _ModeCard extends StatelessWidget {
  final IconData icon;
  final String title;
  final String text;
  final VoidCallback? onTap;
  final Widget? extra;

  const _ModeCard({
    required this.icon,
    required this.title,
    required this.text,
    this.onTap,
    this.extra,
  });

  @override
  Widget build(BuildContext context) {
    return Card(
      color: GameColours.option,
      shape: RoundedRectangleBorder(
        borderRadius: BorderRadius.circular(16),
        side: const BorderSide(color: GameColours.optionEdge),
      ),
      child: InkWell(
        borderRadius: BorderRadius.circular(16),
        onTap: onTap,
        child: Padding(
          padding: const EdgeInsets.all(14),
          child: Column(
            crossAxisAlignment: CrossAxisAlignment.start,
            children: [
              Row(
                children: [
                  Icon(icon, color: GameColours.gold, size: 30),
                  const SizedBox(width: 10),
                  Expanded(
                    child: Text(
                      title,
                      style: const TextStyle(
                        color: Colors.white,
                        fontSize: 19,
                        fontWeight: FontWeight.bold,
                      ),
                    ),
                  ),
                  if (onTap != null)
                    const Icon(Icons.chevron_right, color: Colors.white54),
                ],
              ),
              const SizedBox(height: 6),
              Text(text, style: const TextStyle(color: Colors.white70)),
              if (extra != null) ...[const SizedBox(height: 8), extra!],
            ],
          ),
        ),
      ),
    );
  }
}
