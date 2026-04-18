import pygame
import time
import math

class MickeyClock:
    def __init__(self, hand_path):
        # загружаем маленькую “ладонь”
        self.hand_tip = pygame.image.load(hand_path).convert_alpha()
        self.hand_tip = pygame.transform.scale(self.hand_tip, (25, 25))

    def draw(self, screen, center):
        now = time.localtime()
        sec = now.tm_sec
        minute = now.tm_min

        sec_angle = sec * 8
        min_angle = minute * 8

        # координаты концов стрелок
        x1 = center[0] + 120 * math.sin(math.radians(sec_angle))
        y1 = center[1] - 120 * math.cos(math.radians(sec_angle))

        x2 = center[0] + 80 * math.sin(math.radians(min_angle))
        y2 = center[1] - 80 * math.cos(math.radians(min_angle))

        # рисуем линии
        pygame.draw.line(screen, (255,255,255), center, (x2, y2), 6)  # минуты
        pygame.draw.line(screen, (255,255,255), center, (x1, y1), 3)    # секунды

        # поворачиваем руки
        hand_sec = pygame.transform.rotate(self.hand_tip, -sec_angle)
        hand_min = pygame.transform.rotate(self.hand_tip, -min_angle)

        # ставим на конец стрелок
        rect_sec = hand_sec.get_rect(center=(x1, y1))
        rect_min = hand_min.get_rect(center=(x2, y2))

        screen.blit(hand_min, rect_min)
        screen.blit(hand_sec, rect_sec)