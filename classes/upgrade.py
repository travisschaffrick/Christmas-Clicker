import pygame

class Upgrade:
    def __init__(self, name, description, cost, effect,
                 active_image, inactive_image, font, max_level,
                 requires=(), growth=1.5):
        self.name = name
        self.description = description
        self.cost = cost
        self.effect = effect
        self.rect = pygame.Rect(0, 0, 300, 100)
        self.active_image = pygame.transform.scale(active_image, self.rect.size)
        self.inactive_image = pygame.transform.scale(inactive_image, self.rect.size)
        self.font = font
        self.scale = 1
        self.max_level = max_level
        self.level = 0
        self.requires = requires
        self.growth = growth
        self.purchase_sound = pygame.mixer.Sound("resources/purchase.wav")


    def purchase(self, points):
        if points >= self.cost:
            points -= self.cost
            self.effect()
            self.cost = int(self.cost * self.growth)
            self.level += 1
            self.purchase_sound.play()

        return points

    def draw(self, screen, points, target_scale=1, rect=None):
        rect = rect or self.rect
        affordable = points >= self.cost

        image = self.active_image if affordable else self.inactive_image
        colour = "white" if affordable else "grey"

        self.scale += (target_scale - self.scale) * 0.4
        scaled_button = pygame.transform.rotozoom(image, 0, self.scale)
        button_rect = scaled_button.get_rect(center=rect.center)
        screen.blit(scaled_button, button_rect)

        # Name
        name = self.font.render(self.name, True, colour)
        screen.blit(name, (button_rect.x + 30, button_rect.y + 20))

        # Cost
        price = f"{self.cost / 1e9:g}B" if self.cost >= 1e9 else f"{self.cost:,}"
        cost = self.font.render(f"{price} presents", True, colour)
        screen.blit(cost, (button_rect.x + 30, button_rect.y + 50))

    @property
    def maxed(self):
        return self.max_level is not None and self.level >= self.max_level


