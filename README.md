# Keyboard Soundboard  
A fun and interactive desktop application that plays sounds whenever you press a key!  
It includes two modes:  
- *App Mode* – Works inside the app window.  
- *Global Mode* – Works across your entire system (browser, editor, etc.) for a satisfying typing sound effect.

## Features  
- Real-time sound feedback for each keyboard key.  
- Works globally across all applications.  
- Lightweight and works offline.  
- Comes with a professional Windows installer.  
- Built entirely with Python — no external dependencies needed after installation.

## Technologies Used  
- *Python 3*  
- *Pygame* – For sound playback and event handling.  
- *NumPy* – For sound wave generation.  
- *Keyboard* – For system-wide key detection.  
- *PyInstaller* – To convert Python code into standalone `.exe` files.  
- *Inno Setup* – To package both app versions into one installer.  
- *VS Code* – For development and debugging.

## Installation  

1. Download and run *KeyboardSoundboardSetup.exe*  
2. Follow the setup wizard instructions.  
3. After installation, you’ll find two shortcuts:
   - *Keyboard Soundboard (App Mode)** 
   - *Keyboard Soundboard (Global Mode)*  

> *Note:*
> For Global Mode to work across all applications, right-click the shortcut and choose *“Run as administrator.”*

## How It Works  

- Every time you press a key, the app generates and plays a unique tone or sound.  
- *App Mode:* Uses `pygame` to handle key events within the app window.  
- *Global Mode:* Uses the `keyboard` library to listen for system-wide keypresses and play sounds even outside the app.
