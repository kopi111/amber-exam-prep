import 'package:firebase_core/firebase_core.dart';
import 'package:flutter/foundation.dart';

// This file holds the Firebase project settings for the Amber Quiz Game.

/// This class gives the Firebase settings for the platform the app runs on.
class AmberFirebaseOptions {
  static const _web = FirebaseOptions(
    apiKey: 'AIzaSyBsXIeBX0T79SziUUKJfArxfuIPhUsTJg4',
    appId: '1:556627003386:web:5637f0fc2c28f56e2a4643',
    messagingSenderId: '556627003386',
    projectId: 'amber-quiz-game-ja',
    authDomain: 'amber-quiz-game-ja.firebaseapp.com',
    storageBucket: 'amber-quiz-game-ja.firebasestorage.app',
  );

  static const _android = FirebaseOptions(
    apiKey: 'AIzaSyAlWf47IKh3JYvGVMh8zzaUFXwcYMvOLuI',
    appId: '1:556627003386:android:b23cf59e9d9908dc2a4643',
    messagingSenderId: '556627003386',
    projectId: 'amber-quiz-game-ja',
    storageBucket: 'amber-quiz-game-ja.firebasestorage.app',
  );

  /// This function returns the web settings in a browser and the Android settings elsewhere.
  static FirebaseOptions get currentPlatform => kIsWeb ? _web : _android;
}
