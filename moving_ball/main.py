import pygame
from ball import Ball


WIDTH = 800
HEIGHT = 600
FPS = 60

# Цвета
WHITE = (255, 255, 255)
RED = (255, 0, 0)

def main():
    pygame.init()
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("Moving Ball")
    clock = pygame.time.Clock()

    
    ball = Ball(WIDTH // 2, HEIGHT // 2, 25, RED)

    running = True
    while running:
        clock.tick(FPS)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

            
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_UP:
                    ball.move(0, -ball.speed, WIDTH, HEIGHT)
                if event.key == pygame.K_DOWN:
                    ball.move(0, ball.speed, WIDTH, HEIGHT)
                if event.key == pygame.K_LEFT:
                    ball.move(-ball.speed, 0, WIDTH, HEIGHT)
                if event.key == pygame.K_RIGHT:
                    ball.move(ball.speed, 0, WIDTH, HEIGHT)

        
        screen.fill(WHITE)
        ball.draw(screen)
        pygame.display.flip()

    pygame.quit()

if __name__ == "__main__":
    main()