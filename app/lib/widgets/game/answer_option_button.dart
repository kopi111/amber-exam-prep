import 'package:flutter/material.dart';

import '../../models.dart';
import 'game_theme.dart';

// This file draws one answer choice as a game-show style button.

/// The look of an option at each moment of a question.
enum OptionLook { normal, picked, right, wrong, hidden, faded }

/// This class is one answer button: letter badge, text, and a colour for its state.
class AnswerOptionButton extends StatelessWidget {
  final int index;
  final String text;
  final OptionLook look;
  final bool monospace;
  final VoidCallback? onTap;

  const AnswerOptionButton({
    super.key,
    required this.index,
    required this.text,
    required this.look,
    this.monospace = false,
    this.onTap,
  });

  @override
  Widget build(BuildContext context) {
    final hidden = look == OptionLook.hidden;
    return Padding(
      padding: const EdgeInsets.symmetric(vertical: 5),
      child: AnimatedOpacity(
        duration: const Duration(milliseconds: 250),
        opacity: hidden ? 0.15 : (look == OptionLook.faded ? 0.55 : 1),
        child: Material(
          color: _fill,
          shape: const StadiumBorder(
            side: BorderSide(color: GameColours.optionEdge, width: 1.5),
          ),
          child: InkWell(
            customBorder: const StadiumBorder(),
            onTap: hidden ? null : onTap,
            child: Padding(
              padding: const EdgeInsets.symmetric(horizontal: 14, vertical: 12),
              child: Row(
                children: [
                  _letter,
                  const SizedBox(width: 12),
                  Expanded(child: _label),
                ],
              ),
            ),
          ),
        ),
      ),
    );
  }

  /// This function picks the button colour for the option's state.
  Color get _fill => switch (look) {
    OptionLook.picked => GameColours.picked,
    OptionLook.right => GameColours.right,
    OptionLook.wrong => GameColours.wrong,
    _ => GameColours.option,
  };

  /// This function draws the gold A/B/C/D badge.
  Widget get _letter => Text(
    '${optionLetter(index)}:',
    style: const TextStyle(
      color: GameColours.gold,
      fontWeight: FontWeight.w900,
      fontSize: 17,
    ),
  );

  /// This function draws the option text, struck out once 50:50 removes it.
  Widget get _label => Text(
    look == OptionLook.hidden ? '' : text,
    style: TextStyle(
      color: Colors.white,
      fontSize: 15,
      fontFamily: monospace ? 'monospace' : null,
    ),
  );
}
