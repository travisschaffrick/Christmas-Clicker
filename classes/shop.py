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
        self.scrollbar_rect = pygame.Rect(self.shop_rect.right, SHOP_Y, 12, SHOP_HEIGHT)

        self.scroll_offset = 0
        self.scroll_speed = 30
        self.scrollbar_dragging = False
        self.drag_offset = 0

        self.update_upgrade_positions()


    def get_visible_upgrades(self):
        return [
            u for u in self.upgrades
            if not u.maxed and all(req.maxed for req in u.requires)
        ]

    def update_upgrade_positions(self):
        for i, upgrade in enumerate(self.get_visible_upgrades()):
            upgrade.rect.topleft = (SHOP_X, SHOP_Y + i * UPGRADE_SPACING)

    def get_max_scroll(self):
        content_height = len(self.get_visible_upgrades()) * UPGRADE_SPACING
        return max(0, content_height - self.shop_rect.height)

    def get_scrollbar_thumb(self):
        track = self.scrollbar_rect
        max_scroll = self.get_max_scroll()
        if max_scroll == 0:
            return track.copy()

        content_height = max_scroll + self.shop_rect.height
        height = max(30, track.height * self.shop_rect.height // content_height)
        y = track.y + (track.height - height) * self.scroll_offset // max_scroll
        return pygame.Rect(track.x, y, track.width, height)

    def update_scrollbar_position(self, mouse_y):
        track = self.scrollbar_rect
        travel = track.height - self.get_scrollbar_thumb().height
        if travel <= 0:
            return

        thumb_y = max(0, min(mouse_y - self.drag_offset - track.y, travel))
        self.scroll_offset = round(thumb_y / travel * self.get_max_scroll())

    def handle_event(self, event, points):
        if event.type == pygame.MOUSEWHEEL:
            if self.shop_rect.collidepoint(pygame.mouse.get_pos()):
                self.scroll_offset -= event.y * self.scroll_speed
                self.scroll_offset = max(0, min(self.scroll_offset, self.get_max_scroll()))


        elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            thumb = self.get_scrollbar_thumb()

            if thumb.collidepoint(event.pos):
                self.scrollbar_dragging = True
                self.drag_offset = event.pos[1] - thumb.y

            elif self.scrollbar_rect.collidepoint(event.pos):
                self.scrollbar_dragging = True
                self.drag_offset = thumb.height // 2
                self.update_scrollbar_position(event.pos[1])

            elif self.shop_rect.collidepoint(event.pos):
                for upgrade in self.get_visible_upgrades():
                    display_rect = upgrade.rect.move(0, -self.scroll_offset)

                    if display_rect.collidepoint(event.pos):
                        points = upgrade.purchase(points)
                        self.update_upgrade_positions()
                        self.scroll_offset = min(self.scroll_offset, self.get_max_scroll())
                        break

        elif event.type == pygame.MOUSEBUTTONUP and event.button == 1:
            self.scrollbar_dragging = False

        elif event.type == pygame.MOUSEMOTION and self.scrollbar_dragging:
            self.update_scrollbar_position(event.pos[1])

        return points


    def draw_shop(self, points):
        self.screen.set_clip(self.shop_rect)
        for upgrade in self.get_visible_upgrades():
            display_rect = upgrade.rect.move(0, -self.scroll_offset)
            upgrade.draw(self.screen, points, rect=display_rect)
        self.screen.set_clip(None)

        pygame.draw.rect(self.screen, "gray20", self.scrollbar_rect)
        pygame.draw.rect(self.screen, "gray80", self.get_scrollbar_thumb())

    def draw_tooltip(self, font):
        mouse_pos = pygame.mouse.get_pos()
        if not self.shop_rect.collidepoint(mouse_pos):
            return

        for upgrade in self.get_visible_upgrades():
            if upgrade.rect.move(0, -self.scroll_offset).collidepoint(mouse_pos):
                text = font.render(upgrade.description, False, "white")
                box = text.get_rect(topright=(mouse_pos[0] - 10, mouse_pos[1])).inflate(16, 10)
                box.topright = (mouse_pos[0] - 10, mouse_pos[1])
                box.clamp_ip(self.screen.get_rect())

                pygame.draw.rect(self.screen, (60, 30, 20), box, border_radius=6)
                self.screen.blit(text, text.get_rect(center=box.center))
                break
