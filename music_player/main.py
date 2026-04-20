import pygame
import os
from player import MusicPlayer


WIDTH = 600
HEIGHT = 400


WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GRAY = (200, 200, 200)
GREEN = (0, 200, 0)

def main():
    pygame.init()
    pygame.mixer.init()
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("Music Player")
    clock = pygame.time.Clock()
    font = pygame.font.SysFont(None, 36)
    small_font = pygame.font.SysFont(None, 28)

    
    music_folder = os.path.join(os.path.dirname(__file__), "music")
    player = MusicPlayer(music_folder)

    running = True
    while running:
        clock.tick(60)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_p:  # Play
                    player.play()
                if event.key == pygame.K_s:  # Stop
                    player.stop()
                if event.key == pygame.K_n:  # Next
                    player.next_track()
                if event.key == pygame.K_b:  # Previous
                    player.prev_track()
                if event.key == pygame.K_q:  # Quit
                    running = False

        
        screen.fill(WHITE)

        
        track_text = font.render(f"Track: {player.get_current_track()}", True, BLACK)
        screen.blit(track_text, (50, 150))

    
        status = "Playing" if player.is_playing else "Stopped"
        color = GREEN if player.is_playing else GRAY
        status_text = font.render(f"Status: {status}", True, color)
        screen.blit(status_text, (50, 200))

        
        controls = [
            "P - Play",
            "S - Stop", 
            "N - Next track",
            "B - Previous track",
            "Q - Quit"
        ]
        for i, text in enumerate(controls):
            ctrl_text = small_font.render(text, True, BLACK)
            screen.blit(ctrl_text, (50, 280 + i * 30))

        pygame.display.flip()

    pygame.quit()

if __name__ == "__main__":
    main()