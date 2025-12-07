import pygame
import random

pygame.init()

WIDTH, HEIGHT = 600, 400
screen = pygame.display.set_mode((WIDTH, HEIGHT))
clock = pygame.time.Clock()

CHANGE_COLOR = pygame.USEREVENT + 1
pygame.time.set_timer(CHANGE_COLOR, 1000)

class Box(pygame.sprite.Sprite):
    def __init__(self, pos, color):
        super().__init__()
        self.image = pygame.Surface((80, 80))
        self.image.fill(color)
        self.rect = self.image.get_rect(center=pos)

    def change_color(self):
        new_color = tuple(random.randint(0, 255) for _ in range(3))
        self.image.fill(new_color)

s1 = Box((200, HEIGHT//2), (255, 0, 0))
s2 = Box((400, HEIGHT//2), (0, 0, 255))
sprites = pygame.sprite.Group(s1, s2)

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == CHANGE_COLOR:
            for s in sprites:
                s.change_color()

    screen.fill((30, 30, 30))
    sprites.draw(screen)

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
