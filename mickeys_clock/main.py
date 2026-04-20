import pygame
import datetime
from clock import Clock

# Настройки
WIDTH = 600
HEIGHT = 700
BLACK = (0, 0, 0)
YELLOW = (255, 220, 0)
RED = (220, 0, 0)
BLUE = (0, 0, 220)

def main():
    pygame.init()
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("Mickey's Clock")

    # Загружаем картинку Микки
    mickey_img = pygame.image.load("images/mickey_face.png").convert_alpha()
    mickey_img = pygame.transform.scale(mickey_img, (480, 480))

    # Убираем серый фон — заменяем клетку на жёлтый
    for x in range(mickey_img.get_width()):
        for y in range(mickey_img.get_height()):
            r, g, b, a = mickey_img.get_at((x, y))
            if a < 50:  # прозрачные пиксели → жёлтый
                mickey_img.set_at((x, y), (255, 220, 0, 255))

    # Центр — на носу Микки
    face_x = WIDTH // 2
    face_y = 400

    clock_obj = Clock(face_x, face_y)
    clock_obj.hand_length = 110

    pygame_clock = pygame.time.Clock()
    font = pygame.font.SysFont(None, 60)
    small_font = pygame.font.SysFont(None, 30)

    running = True
    while running:
        pygame_clock.tick(60)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        minutes, seconds = clock_obj.get_time()
        min_angle = clock_obj.get_angle(minutes, 60)
        sec_angle = clock_obj.get_angle(seconds, 60)

        # Фон
        screen.fill(YELLOW)

        # Картинка Микки
        img_x = WIDTH // 2 - mickey_img.get_width() // 2
        img_y = 80
        screen.blit(mickey_img, (img_x, img_y))

        # Стрелки
        clock_obj.draw_hand(screen, sec_angle, RED, 4)
        clock_obj.draw_glove(screen, sec_angle, RED)
        clock_obj.draw_hand(screen, min_angle, BLUE, 6)
        clock_obj.draw_glove(screen, min_angle, BLUE)

        # Центральная точка
        pygame.draw.circle(screen, BLACK, (face_x, face_y), 10)

        # Время внизу
        now = datetime.datetime.now()
        time_str = now.strftime("%H:%M:%S")
        time_text = font.render(time_str, True, BLACK)
        screen.blit(time_text, (WIDTH // 2 - time_text.get_width() // 2, 630))

        # Подписи
        min_label = small_font.render("Min - right hand (blue)", True, BLUE)
        sec_label = small_font.render("Sec - left hand (red)", True, RED)
        screen.blit(min_label, (10, 10))
        screen.blit(sec_label, (10, 35))

        pygame.display.flip()

    pygame.quit()

if __name__ == "__main__":
    main()