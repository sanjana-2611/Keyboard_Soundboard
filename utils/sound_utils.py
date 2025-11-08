# utils/sound_utils.py
import numpy as np
import pygame

def make_tone(frequency=440, duration_ms=150, volume=0.4, sample_rate=44100):
    """Generate a simple stereo sine-wave tone and return as a pygame Sound."""
    n_samples = int(sample_rate * duration_ms / 1000)
    t = np.linspace(0, duration_ms / 1000, n_samples, False)
    wave = 0.5 * np.sin(2 * np.pi * frequency * t)
    envelope = np.linspace(1, 0, n_samples)  # fade-out
    wave *= envelope
    wave = (wave * 32767 * volume).astype(np.int16)
    # Mono -> stereo by duplicating the channel
    stereo_wave = np.column_stack((wave, wave))
    return pygame.sndarray.make_sound(stereo_wave)
