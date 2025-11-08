# global_soundboard.py
# WARNING: global key listening can be sensitive. Use locally and responsibly.
import keyboard
import pygame
import numpy as np
import time
from utils.sound_utils import make_tone

# Initialize pygame mixer only (no display)
pygame.mixer.init(frequency=44100)

# A very small cache of tones per key name
cache = {}

def on_press(event):
    # event.name gives a string like 'a', 'space', '1', 'enter', 'num 1'
    name = event.name or "unknown"
    # Create deterministic frequency per key name
    base = 300 + (abs(hash(name)) % 800)
    # Keep a cached sound
    if name not in cache:
        cache[name] = make_tone(frequency=base, duration_ms=120)
    try:
        cache[name].play()
    except Exception:
        pass  # if mixer busy, ignore

def main():
    print("Global soundboard running. Press ESC to stop (or Ctrl+C in terminal).")
    keyboard.on_press(on_press)
    # Keep running until user presses ESC in terminal or Ctrl+C
    try:
        keyboard.wait('esc')  # waits until 'esc' key is pressed
    except KeyboardInterrupt:
        pass
    print("Stopping global soundboard.")
    keyboard.unhook_all()

if __name__ == "__main__":
    main()
