import pygame
import math
import datetime

class Clock:
    def __init__(self, center_x, center_y):
        self.center_x = center_x
        self.center_y = center_y
        self.hand_length = 150  # длина стрелки

    def get_time(self):
        now = datetime.datetime.now()
        return now.minute, now.second

    def get_angle(self, value, max_value):
        # 0 = вверх, по часовой стрелке
        return (value / max_value) * 360

    def draw_hand(self, screen, angle, color, width):
        # Переводим угол в радианы (0 = вверх)
        rad = math.radians(angle - 90)
        end_x = self.center_x + self.hand_length * math.cos(rad)
        end_y = self.center_y + self.hand_length * math.sin(rad)
        pygame.draw.line(screen, color, 
                        (self.center_x, self.center_y),
                        (int(end_x), int(end_y)), width)

    def draw_glove(self, screen, angle, color):
        # Рисуем перчатку Микки на конце стрелки
        rad = math.radians(angle - 90)
        end_x = self.center_x + self.hand_length * math.cos(rad)
        end_y = self.center_y + self.hand_length * math.sin(rad)

        # Белая перчатка (круг)
        pygame.draw.circle(screen, (255, 255, 255), 
                          (int(end_x), int(end_y)), 25)
        # Контур перчатки
        pygame.draw.circle(screen, (0, 0, 0), 
                          (int(end_x), int(end_y)), 25, 2)
        # Пальцы (маленькие круги)
        for i in range(3):
            finger_angle = rad + math.radians(-30 + i * 30)
            fx = end_x + 20 * math.cos(finger_angle)
            fy = end_y + 20 * math.sin(finger_angle)
            pygame.draw.circle(screen, (255, 255, 255),
                             (int(fx), int(fy)), 10)
            pygame.draw.circle(screen, (0, 0, 0),
                             (int(fx), int(fy)), 10, 2)