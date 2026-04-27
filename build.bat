@echo off
echo Installing requirements...
pip install -r requirements.txt

echo.
echo Building executable with PyInstaller...
pyinstaller --noconfirm --onefile --windowed --icon "icon.ico" --add-data "icon.ico;." --add-data "logos.png;." --add-data "AsanCraft Group Theme;AsanCraft Group Theme"  "installer.py"

echo.
echo Build complete! You can find your Advanced Installer in the "dist" folder.
pause