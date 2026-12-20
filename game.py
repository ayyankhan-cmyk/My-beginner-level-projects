import pygame
import random

pygame.init()

# Screen
WIDTH = 500
HEIGHT = 700

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Mobile Dodge Game")

# Colors
BLACK = (0, 0, 0)
GREEN = (0, 255, 0)
RED = (255, 0, 0)
WHITE = (255, 255, 255)

# Player
player = pygame.Rect(220, 600, 80, 80)

# Enemy
enemy = pygame.Rect(random.randint(0, 420), 0, 80, 80)

enemy_speed = 7

score = 0

font = pygame.font.SysFont(None, 40)

clock = pygame.time.Clock()

running = True

while running:

    clock.tick(60)

    screen.fill(BLACK)

    # Events
    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        # Touch / mouse movement
        if event.type == pygame.MOUSEMOTION:
            player.x = event.pos[0]

    # Keep player inside screen
    if player.x < 0:
        player.x = 0

    if player.x > WIDTH - player.width:
        player.x = WIDTH - player.width

    # Enemy falling
    enemy.y += enemy_speed

    # Reset enemy
    if enemy.y > HEIGHT:
        enemy.y = 0
        enemy.x = random.randint(0, 420)
        score += 1

    # Collision
    if player.colliderect(enemy):
        print("GAME OVER")
        running = False

    # Draw objects
    pygame.draw.rect(screen, GREEN, player)
    pygame.draw.rect(screen, RED, enemy)

    # Score
    text = font.render("Score: " + str(score), True, WHITE)
    screen.blit(text, (10, 10))

    pygame.display.update()

pygame.quit()