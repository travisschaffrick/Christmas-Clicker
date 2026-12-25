import pygame

class FloatingText:
    def __init__(self, x, y, text, font):
        self.x = x
        self.y = y
        self.text = text
        self.lifetime = 1000
        self.start_time = pygame.time.get_ticks()
        self.font = font

    def update(self, dt):
        self.y -= 50 * dt
        self.lifetime -= dt * 1000

    def draw(self, screen):
        alpha = max(0, int(255 * self.lifetime / 1000))

        surface = self.font.render(self.text, True, "white")
        surface.set_alpha(alpha)

        rect = surface.get_rect(center=(self.x, self.y))
        screen.blit(surface, rect)

    @property
    def alive(self):
        return self.lifetime > 0
