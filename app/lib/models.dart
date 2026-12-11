// This file holds the data shapes for subjects, topics and questions.

/// This class is one exam subject with its topics and question bank.
class Subject {
  final String id;
  final String name;
  final String examDate;
  final String examTime;
  final List<Topic> topics;
  final List<Question> questions;

  const Subject({
    required this.id,
    required this.name,
    required this.examDate,
    required this.examTime,
    required this.topics,
    required this.questions,
  });

  /// This function builds a subject from the bank JSON file.
  factory Subject.fromJson(Map<String, dynamic> json) {
    return Subject(
      id: json['id'] as String,
      name: json['name'] as String,
      examDate: json['examDate'] as String,
      examTime: json['examTime'] as String,
      topics: (json['topics'] as List)
          .map((topic) => Topic.fromJson(topic as Map<String, dynamic>))
          .toList(),
      questions: (json['questions'] as List)
          .map(
            (question) => Question.fromJson(question as Map<String, dynamic>),
          )
          .toList(),
    );
  }

  /// This function finds a topic by id, falling back to a general topic.
  Topic topicById(String topicId) {
    return topics.firstWhere(
      (topic) => topic.id == topicId,
      orElse: () => Topic(id: topicId, name: 'General', notes: const []),
    );
  }

  /// This function returns the questions that belong to one topic.
  List<Question> questionsForTopic(String topicId) {
    return questions.where((question) => question.topicId == topicId).toList();
  }
}

/// This class is one exam topic with its revision notes.
class Topic {
  final String id;
  final String name;
  final List<String> notes;
  final List<CodeExample> examples;

  const Topic({
    required this.id,
    required this.name,
    required this.notes,
    this.examples = const [],
  });

  /// This function builds a topic from JSON.
  factory Topic.fromJson(Map<String, dynamic> json) {
    return Topic(
      id: json['id'] as String,
      name: json['name'] as String,
      notes: List<String>.from(json['notes'] as List),
      examples: ((json['examples'] ?? const []) as List)
          .map(
            (example) => CodeExample.fromJson(example as Map<String, dynamic>),
          )
          .toList(),
    );
  }
}

/// This class is one worked code example with its output and explanation.
class CodeExample {
  final String title;
  final String code;
  final String output;
  final String explanation;

  const CodeExample({
    required this.title,
    required this.code,
    required this.output,
    required this.explanation,
  });

  /// This function builds a worked example from JSON.
  factory CodeExample.fromJson(Map<String, dynamic> json) {
    return CodeExample(
      title: json['title'] as String,
      code: json['code'] as String,
      output: (json['output'] ?? '') as String,
      explanation: (json['explanation'] ?? '') as String,
    );
  }
}

/// This class is one scenario-based multiple choice question.
class Question {
  final String id;
  final String topicId;
  final String scenario;
  final String prompt;
  final List<String> options;
  final int answerIndex;
  final String explanation;
  final String code;
  final List<String> walkthrough;
  final List<String> whyWrong;

  const Question({
    required this.id,
    required this.topicId,
    required this.scenario,
    required this.prompt,
    required this.options,
    required this.answerIndex,
    required this.explanation,
    this.code = '',
    this.walkthrough = const [],
    this.whyWrong = const [],
  });

  /// This function builds a question from JSON.
  factory Question.fromJson(Map<String, dynamic> json) {
    return Question(
      id: json['id'] as String,
      topicId: json['topic'] as String,
      scenario: (json['scenario'] ?? '') as String,
      prompt: json['question'] as String,
      options: List<String>.from(json['options'] as List),
      answerIndex: json['answer'] as int,
      explanation: (json['explanation'] ?? '') as String,
      code: (json['code'] ?? '') as String,
      walkthrough: List<String>.from((json['walkthrough'] ?? const []) as List),
      whyWrong: List<String>.from((json['whyWrong'] ?? const []) as List),
    );
  }
}

/// This function returns why one wrong option does not fit, or an empty string if not written.
extension WhyWrong on Question {
  String whyOptionIsWrong(int index) =>
      index >= 0 && index < whyWrong.length ? whyWrong[index] : '';
}

/// This class is a ready-to-sit test: a title and its questions.
class PracticeTest {
  final String key;
  final String title;
  final List<Question> questions;

  const PracticeTest({
    required this.key,
    required this.title,
    required this.questions,
  });
}

/// This function turns an option index into its letter, A to D.
String optionLetter(int index) => String.fromCharCode(65 + index);
