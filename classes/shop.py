import pygame

SHOP_X = 650
SHOP_Y = 100
SHOP_WIDTH = 330
SHOP_HEIGHT = 450
UPGRADE_SPACING = 110

class Shop:
    def __init__(self, screen, upgrades):
        self.screen = screen
        self.upgrades = upgrades


        self.shop_rect = pygame.Rect(SHOP_X, SHOP_Y, 310, 450)

        self.update_upgrade_positions()


    def get_visible_upgrades(self):
        return [
            u for u in self.upgrades
            if not u.maxed and all(req.maxed for req in u.requires)
        ]

    def update_upgrade_positions(self):
        for i, upgrade in enumerate(self.get_visible_upgrades()):
            upgrade.rect.topleft = (SHOP_X, SHOP_Y + i * UPGRADE_SPACING)


    def handle_event(self, event, points):
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            if self.shop_rect.collidepoint(event.pos):
                for upgrade in self.get_visible_upgrades():
                    if upgrade.rect.collidepoint(event.pos):
                        points = upgrade.purchase(points)
                        self.update_upgrade_positions()
                        break

        return points


    def draw_shop(self, points):
        self.screen.set_clip(self.shop_rect)
        for upgrade in self.get_visible_upgrades():
            upgrade.draw(self.screen, points, rect=upgrade.rect)
        self.screen.set_clip(None)

    def draw_tooltip(self, font):
        mouse_pos = pygame.mouse.get_pos()
        if not self.shop_rect.collidepoint(mouse_pos):
            return

        for upgrade in self.get_visible_upgrades():
            if upgrade.rect.collidepoint(mouse_pos):
                text = font.render(upgrade.description, False, "white")
                box = text.get_rect(topright=(mouse_pos[0] - 10, mouse_pos[1])).inflate(16, 10)
                box.topright = (mouse_pos[0] - 10, mouse_pos[1])
                box.clamp_ip(self.screen.get_rect())

                pygame.draw.rect(self.screen, (60, 30, 20), box, border_radius=6)
                self.screen.blit(text, text.get_rect(center=box.center))
                break
