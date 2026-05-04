import os
import pygame
import wave
import struct
import math

def ensure_dirs():
    os.makedirs('assets/images', exist_ok=True)
    os.makedirs('assets/sounds', exist_ok=True)

def generate_images():
    pygame.init()
    # Create card back
    back = pygame.Surface((100, 100))
    back.fill((30, 40, 60)) # Dark blueish background
    pygame.draw.rect(back, (100, 150, 255), (5, 5, 90, 90), 3, border_radius=10)
    # Draw a simple cross / AI brain pattern (placeholder)
    pygame.draw.circle(back, (100, 150, 255), (50, 50), 20, 3)
    pygame.draw.line(back, (100, 150, 255), (50, 10), (50, 90), 3)
    pygame.draw.line(back, (100, 150, 255), (10, 50), (90, 50), 3)
    pygame.image.save(back, 'assets/images/card_back.png')

    # Create card fronts (Medical/AI Themes using simple distinct shapes and colors)
    colors = [
        (255, 100, 100), (100, 255, 100), (100, 100, 255), (255, 255, 100),
        (255, 100, 255), (100, 255, 255), (255, 150, 50),  (150, 50, 255),
        (50, 255, 150),  (255, 50, 150),  (200, 200, 200), (150, 100, 50),
        (50, 100, 150),  (250, 100, 50),  (50, 250, 100),  (100, 50, 250),
        (200, 50, 50),   (50, 200, 50),   (50, 50, 200),   (200, 200, 50),
        (200, 50, 200),  (50, 200, 200),  (100, 0, 0),     (0, 100, 0),
        (0, 0, 100),     (100, 100, 0),   (100, 0, 100),   (0, 100, 100),
        (255, 255, 255), (128, 128, 128), (64, 64, 64),    (200, 150, 100)
    ]
    
    font = pygame.font.SysFont('Arial', 40, bold=True)
    
    for i in range(32): # Max 32 pairs for 8x8 grid
        front = pygame.Surface((100, 100))
        front.fill((240, 240, 245)) # Light background for faces
        color = colors[i]
        pygame.draw.rect(front, color, (5, 5, 90, 90), 5, border_radius=10)
        
        # We draw different shapes based on index and some text
        shape_type = i % 4
        if shape_type == 0:
            pygame.draw.circle(front, color, (50, 50), 25)
        elif shape_type == 1:
            pygame.draw.rect(front, color, (25, 25, 50, 50))
        elif shape_type == 2:
            pygame.draw.polygon(front, color, [(50, 20), (80, 80), (20, 80)])
        else:
            pygame.draw.polygon(front, color, [(50, 20), (80, 50), (50, 80), (20, 50)])
            
        text = font.render(str(i+1), True, (30, 30, 30))
        text_rect = text.get_rect(center=(50, 50))
        front.blit(text, text_rect)
        
        pygame.image.save(front, f'assets/images/card_{i}.png')

    pygame.quit()

def generate_sound(filename, freq, duration, volume=0.5):
    sample_rate = 44100
    n_samples = int(sample_rate * duration)
    with wave.open(filename, 'w') as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(sample_rate)
        for i in range(n_samples):
            # Simple sine wave, exponential decay
            env = math.exp(-3 * i / n_samples)
            t = float(i) / sample_rate
            value = int(volume * env * 32767.0 * math.sin(2.0 * math.pi * freq * t))
            data = struct.pack('<h', value)
            w.writeframesraw(data)

def generate_sounds():
    generate_sound('assets/sounds/flip.wav', 600, 0.1, 0.3)
    generate_sound('assets/sounds/match.wav', 1200, 0.3, 0.4)
    generate_sound('assets/sounds/game_over.wav', 300, 0.8, 0.5)

if __name__ == '__main__':
    ensure_dirs()
    generate_images()
    generate_sounds()
    print("Assets generated.")
