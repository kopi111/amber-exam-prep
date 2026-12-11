import 'package:flutter/material.dart';

import '../../game/leaderboard.dart';
import '../../game/millionaire_game.dart';
import '../../game/question_pool.dart';
import '../../game/wallet.dart';
import '../../models.dart';
import '../../widgets/code_box.dart';
import '../../widgets/game/answer_option_button.dart';
import '../../widgets/game/countdown_clock.dart';
import '../../widgets/game/explanation_panel.dart';
import '../../widgets/game/game_theme.dart';
import 'game_session.dart';

// This file plays the Millionaire mode: 15 questions, 3 lifelines, safe levels at 5 and 10.

/// The steps of one question: choosing, waiting on "Final answer?", and showing the result.
enum _Step { choosing, confirming, revealed }

/// This class shows the Millionaire stage for one game.
class MillionaireScreen extends StatefulWidget {
  final QuestionPool pool;

  const MillionaireScreen({super.key, required this.pool});

  @override
  State<MillionaireScreen> createState() => _MillionaireScreenState();
}

class _MillionaireScreenState extends State<MillionaireScreen> {
  late final MillionaireGame _game = MillionaireGame(
    widget.pool.take(MillionaireGame.ladder.length),
  );
  late final GameSession _session = GameSession(
    GameMode.millionaire,
    widget.pool.subjectId,
  );
  _Step _step = _Step.choosing;
  int? _picked;
  int _shownLevel = 0;
  List<int>? _classVotes;
  TutorAdvice? _tutor;

  GameQuestion get _shown => _game.questions[_shownLevel];

  @override
  void initState() {
    super.initState();
    _session.start().then((_) => _session.progress(0, 'Q1 of 15'));
  }

  @override
  void dispose() {
    if (_game.state == MillionaireState.playing) _session.abandon();
    super.dispose();
  }

  /// This function highlights an option and asks "Final answer?".
  void _pick(int index) {
    if (_step == _Step.revealed) return;
    setState(() {
      _picked = index;
      _step = _Step.confirming;
    });
  }

  /// This function locks in the picked option and reveals right or wrong.
  void _lockIn() {
    final right = _game.answer(_picked!);
    setState(() => _step = _Step.revealed);
    if (!right || _game.state == MillionaireState.won) return _endGame();
    _session.progress(_game.banked, 'Q${_game.level + 1} of 15');
  }

  /// This function treats the clock running out as a wrong answer.
  void _timeUp() {
    if (_step == _Step.revealed) return;
    _game.timeUp();
    setState(() {
      _picked = null;
      _step = _Step.revealed;
    });
    _endGame();
  }

  /// This function leaves with the banked money, then shows the answer.
  void _walkAway() {
    _game.walkAway();
    setState(() {
      _picked = null;
      _step = _Step.revealed;
    });
    _endGame();
  }

  /// This function moves to the next rung of the ladder.
  void _nextQuestion() {
    setState(() {
      _shownLevel = _game.level;
      _picked = null;
      _classVotes = null;
      _tutor = null;
      _step = _Step.choosing;
    });
  }

  /// This function posts the final prize and pays one coin per 1,000 won.
  void _endGame() {
    final prize = _game.finalPrize;
    _session.finish(prize, '${_endLabel()} · \$${withCommas(prize)}');
    Wallet().addCoins(_game.coinsEarned);
  }

  /// This function names how the game ended.
  String _endLabel() => switch (_game.state) {
    MillionaireState.won => 'MILLIONAIRE',
    MillionaireState.walkedAway => 'Walked away at Q${_game.level + 1}',
    _ => 'Out at Q${_game.level + 1}',
  };

