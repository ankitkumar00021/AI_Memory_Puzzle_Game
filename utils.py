import os
import json
import pygame

# --- Colors ---
BG_COLOR = (20, 24, 34)
TEXT_COLOR = (240, 240, 240)
HIGHLIGHT_COLOR = (100, 150, 255)
MATCH_COLOR = (100, 255, 100)
BUTTON_COLOR = (50, 60, 80)
BUTTON_HOVER = (70, 85, 110)
PANEL_COLOR = (30, 36, 50)

# --- File Paths ---
SCORE_FILE = 'high_score.json'
ASSETS_DIR = 'assets'
IMAGES_DIR = os.path.join(ASSETS_DIR, 'images')
SOUNDS_DIR = os.path.join(ASSETS_DIR, 'sounds')

def load_best_score():
    if os.path.exists(SCORE_FILE):
        try:
            with open(SCORE_FILE, 'r') as f:
                data = json.load(f)
                return data.get('best_score', 0)
        except:
            return 0
    return 0

def save_best_score(score):
    best = load_best_score()
    if score > best:
        with open(SCORE_FILE, 'w') as f:
            json.dump({'best_score': score}, f)
        return True
    return False

def load_image(filename):
    path = os.path.join(IMAGES_DIR, filename)
    if os.path.exists(path):
        return pygame.image.load(path).convert_alpha()
    return None

def load_sound(filename):
    path = os.path.join(SOUNDS_DIR, filename)
    if os.path.exists(path):
        return pygame.mixer.Sound(path)
    return None
