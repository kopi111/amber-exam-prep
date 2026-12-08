import 'package:flutter/material.dart';

import '../speaker.dart';

// This file holds the button that sets how fast the app reads aloud.

/// This class is a top-bar button that opens the reading speed slider.
class SpeedButton extends StatelessWidget {
  const SpeedButton({super.key});

  /// This function opens the speed slider in a small sheet at the bottom.
  Future<void> _openSlider(BuildContext context) async {
    await Speaker.instance.loadSpeed();
    await Speaker.instance.loadAutoRead();
    if (!context.mounted) return;
    await showModalBottomSheet<void>(
      context: context,
      builder: (_) => const _SpeedSheet(),
    );
  }

  @override
  Widget build(BuildContext context) {
    return IconButton(
      tooltip: 'Reading speed',
      icon: const Icon(Icons.speed),
      onPressed: () => _openSlider(context),
    );
  }
}

/// This class is the sheet with the 1-10 speed slider and a "hear it" button.
class _SpeedSheet extends StatefulWidget {
  const _SpeedSheet();

  @override
  State<_SpeedSheet> createState() => _SpeedSheetState();
}

class _SpeedSheetState extends State<_SpeedSheet> {
  int _level = Speaker.instance.speedLevel;
  bool _autoRead = Speaker.instance.autoRead;

  /// This function turns reading aloud in tests on or off and saves it.
  void _changeAutoRead(bool on) {
    setState(() => _autoRead = on);
    Speaker.instance.setAutoRead(on);
  }

  /// This function saves the new level as the slider moves.
  void _change(double value) {
    setState(() => _level = value.round());
    Speaker.instance.setSpeed(_level);
  }

  /// This function plays a short sample at the chosen speed.
  Future<void> _hearSample() async {
    await Speaker.instance.stop();
    await Speaker.instance.say('This is how fast I will read to you.');
  }

  @override
  Widget build(BuildContext context) {
    return SafeArea(
      child: Padding(
        padding: const EdgeInsets.fromLTRB(20, 16, 20, 20),
        child: Column(
          mainAxisSize: MainAxisSize.min,
          children: [
            SwitchListTile(
              contentPadding: EdgeInsets.zero,
              title: const Text('Read tests aloud'),
              subtitle: Text(
                _autoRead
                    ? 'Questions and answers are read out by themselves'
                    : 'Off. Tap "Read to me" when you want to hear one',
              ),
              value: _autoRead,
              onChanged: _changeAutoRead,
            ),
            const Divider(),
            Text(
              'Reading speed: $_level / 10',
              style: Theme.of(context).textTheme.titleMedium,
            ),
            Slider(
              value: _level.toDouble(),
              min: 1,
              max: 10,
              divisions: 9,
              label: '$_level',
              onChanged: _change,
            ),
            const Row(
              mainAxisAlignment: MainAxisAlignment.spaceBetween,
              children: [Text('Slower'), Text('Faster')],
            ),
            const SizedBox(height: 8),
            FilledButton.icon(
              onPressed: _hearSample,
              icon: const Icon(Icons.volume_up),
              label: const Text('Hear it'),
            ),
          ],
        ),
      ),
    );
  }
}
