import pygame
import sys
from player import MusicPlayer

pygame.init()

WIDTH, HEIGHT = 600, 300
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Music Player")

font = pygame.font.SysFont(None, 40)

tracks = [
    "music/track3.mp3",
    "music/track02.mp3"
]

player = MusicPlayer(tracks)

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_p:
                player.play()
            elif event.key == pygame.K_s:
                player.stop()
            elif event.key == pygame.K_n:
                player.next()
            elif event.key == pygame.K_b:
                player.prev()
            elif event.key == pygame.K_q:
                pygame.quit()
                sys.exit()

    screen.fill((0, 0, 0))

    text = font.render(f"Track: {player.tracks[player.index]}", True, (255, 255, 255))
    screen.blit(text, (50, 120))

    pygame.display.flip()