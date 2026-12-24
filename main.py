import pygame
import random

pygame.init()

WIDTH = 800
HEIGHT = 600

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Christmas Clicker")

# Colours
RED = (255, 0, 0)
BLUE = (0, 0, 255)
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)

# Variables
points = 0

# Fonts
font = pygame.font.SysFont("Arial", 30)
button_font = pygame.font.SysFont("Arial", 25)

# Buttons
button = pygame.Rect(300, 200, 200, 60)


running = True

while running:
    screen.fill(BLACK)

    # Handle events
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.MOUSEBUTTONDOWN:
            if button.collidepoint(event.pos):
                points += 1

    # Draw score
    pygame.draw.rect(screen, BLUE, (0, 0, WIDTH, 80)) # Background
    score_text = font.render(f"Total: {points}", True, RED)
    screen.blit(score_text, (20, 20))

    # Draw main button
    pygame.draw.rect(screen, BLUE, button) # Background
    score_text = font.render(f"Total: {points}", True, WHITE)
    button_text = button_font.render("Click me", True, WHITE)
    text_rect = button_text.get_rect(center=button.center)
    screen.blit(button_text, text_rect)

    # Update display
    pygame.display.flip()

pygame.quit()

