# 📱 Frontend — Flutter Mobile & Web Application

**Technology:** Flutter 3.44, Dart, Provider, Material 3

## What This Folder Contains
Cross-platform frontend app for Android, Web (Chrome), and Windows Desktop.

## Folder Structure
```
flutter_app/
├── lib/
│   ├── screens/          ← 14 App Screens
│   │   ├── splash_screen.dart
│   │   ├── login_screen.dart
│   │   ├── register_screen.dart
│   │   ├── forgot_password_screen.dart
│   │   ├── home_screen.dart
│   │   ├── dashboard_screen.dart
│   │   ├── patients_screen.dart
│   │   ├── patient_form_screen.dart
│   │   ├── image_upload_screen.dart
│   │   ├── results_screen.dart
│   │   ├── history_screen.dart
│   │   ├── profile_screen.dart
│   │   ├── admin_screen.dart
│   │   └── settings_screen.dart
│   ├── providers/        ← State management
│   ├── models/           ← Data models
│   ├── services/         ← API service layer
│   ├── theme/            ← Material 3 design theme
│   └── widgets/          ← Reusable components
├── android/              ← Android build files
├── web/                  ← Web build files
└── pubspec.yaml          ← Flutter dependencies
```

## How to Run
```bash
flutter pub get
flutter run -d chrome     # Web
flutter run -d android    # Android
flutter build apk --release  # Build APK
```

## APK Location
```
build/app/outputs/flutter-apk/app-release.apk
```
