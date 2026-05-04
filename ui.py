import pygame
from utils import TEXT_COLOR, BUTTON_COLOR, BUTTON_HOVER, BG_COLOR, PANEL_COLOR

class Button:
    def __init__(self, x, y, width, height, text, font_size=36, border_radius=10):
        self.rect = pygame.Rect(x, y, width, height)
        self.text = text
        self.font = pygame.font.SysFont('Arial', font_size, bold=True)
        self.border_radius = border_radius
        self.is_hovered = False
        
    def draw(self, surface):
        color = BUTTON_HOVER if self.is_hovered else BUTTON_COLOR
        pygame.draw.rect(surface, color, self.rect, border_radius=self.border_radius)
        pygame.draw.rect(surface, (200, 200, 200), self.rect, 2, border_radius=self.border_radius)
        
        text_surf = self.font.render(self.text, True, TEXT_COLOR)
        text_rect = text_surf.get_rect(center=self.rect.center)
        surface.blit(text_surf, text_rect)
        
    def check_hover(self, pos):
        self.is_hovered = self.rect.collidepoint(pos)
        return self.is_hovered
        
    def handle_event(self, event):
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            if self.is_hovered:
                return True
        return False

class Card:
    def __init__(self, card_id, image, back_image, x, y, size=100):
        self.card_id = card_id
        self.original_image = pygame.transform.scale(image, (size, size))
        self.original_back = pygame.transform.scale(back_image, (size, size))
        self.rect = pygame.Rect(x, y, size, size)
        
        self.is_face_up = False
        self.is_matched = False
        self.is_hovered = False
        
        # Animation
        self.is_animating = False
        self.anim_width = size
        self.target_face_up = False
        self.size = size
        
    def flip(self):
        if not self.is_matched and not self.is_animating:
            self.is_animating = True
            self.target_face_up = not self.is_face_up
            
    def update(self, dt):
        if self.is_animating:
            flip_speed = 300 * dt # pixels per second
            if self.target_face_up != self.is_face_up:
                self.anim_width -= flip_speed
                if self.anim_width <= 0:
                    self.anim_width = 0
                    self.is_face_up = self.target_face_up
            else:
                self.anim_width += flip_speed
                if self.anim_width >= self.size:
                    self.anim_width = self.size
                    self.is_animating = False

    def draw(self, surface):
        if self.anim_width > 0:
            current_image = self.original_image if self.is_face_up else self.original_back
            
            # Scale for animation
            if self.anim_width < self.size:
                scaled_image = pygame.transform.scale(current_image, (int(self.anim_width), self.size))
                offset_x = (self.size - self.anim_width) / 2
            else:
                scaled_image = current_image
                offset_x = 0
                
            surface.blit(scaled_image, (self.rect.x + offset_x, self.rect.y))
            
            if self.is_hovered and not self.is_face_up and not self.is_matched:
                s = pygame.Surface((self.size, self.size), pygame.SRCALPHA)
                s.fill((255, 255, 255, 30))
                surface.blit(s, self.rect)
            
            if self.is_matched:
                pygame.draw.rect(surface, (100, 255, 100), self.rect, 3, border_radius=10)

    def check_hover(self, pos):
        self.is_hovered = self.rect.collidepoint(pos)
        return self.is_hovered

class UIManager:
    def __init__(self, width, height):
        self.width = width
        self.height = height
        self.font_large = pygame.font.SysFont('Arial', 64, bold=True)
        self.font_medium = pygame.font.SysFont('Arial', 32, bold=True)
        self.font_small = pygame.font.SysFont('Arial', 24)
        
    def draw_hud(self, surface, level_name, score, moves, time_left, attempts, matches, best_score):
        # Top Panel
        panel_rect = pygame.Rect(0, 0, self.width, 60)
        pygame.draw.rect(surface, PANEL_COLOR, panel_rect)
        pygame.draw.line(surface, (100, 150, 255), (0, 60), (self.width, 60), 2)
        
        # Difficulty
        diff_surf = self.font_medium.render(f"Level: {level_name}", True, (255, 200, 100))
        surface.blit(diff_surf, (20, 15))
        
        # Time
        color = (255, 100, 100) if time_left < 10 else TEXT_COLOR
        time_surf = self.font_medium.render(f"Time: {int(time_left)}s", True, color)
        surface.blit(time_surf, (self.width // 2 - 100, 15))
        
        # Moves & Score
        stats_surf = self.font_small.render(f"Moves: {moves} | Matches: {matches}", True, TEXT_COLOR)
        surface.blit(stats_surf, (self.width - 300, 18))
        
        # Best Score
        best_surf = self.font_small.render(f"Best Score: {best_score:.2f}", True, (100, 255, 100))
        surface.blit(best_surf, (self.width - 300, 42))

    def draw_start_screen(self, surface, start_btn):
        surface.fill(BG_COLOR)
        title = self.font_large.render("AI Adaptive Memory", True, (100, 150, 255))
        title_rect = title.get_rect(center=(self.width // 2, self.height // 2 - 100))
        surface.blit(title, title_rect)
        
        sub = self.font_medium.render("Find pairs. AI adapts to your performance.", True, TEXT_COLOR)
        sub_rect = sub.get_rect(center=(self.width // 2, self.height // 2 - 30))
        surface.blit(sub, sub_rect)
        
        start_btn.draw(surface)

    def draw_game_over(self, surface, is_win, score, restart_btn):
        s = pygame.Surface((self.width, self.height), pygame.SRCALPHA)
        s.fill((0, 0, 0, 180))
        surface.blit(s, (0, 0))
        
        text = "Level Complete!" if is_win else "Time's Up!"
        color = (100, 255, 100) if is_win else (255, 100, 100)
        
        title = self.font_large.render(text, True, color)
        title_rect = title.get_rect(center=(self.width // 2, self.height // 2 - 100))
        surface.blit(title, title_rect)
        
        score_surf = self.font_medium.render(f"Performance Score: {score:.2f}", True, TEXT_COLOR)
        score_rect = score_surf.get_rect(center=(self.width // 2, self.height // 2 - 20))
        surface.blit(score_surf, score_rect)
        
        restart_btn.draw(surface)
