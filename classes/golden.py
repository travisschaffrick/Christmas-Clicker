import random
import pygame

class GoldenPresent:
    def __init__(self):
        image = pygame.image.load("resources/golden-present.png").convert_alpha()
        self.image = pygame.transform.scale(image, (100, 100))
        self.rect = self.image.get_rect()

        self.claimed = 0
        self.total = 0

        self.reset()

    def reset(self):
        self.active = False
        self.timer = random.uniform(30, 60) # seconds until it appears

    def update(self, dt):
        self.timer -= dt
        if self.timer > 0:
            return
        if self.active:
            self.reset() # missed it
        else:
            self.total += 1
            self.active = True
            self.timer = 6 # seconds it stays
            self.rect.topleft = (random.randint(40, 540), random.randint(160, 180))

    def draw(self, screen):
        if self.active:
            screen.blit(self.image, self.rect)
