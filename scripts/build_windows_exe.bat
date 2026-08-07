@echo off
echo ============================================
echo  Building Flutter Windows Desktop EXE
echo ============================================
echo NOTE: Developer Mode must be ON
echo.
cd frontend
flutter pub get
flutter build windows --release
echo.
echo EXE built at:
echo frontend\build\windows\x64\runner\Release\periodontal_recall_ai.exe
echo.
pause