  /// This function runs a lifeline and shows what it gave.
  void _useLifeline(Lifeline lifeline) {
    if (!_game.canUse(lifeline) || _step == _Step.revealed) return;
    setState(() {
      switch (lifeline) {
        case Lifeline.fiftyFifty:
          _game.useFiftyFifty();
          if (_game.hiddenOptions.contains(_picked)) _picked = null;
        case Lifeline.askTheClass:
          _classVotes = _game.useAskTheClass();
        case Lifeline.phoneATutor:
          _tutor = _game.usePhoneATutor();
      }
    });
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      backgroundColor: GameColours.stageTop,
      appBar: _appBar(),
      body: Container(
        decoration: GameColours.stage,
        child: SafeArea(
          child: ListView(
            padding: const EdgeInsets.all(14),
            children: [
              _prizeStrip(),
              const SizedBox(height: 10),
              _lifelineRow(),
              if (_classVotes != null) _ClassVotes(votes: _classVotes!),
              if (_tutor != null) _TutorBubble(advice: _tutor!),
              const SizedBox(height: 10),
              _questionCard(),
              for (var i = 0; i < _shown.question.options.length; i++)
                _option(i),
              if (_step == _Step.confirming) _finalAnswerBar(),
              if (_step == _Step.revealed) _afterReveal(),
              const SizedBox(height: 40),
            ],
          ),
        ),
      ),
    );
  }

  /// This function builds the top bar: question number, ladder button and clock.
  PreferredSizeWidget _appBar() => AppBar(
    backgroundColor: GameColours.stageTop,
    foregroundColor: Colors.white,
    title: Text('Question ${_shownLevel + 1} of 15'),
    actions: [
      IconButton(
        tooltip: 'Prize ladder',
        icon: const Icon(Icons.stairs, color: GameColours.gold),
        onPressed: () => _showLadder(context),
      ),
      Padding(
        padding: const EdgeInsets.only(right: 12),
        child: CountdownClock(
          seconds: _game.secondsAllowed,
          runKey: _shownLevel,
          running:
              _step != _Step.revealed &&
              _game.state == MillionaireState.playing,
          onTimeUp: _timeUp,
        ),
      ),
    ],
  );

  /// This function shows what this question is worth and the safe amount.
  Widget _prizeStrip() {
    final worth = MillionaireGame.ladder[_shownLevel];
    return Row(
      children: [
        Expanded(
          child: _pill(
            'Playing for',
            '\$${withCommas(worth)}',
            GameColours.gold,
          ),
        ),
        const SizedBox(width: 8),
        Expanded(
          child: _pill('Banked', '\$${withCommas(_game.banked)}', Colors.white),
        ),
        const SizedBox(width: 8),
        Expanded(
          child: _pill(
            'Safe',
            '\$${withCommas(_game.safeAmount)}',
            GameColours.right,
          ),
        ),
      ],
    );
  }

  /// This function draws one small labelled amount.
  Widget _pill(String label, String value, Color colour) => Container(
    padding: const EdgeInsets.symmetric(vertical: 8),
    decoration: BoxDecoration(
      color: Colors.black26,
      borderRadius: BorderRadius.circular(12),
      border: Border.all(color: colour.withValues(alpha: 0.6)),
    ),
    child: Column(
      children: [
        Text(
          label,
          style: const TextStyle(color: Colors.white70, fontSize: 11),
        ),
        Text(
          value,
          style: TextStyle(
            color: colour,
            fontWeight: FontWeight.bold,
            fontSize: 16,
          ),
        ),
      ],
    ),
  );

  /// This function draws the three lifeline buttons, greyed out once used.
  Widget _lifelineRow() => Row(
    mainAxisAlignment: MainAxisAlignment.spaceEvenly,
    children: [
      _lifeline(Lifeline.fiftyFifty, '50:50', Icons.exposure),
      _lifeline(Lifeline.askTheClass, 'Ask the class', Icons.groups),
      _lifeline(Lifeline.phoneATutor, 'Phone a tutor', Icons.phone_in_talk),
    ],
  );

  /// This function draws one round lifeline button with its label.
  Widget _lifeline(Lifeline lifeline, String label, IconData icon) {
    final free = _game.canUse(lifeline) && _step != _Step.revealed;
    return Opacity(
      opacity: _game.canUse(lifeline) ? 1 : 0.3,
      child: Column(
        children: [
          InkWell(
            customBorder: const CircleBorder(),
            onTap: free ? () => _useLifeline(lifeline) : null,
            child: Container(
              width: 58,
              height: 40,
              decoration: BoxDecoration(
                borderRadius: BorderRadius.circular(20),
                color: GameColours.option,
                border: Border.all(color: GameColours.gold, width: 1.5),
              ),
              child: lifeline == Lifeline.fiftyFifty
                  ? const Center(
                      child: Text(
                        '50:50',
                        style: TextStyle(
                          color: Colors.white,
                          fontWeight: FontWeight.bold,
                        ),
                      ),
                    )
                  : Icon(icon, color: Colors.white),
            ),
          ),
          const SizedBox(height: 4),
          Text(
            label,
            style: const TextStyle(color: Colors.white70, fontSize: 11),
          ),
        ],
      ),
    );
  }

  /// This function draws the scenario, question and any code.
  Widget _questionCard() {
    final question = _shown.question;
    return Container(
      padding: const EdgeInsets.all(14),
      margin: const EdgeInsets.only(bottom: 8),
      decoration: BoxDecoration(
        color: Colors.black38,
        borderRadius: BorderRadius.circular(16),
        border: Border.all(color: GameColours.optionEdge, width: 1.5),
      ),
      child: Column(
        crossAxisAlignment: CrossAxisAlignment.start,
        children: [
          Text(
            _shown.topicName,
            style: const TextStyle(color: GameColours.gold, fontSize: 12),
          ),
          if (question.scenario.isNotEmpty)
            Padding(
              padding: const EdgeInsets.only(top: 6),
              child: Text(
                question.scenario,
                style: const TextStyle(
                  color: Colors.white70,
                  fontStyle: FontStyle.italic,
                ),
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
        ],
      ),
    );
  }

  /// This function draws one option in its current look.
  Widget _option(int index) => AnswerOptionButton(
    index: index,
    text: _shown.question.options[index],
    look: _lookFor(index),
    monospace: _shown.question.code.isNotEmpty,
    onTap: _step == _Step.revealed ? null : () => _pick(index),
  );

  /// This function decides how an option should look right now.
  OptionLook _lookFor(int index) {
    final hidden =
        _shownLevel == _game.level && _game.hiddenOptions.contains(index);
    if (_step != _Step.revealed) {
      if (hidden) return OptionLook.hidden;
      return index == _picked ? OptionLook.picked : OptionLook.normal;
    }
    if (index == _shown.question.answerIndex) return OptionLook.right;
    if (index == _picked) return OptionLook.wrong;
    return OptionLook.faded;
  }

  /// This function asks "Final answer?" with lock-in and walk-away buttons.
  Widget _finalAnswerBar() => Padding(
    padding: const EdgeInsets.only(top: 10),
    child: Row(
      children: [
        Expanded(
          child: FilledButton.icon(
            style: FilledButton.styleFrom(
              backgroundColor: GameColours.picked,
              foregroundColor: Colors.black,
            ),
            onPressed: _lockIn,
            icon: const Icon(Icons.lock),
            label: Text('Final answer: ${optionLetter(_picked!)}'),
          ),
        ),
        const SizedBox(width: 8),
        _walkAwayButton(),
      ],
    ),
  );

  /// This function offers to walk away with the banked money.
  Widget _walkAwayButton() => OutlinedButton(
    style: OutlinedButton.styleFrom(
      foregroundColor: Colors.white,
      side: const BorderSide(color: Colors.white54),
    ),
    onPressed: _walkAway,
    child: Text('Walk away \$${withCommas(_game.banked)}'),
  );

  /// This function shows the lesson and either the next button or the game-over panel.
  Widget _afterReveal() {
    final playing = _game.state == MillionaireState.playing;
    return Column(
      crossAxisAlignment: CrossAxisAlignment.stretch,
      children: [
        ExplanationPanel(
          question: _shown.question,
          topicName: _shown.topicName,
          chosenIndex: _picked,
        ),
        if (playing)
          FilledButton.icon(
            style: FilledButton.styleFrom(
              backgroundColor: GameColours.gold,
              foregroundColor: Colors.black,
            ),
            onPressed: _nextQuestion,
            icon: const Icon(Icons.arrow_upward),
            label: Text(
              'Correct! Banked \$${withCommas(_game.banked)}. Next question',
            ),
          )
        else
          _GameOverPanel(
            state: _game.state,
            prize: _game.finalPrize,
            coins: _game.coinsEarned,
            label: _endLabel(),
          ),
      ],
    );
  }

  /// This function shows the full prize ladder, marking safe levels and the current rung.
  void _showLadder(BuildContext context) {
    showModalBottomSheet(
      context: context,
      backgroundColor: GameColours.stageTop,
      builder: (_) => _LadderSheet(currentLevel: _game.level),
    );
  }
}

/// This class lists the 15 prizes, top prize first.
class _LadderSheet extends StatelessWidget {
  final int currentLevel;

  const _LadderSheet({required this.currentLevel});

  @override
  Widget build(BuildContext context) {
    return ListView(
      padding: const EdgeInsets.all(12),
      shrinkWrap: true,
      children: [
        for (var i = MillionaireGame.ladder.length - 1; i >= 0; i--) _rung(i),
      ],
    );
  }

  /// This function draws one rung: number and prize, gold if safe, highlighted if current.
  Widget _rung(int index) {
    final safe = MillionaireGame.safeLevels.contains(index + 1);
    final current = index == currentLevel;
    return Container(
      color: current ? GameColours.picked : null,
      padding: const EdgeInsets.symmetric(horizontal: 12, vertical: 3),
      child: Row(
        children: [
          SizedBox(
            width: 30,
            child: Text(
              '${index + 1}',
              style: const TextStyle(color: Colors.white70),
            ),
          ),
          Text(
            '\$${withCommas(MillionaireGame.ladder[index])}',
            style: TextStyle(
              color: safe ? GameColours.gold : Colors.white,
              fontWeight: safe ? FontWeight.bold : FontWeight.normal,
            ),
          ),
          if (safe)
            const Text(
              '  SAFE',
              style: TextStyle(color: GameColours.gold, fontSize: 11),
            ),
        ],
      ),
    );
  }
}

/// This class shows the class poll as bars.
class _ClassVotes extends StatelessWidget {
  final List<int> votes;

  const _ClassVotes({required this.votes});

  @override
  Widget build(BuildContext context) {
    return Card(
      color: Colors.black26,
      child: Padding(
        padding: const EdgeInsets.all(10),
        child: Row(
          crossAxisAlignment: CrossAxisAlignment.end,
          children: [
            for (var i = 0; i < votes.length; i++)
              Expanded(
                child: Column(
                  children: [
                    Text(
                      '${votes[i]}%',
                      style: const TextStyle(color: Colors.white),
                    ),
                    Container(
                      height: votes[i].toDouble(),
                      width: 22,
                      color: GameColours.gold,
                    ),
                    Text(
                      optionLetter(i),
                      style: const TextStyle(
                        color: Colors.white,
                        fontWeight: FontWeight.bold,
                      ),
                    ),
                  ],
                ),
              ),
          ],
        ),
      ),
    );
  }
}

/// This class shows what the tutor said on the phone.
class _TutorBubble extends StatelessWidget {
  final TutorAdvice advice;

  const _TutorBubble({required this.advice});

  @override
  Widget build(BuildContext context) {
    final sure = advice.confidence >= 75
        ? "I'm pretty sure"
        : "I'm not certain, but I think";
    return Card(
      color: Colors.black26,
      child: ListTile(
        leading: const Icon(Icons.phone_in_talk, color: GameColours.gold),
        title: Text(
          'Tutor: "$sure it\'s ${optionLetter(advice.optionIndex)}." (${advice.confidence}% sure)',
          style: const TextStyle(color: Colors.white),
        ),
      ),
    );
  }
}

/// This class shows the end of the game: prize, and buttons to play again or leave.
class _GameOverPanel extends StatelessWidget {
  final MillionaireState state;
  final int prize;
  final int coins;
  final String label;

  const _GameOverPanel({
    required this.state,
    required this.prize,
    required this.coins,
    required this.label,
  });

  @override
  Widget build(BuildContext context) {
    final won = state == MillionaireState.won;
    return Card(
      color: Colors.black38,
      child: Padding(
        padding: const EdgeInsets.all(16),
        child: Column(
          children: [
            Icon(
              won ? Icons.emoji_events : Icons.flag,
              color: GameColours.gold,
              size: 48,
            ),
            Text(
              won ? 'YOU ARE A MILLIONAIRE!' : label,
              style: const TextStyle(
                color: Colors.white,
                fontSize: 20,
                fontWeight: FontWeight.bold,
              ),
            ),
            const SizedBox(height: 6),
            Text(
              'You take home \$${withCommas(prize)}',
              style: const TextStyle(
                color: GameColours.gold,
                fontSize: 22,
                fontWeight: FontWeight.w900,
              ),
            ),
            Text(
              '+$coins coins for the Lives shop',
              style: const TextStyle(color: Colors.white70),
            ),
            const SizedBox(height: 12),
            FilledButton(
              onPressed: () => Navigator.pop(context),
              child: const Text('Back to Game Zone'),
            ),
          ],
        ),
      ),
    );
  }
}
