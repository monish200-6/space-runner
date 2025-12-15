import pygame
import random
import os
from player import Player
from enemy import Enemy
from bullet import Bullet
from powerup import PowerUp

# ------------------ INIT ------------------
pygame.mixer.pre_init(44100, -16, 2, 512)
pygame.init()
pygame.mixer.init()

WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Space Runner")

clock = pygame.time.Clock()

# ------------------ PATHS ------------------
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

background = pygame.image.load(os.path.join(BASE_DIR, "assets", "background.jpg"))
background = pygame.transform.scale(background, (WIDTH, HEIGHT))

# ------------------ SOUNDS (optional) ------------------
# If sound file fails, comment these 3 lines
try:
    shoot_sound = pygame.mixer.Sound(os.path.join(BASE_DIR, "sounds", "shoot.wav"))
    explosion_sound = pygame.mixer.Sound(os.path.join(BASE_DIR, "sounds", "explosion.wav"))
except:
    shoot_sound = None
    explosion_sound = None

# ------------------ OBJECTS ------------------
player = Player(WIDTH // 2, HEIGHT - 20)
enemies = []
bullets = []
powerups = []

score = 0
font = pygame.font.SysFont(None, 36)

running = True
game_over = False

# ================== GAME LOOP ==================
while running:
    clock.tick(60)

    # -------- EVENTS --------
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                if player.multi_shot:
                    bullets.append(Bullet(player.rect.centerx - 15, player.rect.top))
                    bullets.append(Bullet(player.rect.centerx, player.rect.top))
                    bullets.append(Bullet(player.rect.centerx + 15, player.rect.top))
                else:
                    bullets.append(Bullet(player.rect.centerx, player.rect.top))

                if shoot_sound:
                    shoot_sound.play()

    # -------- LOGIC --------
    keys = pygame.key.get_pressed()
    player.move(keys)

    if random.randint(1, 50) == 1:
        enemies.append(Enemy(random.randint(0, WIDTH - 40), 0))

    for enemy in enemies[:]:
        enemy.move()

        if enemy.rect.bottom >= HEIGHT or enemy.rect.colliderect(player.rect):
            game_over = True
            running = False

    for bullet in bullets[:]:
        bullet.move()
        if bullet.rect.bottom < 0:
            bullets.remove(bullet)

    for enemy in enemies[:]:
        for bullet in bullets[:]:
            if enemy.rect.colliderect(bullet.rect):
                enemies.remove(enemy)
                bullets.remove(bullet)
                score += 10
                if explosion_sound:
                    explosion_sound.play()

    # -------- DRAW --------
    screen.blit(background, (0, 0))

    player.draw(screen)

    for enemy in enemies:
        enemy.draw(screen)

    for bullet in bullets:
        bullet.draw(screen)

    score_text = font.render(f"Score: {score}", True, (255, 255, 255))
    screen.blit(score_text, (10, 10))

    pygame.display.flip()

# ================== GAME OVER SCREEN ==================
if game_over:
    screen.blit(background, (0, 0))
    font_big = pygame.font.SysFont(None, 72)
    text = font_big.render("GAME OVER", True, (255, 0, 0))
    screen.blit(text, (250, 260))
    pygame.display.flip()
    pygame.time.delay(3000)

pygame.quit()
