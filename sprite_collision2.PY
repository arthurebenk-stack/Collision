import pygame
import random

pygame.init()

# Screen
screen = pygame.display.set_mode((510, 410))
pygame.display.set_caption("Catch the Enemy")

# Background
background = pygame.image.load("let's add sprite/ronaldo.jpg")
background = pygame.transform.scale(background, (510, 410))

# Colors
BLUE = (255, 0, 0)
RED = (0, 0, 255)
BLACK = (0 , 255, 0)

# Player & Enemy
player = pygame.Rect(50, 50, 30, 30)
enemy = pygame.Rect(random.randint(0, 460),
                    random.randint(0, 360), 40, 40)

# Font
font = pygame.font.SysFont(None, 60)

# Game variables
speed = 3
running = True
won = False

clock = pygame.time.Clock()

# Game loop
while running:

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Movement
    if not won:
        keys = pygame.key.get_pressed()

        if keys[pygame.K_RIGHT]:
            player.x += speed
        if keys[pygame.K_LEFT]:
            player.x -= speed
        if keys[pygame.K_UP]:
            player.y -= speed
        if keys[pygame.K_DOWN]:
            player.y += speed

        # Keep inside screen
        if player.x < 0:
            player.x = 0
        if player.x > 510 - 30:
            player.x = 510 - 30
        if player.y < 0:
            player.y = 0
        if player.y > 410 - 30:
            player.y = 410 - 30

        # Collision
        if player.colliderect(enemy):
            won = True

    # Draw
    screen.blit(background, (0, 0))
    pygame.draw.rect(screen, BLUE, player)
    pygame.draw.rect(screen, RED, enemy)

    # Win message
    if won:
        text = font.render("You win!! Congrats!", True, BLACK)
        screen.blit(text, (130, 160))

    pygame.display.update()
    clock.tick(60)

pygame.quit()