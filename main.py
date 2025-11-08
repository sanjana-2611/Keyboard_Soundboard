# main.py
import pygame
import random
import sys
from utils.sound_utils import make_tone

# Initialize pygame and mixer
pygame.init()
pygame.mixer.init(frequency=44100)

# Window setup
WIDTH, HEIGHT = 800, 400
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("🎧 Full Keyboard Soundboard")

# Colors
BLACK = (10, 10, 10)
WHITE = (255, 255, 255)
CYAN = (0, 255, 255)
COLORS = [(255, 99, 71), (0, 255, 127), (135, 206, 250), (255, 215, 0)]

# Font
font = pygame.font.Font(None, 48)

# Build tones dictionary
tones = {}

# Printable ASCII keys (space .. ~)
for i, key_code in enumerate(range(32, 127)):
    freq = 200 + (i * 10)
    tones[key_code] = make_tone(frequency=freq, duration_ms=150)

# Numpad keys
keypad_keys = [
    pygame.K_KP0, pygame.K_KP1, pygame.K_KP2, pygame.K_KP3,
    pygame.K_KP4, pygame.K_KP5, pygame.K_KP6, pygame.K_KP7,
    pygame.K_KP8, pygame.K_KP9, pygame.K_KP_PLUS, pygame.K_KP_MINUS,
    pygame.K_KP_MULTIPLY, pygame.K_KP_DIVIDE, pygame.K_KP_PERIOD,
    pygame.K_KP_ENTER
]
for i, key_code in enumerate(keypad_keys):
    freq = 1000 + (i * 40)
    tones[key_code] = make_tone(frequency=freq, duration_ms=180)

# Add both Enter keys (main + numpad)
tones[pygame.K_RETURN] = make_tone(frequency=850, duration_ms=200)
tones[pygame.K_KP_ENTER] = tones.get(pygame.K_KP_ENTER) or make_tone(frequency=950, duration_ms=200)

# Helper to draw centered text
def draw_text_center(text, y, color=WHITE, size=48):
    f = pygame.font.Font(None, size)
    render = f.render(text, True, color)
    rect = render.get_rect(center=(WIDTH // 2, y))
    screen.blit(render, rect)

# Simple visual pulse class (keeps visual code tidy)
class Pulse:
    def __init__(self, x, y, color):
        self.x, self.y = x, y
        self.radius = 10
        self.color = color
        self.life = 20
    def step(self):
        self.radius += 6
        self.life -= 1
        pygame.draw.circle(screen, self.color, (self.x, self.y), max(1, self.radius), 3)
        return self.life > 0

pulses = []

running = True
last_key = None

while running:
    screen.fill(BLACK)
    draw_text_center("🎹 Full Keyboard Soundboard", 60, CYAN)
    draw_text_center("Press ANY key to play sound (ESC to exit)", 120, WHITE, 28)
    if last_key:
        draw_text_center(f"You pressed: {last_key}", 200, random.choice(COLORS), 36)

    # show pulses
    pulses = [p for p in pulses if p.step()]

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                running = False
            else:
                # play if we have a tone
                tone = tones.get(event.key)
                if tone:
                    tone.play()
                last_key = pygame.key.name(event.key)
                # add a pulse at a random x location
                px = random.randint(100, WIDTH - 100)
                py = random.randint(220, HEIGHT - 60)
                pulses.append(Pulse(px, py, random.choice(COLORS)))

    pygame.display.flip()

pygame.quit()
sys.exit()
