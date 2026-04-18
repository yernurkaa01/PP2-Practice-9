import pygame
import sys
from ball import Ball

pygame.init()

screen = pygame.display.set_mode((600, 400))
pygame.display.set_caption("Ball Game")

clock = pygame.time.Clock()

ball = Ball(300, 200, 25, 600, 400)

running = True

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    keys = pygame.key.get_pressed()
    ball.move(keys)

    screen.fill((255, 255, 255))
    ball.draw(screen)

    pygame.display.update()
    clock.tick(60)

pygame.quit()
sys.exit()