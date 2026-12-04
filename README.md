# Dell Keyboard FX

A lightweight Windows desktop app that previews keyboard-backlight animations for Dell laptops.

## Important hardware limitation

The Dell Latitude 5400 has a **white, firmware-controlled keyboard backlight** with a small number of brightness states. It does not expose individually addressable keys or a supported API for custom wave/breathing effects.

This project therefore provides an animated **on-screen preview only**. The effect selector and preview brightness do not change the physical keyboard. It intentionally avoids undocumented Embedded Controller (EC) writes and low-level firmware manipulation.

Use the laptop's built-in keyboard shortcut or BIOS setting for the real backlight brightness. The exact shortcut can vary by keyboard layout and BIOS configuration.

## Preview features

- Wave, Breathe, Pulse, Static, and Off preview modes
- Animation speed control
- Off / Dim / Bright preview levels
- Dark, minimal interface
- Python standard library only (Tkinter)

## Run from source

1. Install Python 3.10 or newer from https://www.python.org/downloads/windows/
2. During installation, enable **Add Python to PATH**.
3. Open Command Prompt in this folder.
4. Run:

```bat
python main.py
```

## Build the Windows EXE

Double-click `build.bat`, or run:

```bat
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python -m PyInstaller --noconfirm --clean --onefile --windowed --name DellKeyboardFX main.py
```

The executable will be created at:

```
dist\DellKeyboardFX.exe
```

The EXE is built for Windows. GitHub Actions also builds it automatically when code is pushed to `main`; download it from the workflow run's **Artifacts** section.

## Project structure

```
main.py
requirements.txt
build.bat
.github/workflows/build-windows.yml
```

## Safety and scope

No administrator rights are needed. The app does not install drivers, access the Embedded Controller, modify BIOS settings, or send commands to the physical keyboard.
