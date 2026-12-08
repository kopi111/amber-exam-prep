import 'package:flutter_tts/flutter_tts.dart';
import 'package:shared_preferences/shared_preferences.dart';

import 'models.dart';

// This file wraps the phone's text-to-speech engine.

/// This class reads questions, answers and notes out loud.
class Speaker {
  Speaker._();

  static final Speaker instance = Speaker._();

  final FlutterTts _tts = FlutterTts();
  bool _ready = false;

  /// The reading speed from 1 (slowest) to 10 (the old full speed); 8 is the default.
  int speedLevel = 8;

  /// Whether tests read each question and answer aloud by themselves.
  bool autoRead = true;

  static const _speedKey = 'speech-speed-level';
  static const _autoReadKey = 'speech-auto-read';
  static const _fullSpeedRate = 0.45;

  /// This function sets up the voice and the saved speed once, before the first speech.
  Future<void> _ensureReady() async {
    if (_ready) return;
    await _tts.setLanguage('en-US');
    await _tts.awaitSpeakCompletion(true);
    await loadSpeed();
    _ready = true;
  }

  /// This function reads the saved speed level from the phone.
  Future<void> loadSpeed() async {
    final prefs = await SharedPreferences.getInstance();
    speedLevel = prefs.getInt(_speedKey) ?? 8;
  }

  /// This function reads the saved auto-read choice from the phone.
  Future<void> loadAutoRead() async {
    final prefs = await SharedPreferences.getInstance();
    autoRead = prefs.getBool(_autoReadKey) ?? true;
  }

  /// This function turns auto-read on or off, saves it, and stops any speech when off.
  Future<void> setAutoRead(bool on) async {
    autoRead = on;
    if (!on) await stop();
    final prefs = await SharedPreferences.getInstance();
    await prefs.setBool(_autoReadKey, on);
  }

  /// This function changes the speed level and saves it on the phone.
  Future<void> setSpeed(int level) async {
    speedLevel = level.clamp(1, 10);
    final prefs = await SharedPreferences.getInstance();
    await prefs.setInt(_speedKey, speedLevel);
  }

  /// This function turns the 1-10 speed level into the voice engine's rate.
  double get _rate => _fullSpeedRate * speedLevel / 10;

  /// This function speaks the text and waits until it is finished.
  Future<void> say(String text) async {
    await _ensureReady();
    await _tts.setSpeechRate(_rate);
    await _tts.speak(text);
  }

  /// This function stops any speech that is playing.
  Future<void> stop() => _tts.stop();

  /// This function builds the words read for a question and its options.
  String questionScript(Question question, int number) {
    final options = [
      for (var i = 0; i < question.options.length; i++)
        'Option ${optionLetter(i)}. ${_speakable(question.options[i])}.',
    ].join(' ');
    final codeHint = question.code.isEmpty ? '' : 'Look at the code on screen.';
    return 'Question $number. ${question.scenario} ${question.prompt} $codeHint $options';
  }

  /// This function turns the output-line bar into a spoken pause.
  String _speakable(String text) => text.replaceAll(' | ', ', then, ');

  /// This function builds the words read after the student answers.
  String feedbackScript(Question question, int chosenIndex) {
    final verdict = chosenIndex == question.answerIndex
        ? 'Correct.'
        : 'Not quite.';
    final answer = optionLetter(question.answerIndex);
    final walkthrough = question.walkthrough.isEmpty
        ? ''
        : ' Here is the code explained. ${question.walkthrough.join(' ')}';
    return '$verdict The answer is $answer, ${_speakable(question.options[question.answerIndex])}. '
        '${question.explanation}$walkthrough';
  }
}
