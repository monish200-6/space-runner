import pygame

class Bullet:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.speed = 7
        self.rect = pygame.Rect(self.x, self.y, 5, 10)

    def move(self):
        self.y -= self.speed
        self.rect.topleft = (self.x, self.y)

    def draw(self, screen):
        pygame.draw.rect(screen, (255, 255, 0), self.rect)
