import 'package:shared_preferences/shared_preferences.dart';

// This file keeps the coins earned in games and the life upgrades bought with them.

/// This class is one thing the shop sells.
class ShopItem {
  final String title;
  final int cost;

  const ShopItem(this.title, this.cost);
}

/// This class saves coins and upgrades on the phone.
class Wallet {
  static const baseLives = 3;
  static const topLives = 5;
  static const secondChanceCost = 60;

  /// The price of the 4th and the 5th starting life.
  static const lifeUpgradeCosts = {4: 150, 5: 400};

  /// This function returns the coins saved.
  Future<int> coins() async =>
      (await SharedPreferences.getInstance()).getInt('game-coins') ?? 0;

  /// This function returns how many lives a Lives game starts with.
  Future<int> startingLives() async =>
      (await SharedPreferences.getInstance()).getInt('game-start-lives') ??
      baseLives;

  /// This function adds coins won in a game.
  Future<void> addCoins(int amount) async {
    final prefs = await SharedPreferences.getInstance();
    await prefs.setInt(
      'game-coins',
      (prefs.getInt('game-coins') ?? 0) + amount,
    );
  }

  /// This function returns the next life upgrade on sale, or null when all are bought.
  Future<ShopItem?> nextLifeUpgrade() async {
    final lives = await startingLives();
    if (lives >= topLives) return null;
    return ShopItem(
      'Start with ${lives + 1} lives',
      lifeUpgradeCosts[lives + 1]!,
    );
  }

  /// This function buys the next life upgrade, failing when coins are short.
  Future<void> buyLifeUpgrade() async {
    final item = await nextLifeUpgrade();
    if (item == null) throw StateError('All life upgrades bought');
    await spend(item.cost);
    final prefs = await SharedPreferences.getInstance();
    await prefs.setInt('game-start-lives', await startingLives() + 1);
  }

  /// This function takes coins away, failing when there are not enough.
  Future<void> spend(int amount) async {
    final have = await coins();
    if (have < amount) throw StateError('Not enough coins');
    final prefs = await SharedPreferences.getInstance();
    await prefs.setInt('game-coins', have - amount);
  }
}
