@echo off
echo ============================================
echo  Building Flutter Release APK
echo ============================================
cd frontend
flutter pub get
flutter build apk --release
echo.
echo APK built at:
echo frontend\build\app\outputs\flutter-apk\app-release.apk
echo.
pause
