import random
import pygame

SNEAK_SPEED = 60
CLICKS_NEEDED = 5

class Grinch:
    def __init__(self, target_x, y):
        self.target_x = target_x
        sheet = pygame.image.load("resources/grinch-walk-Sheet.png").convert_alpha()
        self.frames = [sheet.subsurface((i * 192, 0, 192, 192)) for i in range(4)]
        self.hit_image = pygame.image.load("resources/grinch-hit.png").convert_alpha()
        self.rect = pygame.Rect(0, 0, 84, 180)
        self.rect.centery = y
        self.reset()

    def reset(self):
        self.active = False
        self.timer = random.uniform(45, 90)

    def start(self):
        self.active = True
        self.health = CLICKS_NEEDED
        self.x = -self.rect.width
        self.rect.x = self.x
        self.anim_time = 0
        self.hit_time = 0

    def update(self, dt):
        """Returns True if he reaches the present."""
        if not self.active:
            self.timer -= dt
            if self.timer <= 0:
                self.start()
            return False

        self.anim_time += dt
        self.hit_time = max(0, self.hit_time - dt)
        self.x += SNEAK_SPEED * dt
        self.rect.x = round(self.x)

        if self.rect.right >= self.target_x:
            self.reset()
            return True
        return False

    def hit(self):
        self.hit_time = 0.15
        self.health -= 1
        if self.health <= 0:
            self.reset()
            return True
        return False

    def draw(self, screen):
        if not self.active:
            return
        if self.hit_time > 0:
            image = self.hit_image
        else:
            image = self.frames[int(self.anim_time / 0.15) % 4]

        # line the frame up with smaller hitbox
        screen.blit(image, (self.rect.x - 54, self.rect.y - 12))
