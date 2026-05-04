import pygame
import random
from ui import Card
from utils import load_image, load_sound

class GameSession:
    def __init__(self, screen_width, screen_height):
        self.sw = screen_width
        self.sh = screen_height
        
        self.cards = []
        self.first_flipped = None
        self.second_flipped = None
        
        self.moves = 0
        self.attempts = 0
        self.matches = 0
        self.time_left = 0
        self.total_pairs = 0
        
        self.wait_timer = 0
        self.is_waiting = False
        
        # Load sounds
        self.snd_flip = load_sound('flip.wav')
        self.snd_match = load_sound('match.wav')
        
    def start_level(self, level_data):
        cols, rows = level_data['grid']
        self.time_left = level_data['target_time']
        self.total_pairs = (cols * rows) // 2
        
        self.moves = 0
        self.attempts = 0
        self.matches = 0
        
        self.cards = []
        self.first_flipped = None
        self.second_flipped = None
        self.is_waiting = False
        self.wait_timer = 0
        
        self._generate_grid(cols, rows)
        
    def _generate_grid(self, cols, rows):
        card_size = 100
        padding = 10
        
        # Dynamic sizing for large grids
        if cols > 6:
            card_size = 80
            
        grid_width = cols * card_size + (cols - 1) * padding
        grid_height = rows * card_size + (rows - 1) * padding
        
        start_x = (self.sw - grid_width) // 2
        start_y = (self.sh - grid_height) // 2 + 30 # Offset for HUD
        
        pairs = list(range(self.total_pairs)) * 2
        random.shuffle(pairs)
        
        back_img = load_image('card_back.png')
        if not back_img:
            back_img = pygame.Surface((card_size, card_size))
            back_img.fill((50, 50, 50))
            
        for i in range(rows):
            for j in range(cols):
                idx = i * cols + j
                if idx < len(pairs):
                    card_id = pairs[idx]
                    face_img = load_image(f'card_{card_id}.png')
                    if not face_img:
                        face_img = pygame.Surface((card_size, card_size))
                        face_img.fill((200, 200, 200))
                        
                    x = start_x + j * (card_size + padding)
                    y = start_y + i * (card_size + padding)
                    
                    self.cards.append(Card(card_id, face_img, back_img, x, y, size=card_size))

    def update(self, dt):
        if self.time_left > 0 and self.matches < self.total_pairs:
            self.time_left -= dt
            
        if self.is_waiting:
            self.wait_timer -= dt
            if self.wait_timer <= 0:
                self.is_waiting = False
                self.first_flipped.flip()
                self.second_flipped.flip()
                self.first_flipped = None
                self.second_flipped = None
                
        for card in self.cards:
            card.update(dt)
            
    def draw(self, surface):
        for card in self.cards:
            card.draw(surface)
            
    def handle_click(self, pos):
        if self.is_waiting or self.matches == self.total_pairs or self.time_left <= 0:
            return
            
        for card in self.cards:
            if card.rect.collidepoint(pos) and not card.is_face_up and not card.is_matched and not card.is_animating:
                card.flip()
                if self.snd_flip:
                    self.snd_flip.play()
                
                if not self.first_flipped:
                    self.first_flipped = card
                elif not self.second_flipped:
                    self.second_flipped = card
                    self.moves += 1
                    self.attempts += 1
                    self.check_match()
                break

    def handle_hover(self, pos):
        for card in self.cards:
            card.check_hover(pos)
            
    def check_match(self):
        if self.first_flipped.card_id == self.second_flipped.card_id:
            self.matches += 1
            self.first_flipped.is_matched = True
            self.second_flipped.is_matched = True
            if self.snd_match:
                self.snd_match.play()
            self.first_flipped = None
            self.second_flipped = None
        else:
            self.is_waiting = True
            self.wait_timer = 1.0 # Wait 1 second before flipping back
            
    def is_game_over(self):
        return self.matches == self.total_pairs or self.time_left <= 0
        
    def is_win(self):
        return self.matches == self.total_pairs

    def hint(self):
        # Briefly reveal unmatched cards (costs time penalty)
        self.time_left -= 5
        for card in self.cards:
            if not card.is_matched and not card.is_face_up:
                card.flip()
        self.is_waiting = True
        self.wait_timer = 2.0
