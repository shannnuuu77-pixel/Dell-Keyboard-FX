@echo off
title Build Dell Keyboard FX
python -m pip install --upgrade pip
if errorlevel 1 goto error
python -m pip install -r requirements.txt
if errorlevel 1 goto error
python -m PyInstaller --noconfirm --clean --onefile --windowed --name DellKeyboardFX main.py
if errorlevel 1 goto error
echo.
echo Build complete: dist\DellKeyboardFX.exe
pause
exit /b 0
:error
echo.
echo Build failed. Check the error messages above.
pause
exit /b 1
