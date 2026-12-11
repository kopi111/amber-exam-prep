import 'package:flutter/material.dart';

// This file holds the app's colours, fonts and the look of shared parts like cards and buttons.

/// This class names the bright colours used across the app.
class AppColours {
  static const violet = Color(0xFF6C2BD9);
  static const deepViolet = Color(0xFF3A0CA3);
  static const pink = Color(0xFFFF4F81);
  static const amber = Color(0xFFFFB020);
  static const orange = Color(0xFFFF7A1A);
  static const teal = Color(0xFF0FB5A6);
  static const blue = Color(0xFF2F80ED);
  static const green = Color(0xFF22C55E);
  static const red = Color(0xFFEF4444);
  static const ink = Color(0xFF1F1537);
  static const paper = Color(0xFFF7F4FF);

  /// The violet-to-pink gradient used on the home header.
  static const brandGradient = LinearGradient(
    begin: Alignment.topLeft,
    end: Alignment.bottomRight,
    colors: [deepViolet, violet, pink],
  );

  /// This function picks green, amber or red for a score out of 100.
  static Color forScore(int percent) =>
      percent >= 70 ? green : (percent >= 50 ? amber : red);
}

/// This class is one subject's colours and icon.
class SubjectStyle {
  final Color main;
  final Color light;
  final IconData icon;
  final String short;

  const SubjectStyle(this.main, this.light, this.icon, this.short);

  /// The subject's two-colour gradient for headers and cards.
  LinearGradient get gradient => LinearGradient(
    begin: Alignment.topLeft,
    end: Alignment.bottomRight,
    colors: [main, light],
  );

  static const _bySubject = {
    'communication': SubjectStyle(
      Color(0xFF2F6FED),
      Color(0xFF34C3FF),
      Icons.campaign_rounded,
      'Comms',
    ),
    'ethics': SubjectStyle(
      Color(0xFF0E9F8E),
      Color(0xFF5EE0A0),
      Icons.balance_rounded,
      'Ethics',
    ),
    'python': SubjectStyle(
      Color(0xFFF26B1D),
      Color(0xFFFFC23D),
      Icons.code_rounded,
      'Python',
    ),
    'intro_ai': SubjectStyle(
      Color(0xFFD6337F),
      Color(0xFFA855F7),
      Icons.psychology_rounded,
      'AI',
    ),
    'discrete_math': SubjectStyle(
      Color(0xFF5B3FD9),
      Color(0xFF4FA3FF),
      Icons.functions_rounded,
      'Maths',
    ),
  };

  /// This function returns a subject's style, or the brand violet for an unknown id.
  static SubjectStyle of(String subjectId) =>
      _bySubject[subjectId] ??
      const SubjectStyle(
        AppColours.violet,
        AppColours.pink,
        Icons.school_rounded,
        'Study',
      );
}

/// This class builds the light and dark themes.
class AppTheme {
  static const bodyFont = 'Nunito';
  static const titleFont = 'Fredoka';

  /// This function builds the light theme.
  static ThemeData light() => _build(Brightness.light);

  /// This function builds the dark theme.
  static ThemeData dark() => _build(Brightness.dark);

  /// This function builds a theme for one brightness.
  static ThemeData _build(Brightness brightness) {
    final dark = brightness == Brightness.dark;
    final scheme = ColorScheme.fromSeed(
      seedColor: AppColours.violet,
      brightness: brightness,
      primary: dark ? const Color(0xFFB79BFF) : AppColours.violet,
      secondary: AppColours.pink,
      tertiary: AppColours.amber,
      surface: dark ? const Color(0xFF17122A) : AppColours.paper,
    );
    final base = ThemeData(
      colorScheme: scheme,
      useMaterial3: true,
      fontFamily: bodyFont,
    );
    return base.copyWith(
      scaffoldBackgroundColor: scheme.surface,
      textTheme: _text(base.textTheme),
      appBarTheme: AppBarTheme(
        backgroundColor: dark ? const Color(0xFF231A3D) : AppColours.violet,
        foregroundColor: Colors.white,
        centerTitle: false,
        actionsIconTheme: const IconThemeData(color: Colors.white),
        titleTextStyle: const TextStyle(
          fontFamily: titleFont,
          fontSize: 21,
          fontWeight: FontWeight.w600,
          color: Colors.white,
        ),
      ),
      cardTheme: CardThemeData(
        elevation: 0,
        color: dark ? const Color(0xFF221A3A) : Colors.white,
        margin: const EdgeInsets.symmetric(vertical: 5),
        shape: RoundedRectangleBorder(
          borderRadius: BorderRadius.circular(18),
          side: BorderSide(
            color: dark ? Colors.white10 : const Color(0xFFE7E0FA),
          ),
        ),
      ),
      filledButtonTheme: FilledButtonThemeData(
        style: FilledButton.styleFrom(
          shape: RoundedRectangleBorder(
            borderRadius: BorderRadius.circular(14),
          ),
          padding: const EdgeInsets.symmetric(horizontal: 18, vertical: 14),
          textStyle: const TextStyle(
            fontFamily: bodyFont,
            fontWeight: FontWeight.w800,
            fontSize: 15,
          ),
        ),
      ),
      textButtonTheme: TextButtonThemeData(
        style: TextButton.styleFrom(
          textStyle: const TextStyle(
            fontFamily: bodyFont,
            fontWeight: FontWeight.w800,
          ),
        ),
      ),
      floatingActionButtonTheme: FloatingActionButtonThemeData(
        backgroundColor: AppColours.amber,
        foregroundColor: AppColours.ink,
        shape: RoundedRectangleBorder(borderRadius: BorderRadius.circular(18)),
        extendedTextStyle: const TextStyle(
          fontFamily: bodyFont,
          fontWeight: FontWeight.w800,
        ),
      ),
      chipTheme: base.chipTheme.copyWith(
        shape: RoundedRectangleBorder(borderRadius: BorderRadius.circular(20)),
        labelStyle: const TextStyle(
          fontFamily: bodyFont,
          fontWeight: FontWeight.w700,
        ),
      ),
      listTileTheme: const ListTileThemeData(
        titleTextStyle: TextStyle(
          fontFamily: bodyFont,
          fontWeight: FontWeight.w800,
          fontSize: 16,
        ),
      ),
      progressIndicatorTheme: const ProgressIndicatorThemeData(
        color: AppColours.amber,
      ),
    );
  }

  /// This function puts the rounded Fredoka font on headings and bolder Nunito on body text.
  static TextTheme _text(TextTheme base) {
    TextStyle? title(TextStyle? style) =>
        style?.copyWith(fontFamily: titleFont, fontWeight: FontWeight.w600);
    return base.copyWith(
      displayLarge: title(base.displayLarge),
      displayMedium: title(base.displayMedium),
      displaySmall: title(base.displaySmall),
      headlineMedium: title(base.headlineMedium),
      headlineSmall: title(base.headlineSmall),
      titleLarge: title(base.titleLarge),
      titleMedium: base.titleMedium?.copyWith(fontWeight: FontWeight.w800),
      titleSmall: base.titleSmall?.copyWith(fontWeight: FontWeight.w800),
      bodyMedium: base.bodyMedium?.copyWith(fontWeight: FontWeight.w600),
    );
  }
}
