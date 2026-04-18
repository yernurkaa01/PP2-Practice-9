import pygame

class Ball:
    def __init__(self, x, y, r, w, h):
        self.x = x
        self.y = y
        self.r = r
        self.step = 20
        self.w = w
        self.h = h

    def move(self, keys):
        if keys[pygame.K_LEFT]:
            if self.x - self.step - self.r >= 0:
                self.x -= self.step

        if keys[pygame.K_RIGHT]:
            if self.x + self.step + self.r <= self.w:
                self.x += self.step

        if keys[pygame.K_UP]:
            if self.y - self.step - self.r >= 0:
                self.y -= self.step

        if keys[pygame.K_DOWN]:
            if self.y + self.step + self.r <= self.h:
                self.y += self.step

    def draw(self, screen):
        pygame.draw.circle(screen, (255, 0, 0), (self.x, self.y), self.r)