import pygame

class Player:
    def __init__(self, x, y):
        self.image = pygame.image.load("assets/ufo.png")
        self.image = pygame.transform.scale(self.image, (60, 40))
        self.rect = self.image.get_rect(midbottom=(x, y))
        self.speed = 5
        self.multi_shot = False  # power-up ability

    def move(self, keys):
        if keys[pygame.K_LEFT] and self.rect.left > 0:
            self.rect.x -= self.speed
        if keys[pygame.K_RIGHT] and self.rect.right < 800:
            self.rect.x += self.speed

    def draw(self, screen):
        screen.blit(self.image, self.rect)
