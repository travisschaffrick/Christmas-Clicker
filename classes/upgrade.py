import pygame

class Upgrade:
    def __init__(self, name, description, cost, effect, x, y,
                 active_image, inactive_image, font):
        self.name = name
        self.description = description
        self.cost = cost
        self.effect = effect
        self.rect = pygame.Rect(x, y, 300, 100)
        self.active_image = pygame.transform.scale(active_image, self.rect.size)
        self.inactive_image = pygame.transform.scale(inactive_image, self.rect.size)
        self.font = font
        self.scale = 1

    def purchase(self, points):
        if points >= self.cost:
            points -= self.cost
            self.effect()
            self.cost = int(self.cost * 1.5)

        return points

    def draw(self, screen, points, target_scale=1):
        affordable = points >= self.cost

        image = self.active_image if affordable else self.inactive_image
        colour = "white" if affordable else "grey"

        self.scale += (target_scale - self.scale) * 0.4
        scaled_button = pygame.transform.rotozoom(image, 0, self.scale)
        button_rect = scaled_button.get_rect(center=self.rect.center)
        screen.blit(scaled_button, button_rect)

        # Name
        name = self.font.render(self.name, True, colour)
        screen.blit(name, (button_rect.x + 30, button_rect.y + 20))

        # Cost
        cost = self.font.render(f"{self.cost} presents", True, colour)
        screen.blit(cost, (button_rect.x + 30, button_rect.y + 50))


