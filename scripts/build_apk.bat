@echo off
echo ============================================
echo  Building Flutter Release APK
echo ============================================
cd /d "C:\Users\DELL\Documents\Project PDD\frontend"
flutter pub get
flutter build apk --release
echo.
echo APK built at:
echo C:\Users\DELL\Documents\Project PDD\frontend\build\app\outputs\flutter-apk\app-release.apk
echo.
pause
