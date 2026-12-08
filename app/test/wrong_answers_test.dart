import 'package:amber_exam_prep/score_store.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:shared_preferences/shared_preferences.dart';

// This file checks that wrong answers are kept and cleared correctly.

void main() {
  test('a wrong answer is kept with the option picked', () async {
    SharedPreferences.setMockInitialValues({});
    final store = ScoreStore();
    await store.recordAnswer('python', 'q1', 2, correct: false);
    expect(await store.wrongAnswers('python'), {'q1': 2});
  });

  test('answering it right later takes it off the list', () async {
    SharedPreferences.setMockInitialValues({});
    final store = ScoreStore();
    await store.recordAnswer('python', 'q1', 2, correct: false);
    await store.recordAnswer('python', 'q1', 0, correct: true);
    expect(await store.wrongAnswers('python'), isEmpty);
  });

  test('missed questions saved by the old version still show', () async {
    SharedPreferences.setMockInitialValues({
      'missed-ethics': ['e1', 'e2'],
    });
    final wrong = await ScoreStore().wrongAnswers('ethics');
    expect(wrong.keys.toSet(), {'e1', 'e2'});
    expect(wrong['e1'], ScoreStore.unknownChoice);
  });
}
