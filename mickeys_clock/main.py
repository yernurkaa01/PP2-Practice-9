import pygame
import sys
from clock import MickeyClock

pygame.init()

WIDTH, HEIGHT = 500, 500
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Mickey Clock")

clock = pygame.time.Clock()

bg = pygame.image.load("images/mickey.png")
bg = pygame.transform.scale(bg, (WIDTH, HEIGHT))

mickey = MickeyClock("images/mickey_hand.png")

CENTER = (WIDTH // 2, HEIGHT // 2)

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    rect = bg.get_rect(center=CENTER)
    screen.blit(bg, rect)

    mickey.draw(screen, CENTER)

    pygame.display.flip()
    clock.tick(1)