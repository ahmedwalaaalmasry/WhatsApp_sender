@echo off
echo ====================================
echo  WhatsApp Sender - Build EXE
echo ====================================
echo.

echo Step 1: Installing PyInstaller...
python -m pip install pyinstaller --quiet
if %errorlevel% neq 0 (
    echo Trying with py command...
    py -m pip install pyinstaller --quiet
)

echo.
echo Step 2: Building EXE...
echo.

python -m PyInstaller --onefile --windowed --name "WhatsApp Sender" whatsapp_sender.py
if %errorlevel% neq 0 (
    echo Trying with py command...
    py -m PyInstaller --onefile --windowed --name "WhatsApp Sender" whatsapp_sender.py
)

echo.
echo ====================================
echo  Done! Your EXE is in the dist folder
echo  Look for: dist\WhatsApp Sender.exe
echo ====================================
echo.
pause
