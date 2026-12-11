import 'package:flutter/material.dart';

import '../../game/leaderboard.dart';
import '../../widgets/game/game_theme.dart';

// This file shows the live leaderboard: who is playing now and the top scores per mode.

/// This class shows tabs for Millionaire, Lives and Amber exams, each updating live.
class LeaderboardScreen extends StatelessWidget {
  const LeaderboardScreen({super.key});

  @override
  Widget build(BuildContext context) {
    return DefaultTabController(
      length: 3,
      child: Scaffold(
        backgroundColor: GameColours.stageTop,
        appBar: AppBar(
          backgroundColor: GameColours.stageTop,
          title: const Text('Live Leaderboard'),
          bottom: const TabBar(
            labelColor: GameColours.gold,
            unselectedLabelColor: Colors.white70,
            indicatorColor: GameColours.gold,
            tabs: [
              Tab(text: 'Millionaire'),
              Tab(text: '3 Lives'),
              Tab(text: 'Amber Exams'),
            ],
          ),
        ),
        body: Container(
          decoration: GameColours.stage,
          child: Column(
            children: [
              if (!Leaderboard.instance.isOnline) const _OfflineBanner(),
              const _PlayingNow(),
              const Expanded(
                child: TabBarView(
                  children: [
                    _TopScores(mode: GameMode.millionaire),
                    _TopScores(mode: GameMode.lives),
                    _TopScores(mode: GameMode.exam),
                  ],
                ),
              ),
            ],
          ),
        ),
      ),
    );
  }
}

/// This function turns a score into the text shown for its mode.
String scoreText(ScoreEntry entry) => switch (entry.mode) {
  GameMode.millionaire => '\$${withCommas(entry.score)}',
  GameMode.lives => '${entry.score} pts',
  GameMode.exam => '${entry.score}/60',
};

/// This function turns a subject id such as "intro_ai" into "Intro AI", and "mixed" into "All subjects".
String subjectText(String id) {
  if (id == 'mixed') return 'All subjects';
  final words = id
      .split('_')
      .map((w) => w.isEmpty ? w : w[0].toUpperCase() + w.substring(1));
  return words.join(' ').replaceAll('Ai', 'AI');
}

/// This class tells the player the board needs the internet.
class _OfflineBanner extends StatelessWidget {
  const _OfflineBanner();

  @override
  Widget build(BuildContext context) => const MaterialBanner(
    content: Text(
      'Leaderboard is offline. Games still work; scores post when Firebase connects.',
    ),
    actions: [SizedBox.shrink()],
  );
}

/// This class lists games in progress right now, with a red LIVE dot.
class _PlayingNow extends StatelessWidget {
  const _PlayingNow();

  @override
  Widget build(BuildContext context) {
    return StreamBuilder<List<ScoreEntry>>(
      stream: Leaderboard.instance.playingNow(),
      builder: (context, snapshot) {
        final rows = snapshot.data ?? const [];
        return Card(
          color: Colors.black26,
          margin: const EdgeInsets.all(10),
          child: Padding(
            padding: const EdgeInsets.all(10),
            child: Column(
              crossAxisAlignment: CrossAxisAlignment.start,
              children: [
                const Row(
                  children: [
                    Icon(Icons.circle, color: Colors.red, size: 12),
                    SizedBox(width: 6),
                    Text(
                      'PLAYING NOW',
                      style: TextStyle(
                        fontWeight: FontWeight.bold,
                        color: GameColours.gold,
                      ),
                    ),
                  ],
                ),
                if (rows.isEmpty)
                  const Text(
                    'Nobody is playing right now.',
                    style: TextStyle(color: Colors.white70),
                  ),
                for (final row in rows.take(6))
                  Text(
                    '${row.name}: ${_modeName(row.mode)} · ${scoreText(row)} · ${row.detail}',
                    style: const TextStyle(color: Colors.white),
                  ),
              ],
            ),
          ),
        );
      },
    );
  }

  /// This function names a mode in words.
  String _modeName(GameMode mode) => switch (mode) {
    GameMode.millionaire => 'Millionaire',
    GameMode.lives => '3 Lives',
    GameMode.exam => 'Amber exam',
  };
}

/// This class lists the top 25 finished scores for one mode.
class _TopScores extends StatelessWidget {
  final GameMode mode;

  const _TopScores({required this.mode});

  @override
  Widget build(BuildContext context) {
    return StreamBuilder<List<ScoreEntry>>(
      stream: Leaderboard.instance.topScores(mode),
      builder: (context, snapshot) {
        if (snapshot.hasError) {
          return Center(
            child: Text('Could not load scores: ${snapshot.error}'),
          );
        }
        if (!snapshot.hasData) {
          return const Center(child: CircularProgressIndicator());
        }
        final rows = snapshot.data!;
        if (rows.isEmpty) {
          return const Center(
            child: Text(
              'No scores yet. Be the first!',
              style: TextStyle(color: Colors.white70),
            ),
          );
        }
        return ListView.builder(
          itemCount: rows.length,
          itemBuilder: (_, index) => _row(index, rows[index]),
        );
      },
    );
  }

  /// This function draws one place on the board, with medals for the top three.
  Widget _row(int index, ScoreEntry entry) {
    const medals = [Color(0xFFFFC94A), Color(0xFFC0C0C0), Color(0xFFCD7F32)];
    return ListTile(
      leading: CircleAvatar(
        backgroundColor: index < 3 ? medals[index] : null,
        child: Text('${index + 1}'),
      ),
      title: Text(entry.name, style: const TextStyle(color: Colors.white)),
      subtitle: Text(
        '${subjectText(entry.subject)} · ${entry.detail}',
        style: const TextStyle(color: Colors.white60),
      ),
      trailing: Text(
        scoreText(entry),
        style: const TextStyle(
          fontWeight: FontWeight.bold,
          fontSize: 16,
          color: GameColours.gold,
        ),
      ),
    );
  }
}
