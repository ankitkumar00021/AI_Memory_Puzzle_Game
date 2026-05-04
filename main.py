import pygame
import sys
from utils import BG_COLOR, load_best_score, save_best_score, load_sound
from ui import UIManager, Button
from ai import AdaptiveAI
from game import GameSession

# Constants
WIDTH = 1024
HEIGHT = 768
FPS = 60

# States
START_SCREEN = 0
PLAYING = 1
GAME_OVER = 2

def main():
    pygame.init()
    pygame.mixer.init()
    
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("AI Adaptive Memory Puzzle Game")
    clock = pygame.time.Clock()
    
    # Initialize components
    ui = UIManager(WIDTH, HEIGHT)
    ai = AdaptiveAI()
    session = GameSession(WIDTH, HEIGHT)
    
    start_btn = Button(WIDTH // 2 - 100, HEIGHT // 2 + 50, 200, 60, "Start Game")
    restart_btn = Button(WIDTH // 2 - 100, HEIGHT // 2 + 50, 200, 60, "Next Level")
    
    snd_game_over = load_sound('game_over.wav')
    
    state = START_SCREEN
    best_score = load_best_score()
    last_perf_score = 0
    
    running = True
    while running:
        dt = clock.tick(FPS) / 1000.0
        mouse_pos = pygame.mouse.get_pos()
        
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
                
            if state == START_SCREEN:
                if start_btn.handle_event(event):
                    state = PLAYING
                    session.start_level(ai.get_current_level())
            
            elif state == PLAYING:
                if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                    session.handle_click(mouse_pos)
                elif event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_h:
                        session.hint()
            
            elif state == GAME_OVER:
                if restart_btn.handle_event(event):
                    state = PLAYING
                    session.start_level(ai.get_current_level())
        
        # Updates
        if state == START_SCREEN:
            start_btn.check_hover(mouse_pos)
            
        elif state == PLAYING:
            session.handle_hover(mouse_pos)
            session.update(dt)
            
            if session.is_game_over():
                state = GAME_OVER
                time_taken = ai.get_current_level()['target_time'] - max(0, session.time_left)
                
                # Calculate new AI score and update difficulty
                last_perf_score, level_changed = ai.update_difficulty(session.matches, session.attempts, time_taken)
                
                if save_best_score(last_perf_score):
                    best_score = last_perf_score
                    
                if snd_game_over:
                    snd_game_over.play()
                    
                if not session.is_win():
                    restart_btn.text = "Try Again"
                else:
                    restart_btn.text = "Next Level"
        
        elif state == GAME_OVER:
            restart_btn.check_hover(mouse_pos)
            
        # Drawing
        screen.fill(BG_COLOR)
        
        if state == START_SCREEN:
            ui.draw_start_screen(screen, start_btn)
            
        elif state == PLAYING:
            session.draw(screen)
            ui.draw_hud(screen, ai.get_current_level()['name'], 0, session.moves, session.time_left, session.attempts, session.matches, best_score)
            
        elif state == GAME_OVER:
            # Draw game behind
            session.draw(screen)
            ui.draw_hud(screen, ai.get_current_level()['name'], 0, session.moves, session.time_left, session.attempts, session.matches, best_score)
            ui.draw_game_over(screen, session.is_win(), last_perf_score, restart_btn)
            
        pygame.display.flip()

    pygame.quit()
    sys.exit()

if __name__ == "__main__":
    main()
