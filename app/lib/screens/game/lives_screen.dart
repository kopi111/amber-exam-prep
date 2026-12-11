import 'package:flutter/material.dart';

import '../../game/leaderboard.dart';
import '../../game/lives_game.dart';
import '../../game/question_pool.dart';
import '../../game/wallet.dart';
import '../../score_store.dart';
import '../../widgets/code_box.dart';
import '../../widgets/game/answer_option_button.dart';
import '../../widgets/game/countdown_clock.dart';
import '../../widgets/game/explanation_panel.dart';
import '../../widgets/game/game_theme.dart';
import 'game_session.dart';

// This file plays the 3 Lives mode: keep answering until every life is gone.

/// This class shows the Lives game: hearts, points, streak, question and lesson.
class LivesScreen extends StatefulWidget {
  final QuestionPool pool;
  final int startingLives;

  const LivesScreen({
    super.key,
    required this.pool,
    required this.startingLives,
  });

  @override
  State<LivesScreen> createState() => _LivesScreenState();
}

class _LivesScreenState extends State<LivesScreen> {
  static const secondsPerQuestion = 30;

  late final LivesGame _game = LivesGame(startingLives: widget.startingLives);
  late final GameSession _session = GameSession(
    GameMode.lives,
    widget.pool.subjectId,
  );
  late GameQuestion _current = widget.pool.next();
  int? _picked;
  bool _revealed = false;
  LivesOutcome? _outcome;
  bool _finished = false;
  int _coins = 0;

  @override
  void initState() {
    super.initState();
    _session.start().then((_) => _session.progress(0, _detail));
    Wallet().coins().then((c) => setState(() => _coins = c));
  }

  @override
  void dispose() {
    if (!_finished) _endGame();
    super.dispose();
  }

  String get _detail => '${_game.rightCount} right · ${_game.lives} lives';

  /// This function marks the answer, scores it and saves wrong ones for the Wrong Answers list.
  void _answer(int? index) {
    if (_revealed) return;
    final right = index == _current.question.answerIndex;
    setState(() {
      _picked = index;
      _revealed = true;
      _outcome = _game.answer(right: right);
    });
    ScoreStore().recordAnswer(
      _current.subject.id,
      _current.question.id,
      index ?? -1,
      correct: right,
    );
    _session.progress(_game.points, _detail);
  }

  /// This function deals the next question, or ends the game when no lives are left.
  void _next() {
    if (_game.isOver) {
      _showGameOver();
      return;
    }
    setState(() {
      _current = widget.pool.next();
      _picked = null;
      _revealed = false;
      _outcome = null;
    });
  }

  /// This function posts the score and pays the points as coins.
  void _endGame() {
    _finished = true;
    _session.finish(
      _game.points,
      '${_game.rightCount}/${_game.answered} right',
    );
    Wallet().addCoins(_game.points ~/ 5);
  }

  /// This function offers a second chance for coins, or ends the game.
  Future<void> _showGameOver() async {
    final canBuy = !_game.secondChanceUsed && _coins >= Wallet.secondChanceCost;
    final again = await showDialog<bool>(
      context: context,
      barrierDismissible: false,
      builder: (_) => _GameOverDialog(
        game: _game,
        coins: _coins,
        canBuySecondChance: canBuy,
      ),
    );
    if (!mounted) return;
    if (again == true) return _buySecondChance();
    _endGame();
    Navigator.pop(context);
  }

  /// This function spends coins to come back with one life.
  Future<void> _buySecondChance() async {
    await Wallet().spend(Wallet.secondChanceCost);
    _coins -= Wallet.secondChanceCost;
    _game.useSecondChance();
    _next();
  }

  @override
  Widget build(BuildContext context) {
    final question = _current.question;
    return Scaffold(
      backgroundColor: GameColours.stageTop,
      appBar: AppBar(
        backgroundColor: GameColours.stageTop,
        foregroundColor: Colors.white,
        title: _Hearts(lives: _game.lives),
        actions: [
          Padding(
            padding: const EdgeInsets.only(right: 12),
            child: CountdownClock(
              seconds: secondsPerQuestion,
              runKey: _game.answered,
              running: !_revealed,
              onTimeUp: () => _answer(null),
            ),
          ),
        ],
      ),
      body: Container(
        decoration: GameColours.stage,
        child: SafeArea(
          child: ListView(
            padding: const EdgeInsets.all(14),
            children: [
              _scoreRow(),
              const SizedBox(height: 10),
              Text(
                _current.topicName,
                style: const TextStyle(color: GameColours.gold, fontSize: 12),
              ),
              if (question.scenario.isNotEmpty)
                Text(
                  question.scenario,
                  style: const TextStyle(
                    color: Colors.white70,
                    fontStyle: FontStyle.italic,
                  ),
                ),
              const SizedBox(height: 6),
              Text(
                question.prompt,
                style: const TextStyle(
                  color: Colors.white,
                  fontSize: 17,
                  fontWeight: FontWeight.w600,
                ),
              ),
              if (question.code.isNotEmpty) CodeBox(code: question.code),
              const SizedBox(height: 8),
              for (var i = 0; i < question.options.length; i++) _option(i),
              if (_revealed) ..._afterAnswer(),
              const SizedBox(height: 40),
            ],
          ),
        ),
      ),
    );
  }

