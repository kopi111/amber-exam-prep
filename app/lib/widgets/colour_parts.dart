import 'package:flutter/material.dart';

import '../theme/app_theme.dart';

// This file holds the colourful building blocks shared by many screens.

/// This class is an app bar painted with a gradient.
class GradientAppBar extends StatelessWidget implements PreferredSizeWidget {
  final Widget title;
  final Gradient gradient;
  final List<Widget>? actions;
  final PreferredSizeWidget? bottom;

  const GradientAppBar({
    super.key,
    required this.title,
    this.gradient = AppColours.brandGradient,
    this.actions,
    this.bottom,
  });

  @override
  Size get preferredSize =>
      Size.fromHeight(kToolbarHeight + (bottom?.preferredSize.height ?? 0));

  @override
  Widget build(BuildContext context) {
    return AppBar(
      title: title,
      actions: actions,
      bottom: bottom,
      backgroundColor: Colors.transparent,
      flexibleSpace: Container(decoration: BoxDecoration(gradient: gradient)),
    );
  }
}

/// This class is a rounded square icon on a coloured background.
class IconBadge extends StatelessWidget {
  final IconData icon;
  final Gradient gradient;
  final double size;

  const IconBadge({
    super.key,
    required this.icon,
    required this.gradient,
    this.size = 46,
  });

  @override
  Widget build(BuildContext context) {
    return Container(
      width: size,
      height: size,
      decoration: BoxDecoration(
        gradient: gradient,
        borderRadius: BorderRadius.circular(size * 0.32),
        boxShadow: [
          BoxShadow(
            color: gradient.colors.first.withValues(alpha: 0.35),
            blurRadius: 10,
            offset: const Offset(0, 4),
          ),
        ],
      ),
      child: Icon(icon, color: Colors.white, size: size * 0.55),
    );
  }
}

/// This class is a circle that fills up to a score, with the number in the middle.
class ScoreRing extends StatelessWidget {
  final int percent;
  final double size;
  final Color? colour;
  final Color trackColour;

  const ScoreRing({
    super.key,
    required this.percent,
    this.size = 44,
    this.colour,
    this.trackColour = const Color(0x22000000),
  });

  @override
  Widget build(BuildContext context) {
    final taken = percent >= 0;
    final paint = colour ?? AppColours.forScore(percent);
    return SizedBox(
      width: size,
      height: size,
      child: Stack(
        alignment: Alignment.center,
        children: [
          SizedBox.expand(
            child: CircularProgressIndicator(
              value: taken ? percent / 100 : 0,
              strokeWidth: size * 0.11,
              strokeCap: StrokeCap.round,
              color: paint,
              backgroundColor: trackColour,
            ),
          ),
          Text(
            taken ? '$percent%' : '—',
            style: TextStyle(
              fontSize: size * 0.24,
              fontWeight: FontWeight.w900,
              color: taken ? paint : Colors.grey,
            ),
          ),
        ],
      ),
    );
  }
}

/// This class is a section heading with a coloured bar in front.
class SectionHeading extends StatelessWidget {
  final String text;
  final Color colour;

  const SectionHeading(this.text, {super.key, this.colour = AppColours.violet});

  @override
  Widget build(BuildContext context) {
    return Padding(
      padding: const EdgeInsets.fromLTRB(2, 18, 2, 8),
      child: Row(
        children: [
          Container(
            width: 5,
            height: 20,
            decoration: BoxDecoration(
              color: colour,
              borderRadius: BorderRadius.circular(3),
            ),
          ),
          const SizedBox(width: 8),
          Expanded(
            child: Text(
              text,
              style: const TextStyle(
                fontFamily: AppTheme.titleFont,
                fontSize: 18,
                fontWeight: FontWeight.w600,
              ),
            ),
          ),
        ],
      ),
    );
  }
}

/// This class is a white card with a coloured icon badge, title, subtitle and arrow.
class ColourTile extends StatelessWidget {
  final IconData icon;
  final Gradient gradient;
  final String title;
  final String subtitle;
  final VoidCallback? onTap;
  final Widget? trailing;

  const ColourTile({
    super.key,
    required this.icon,
    required this.gradient,
    required this.title,
    required this.subtitle,
    this.onTap,
    this.trailing,
  });

  @override
  Widget build(BuildContext context) {
    return Card(
      clipBehavior: Clip.antiAlias,
      child: InkWell(
        onTap: onTap,
        child: Padding(
          padding: const EdgeInsets.all(12),
          child: Row(
            children: [
              IconBadge(icon: icon, gradient: gradient),
              const SizedBox(width: 12),
              Expanded(
                child: Column(
                  crossAxisAlignment: CrossAxisAlignment.start,
                  children: [
                    Text(
                      title,
                      style: const TextStyle(
                        fontWeight: FontWeight.w800,
                        fontSize: 16,
                      ),
                    ),
                    const SizedBox(height: 2),
                    Text(
                      subtitle,
                      style: TextStyle(
                        color: Theme.of(context).colorScheme.onSurfaceVariant,
                        fontSize: 13,
                      ),
                    ),
                  ],
                ),
              ),
              trailing ??
                  Icon(
                    Icons.chevron_right_rounded,
                    color: gradient.colors.first,
                  ),
            ],
          ),
        ),
      ),
    );
  }
}
