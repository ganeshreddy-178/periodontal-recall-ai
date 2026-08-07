@echo off
echo ============================================
echo  Running Flutter App - Android
echo ============================================
cd frontend
flutter pub get
flutter run -d android
pause