  /// This function shows points, streak and how close the next free life is.
  Widget _scoreRow() {
    final toLife =
        LivesGame.streakForLife - _game.streak % LivesGame.streakForLife;
    return Row(
      children: [
        _chip(Icons.star, '${_game.points} pts', GameColours.gold),
        const SizedBox(width: 8),
        _chip(
          Icons.local_fire_department,
          'Streak ${_game.streak}',
          Colors.orangeAccent,
        ),
        const SizedBox(width: 8),
        Expanded(
          child: Text(
            '$toLife more right in a row = +1 life',
            style: const TextStyle(color: Colors.white60, fontSize: 12),
          ),
        ),
      ],
    );
  }

  /// This function draws one small icon-and-text badge.
  Widget _chip(IconData icon, String text, Color colour) => Container(
    padding: const EdgeInsets.symmetric(horizontal: 10, vertical: 5),
    decoration: BoxDecoration(
      color: Colors.black26,
      borderRadius: BorderRadius.circular(20),
    ),
    child: Row(
      mainAxisSize: MainAxisSize.min,
      children: [
        Icon(icon, color: colour, size: 18),
        const SizedBox(width: 4),
        Text(
          text,
          style: const TextStyle(
            color: Colors.white,
            fontWeight: FontWeight.bold,
          ),
        ),
      ],
    ),
  );

  /// This function draws one answer, coloured once revealed.
  Widget _option(int index) {
    var look = OptionLook.normal;
    if (_revealed) {
      look = index == _current.question.answerIndex
          ? OptionLook.right
          : (index == _picked ? OptionLook.wrong : OptionLook.faded);
    }
    return AnswerOptionButton(
      index: index,
      text: _current.question.options[index],
      look: look,
      monospace: _current.question.code.isNotEmpty,
      onTap: _revealed ? null : () => _answer(index),
    );
  }

  /// This function shows the gain or loss, the lesson, and the next button.
  List<Widget> _afterAnswer() {
    final outcome = _outcome!;
    final message = outcome.right
        ? '+${outcome.pointsGained} points${outcome.lifeEarned ? '  ·  +1 LIFE for 5 in a row!' : ''}'
        : (_game.isOver ? 'No lives left' : '-1 life · ${_game.lives} left');
    return [
      const SizedBox(height: 6),
      Text(
        message,
        textAlign: TextAlign.center,
        style: TextStyle(
          color: outcome.right ? GameColours.right : GameColours.heart,
          fontWeight: FontWeight.bold,
          fontSize: 16,
        ),
      ),
      ExplanationPanel(
        question: _current.question,
        topicName: _current.topicName,
        chosenIndex: _picked,
      ),
      FilledButton.icon(
        style: FilledButton.styleFrom(
          backgroundColor: GameColours.gold,
          foregroundColor: Colors.black,
        ),
        onPressed: _next,
        icon: Icon(_game.isOver ? Icons.flag : Icons.arrow_forward),
        label: Text(_game.isOver ? 'See my score' : 'Next question'),
      ),
    ];
  }
}

/// This class draws the hearts left in the top bar.
class _Hearts extends StatelessWidget {
  final int lives;

  const _Hearts({required this.lives});

  @override
  Widget build(BuildContext context) {
    return Row(
      mainAxisSize: MainAxisSize.min,
      children: [
        for (var i = 0; i < lives; i++)
          const Padding(
            padding: EdgeInsets.only(right: 2),
            child: Icon(Icons.favorite, color: GameColours.heart, size: 26),
          ),
        if (lives == 0)
          const Icon(Icons.heart_broken, color: GameColours.heart, size: 26),
      ],
    );
  }
}

/// This class shows the final score and, if affordable, a second chance for coins.
class _GameOverDialog extends StatelessWidget {
  final LivesGame game;
  final int coins;
  final bool canBuySecondChance;

  const _GameOverDialog({
    required this.game,
    required this.coins,
    required this.canBuySecondChance,
  });

  @override
  Widget build(BuildContext context) {
    return AlertDialog(
      title: const Text('Out of lives'),
      content: Text(
        'Score: ${game.points} points\n'
        '${game.rightCount} right out of ${game.answered}\n'
        'You earn ${game.points ~/ 5} coins.\n\n'
        '${canBuySecondChance ? 'Spend ${Wallet.secondChanceCost} coins for one more life?' : 'Coins: $coins'}',
      ),
      actions: [
        if (canBuySecondChance)
          TextButton(
            onPressed: () => Navigator.pop(context, true),
            child: Text('Second chance (${Wallet.secondChanceCost} coins)'),
          ),
        FilledButton(
          onPressed: () => Navigator.pop(context, false),
          child: const Text('Finish'),
        ),
      ],
    );
  }
}
