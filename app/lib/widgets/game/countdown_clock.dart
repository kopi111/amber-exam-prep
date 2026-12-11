import 'dart:async';

import 'package:flutter/material.dart';

import 'game_theme.dart';

// This file draws a ring clock that counts down and calls back at zero.

/// This class counts down [seconds]; change [runKey] to restart it, set [running] false to pause.
class CountdownClock extends StatefulWidget {
  final int seconds;
  final Object runKey;
  final bool running;
  final VoidCallback onTimeUp;

  const CountdownClock({
    super.key,
    required this.seconds,
    required this.runKey,
    required this.running,
    required this.onTimeUp,
  });

  @override
  State<CountdownClock> createState() => _CountdownClockState();
}

class _CountdownClockState extends State<CountdownClock> {
  Timer? _timer;
  late int _left = widget.seconds;

  @override
  void initState() {
    super.initState();
    _start();
  }

  @override
  void didUpdateWidget(CountdownClock old) {
    super.didUpdateWidget(old);
    if (old.runKey != widget.runKey) {
      _left = widget.seconds;
      _start();
    }
  }

  @override
  void dispose() {
    _timer?.cancel();
    super.dispose();
  }

  /// This function starts ticking once a second.
  void _start() {
    _timer?.cancel();
    _timer = Timer.periodic(const Duration(seconds: 1), (_) => _tick());
  }

  /// This function takes a second off while running and fires at zero.
  void _tick() {
    if (!widget.running || _left <= 0) return;
    setState(() => _left--);
    if (_left == 0) widget.onTimeUp();
  }

  @override
  Widget build(BuildContext context) {
    final urgent = _left <= 5;
    return SizedBox(
      width: 46,
      height: 46,
      child: Stack(
        alignment: Alignment.center,
        children: [
          CircularProgressIndicator(
            value: _left / widget.seconds,
            strokeWidth: 4,
            color: urgent ? GameColours.wrong : GameColours.gold,
            backgroundColor: Colors.white24,
          ),
          Text(
            '$_left',
            style: const TextStyle(
              color: Colors.white,
              fontWeight: FontWeight.bold,
            ),
          ),
        ],
      ),
    );
  }
}
