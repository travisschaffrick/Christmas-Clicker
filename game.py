from classes.upgrade import Upgrade
from classes.floating_text import FloatingText
import random
import pygame

WIDTH = 1000
HEIGHT = int(WIDTH / 16 * 9)
AUTO_CLICK_RATE = 1000 #ms

class Game:
    def __init__(self):
        pygame.init()

        self.points = 0
        self.clicking_power = 1
        self.auto_clickers = 0

        self.floating_texts = []
        self.upgrades = []

        self.running = True

        self.initialze_assets()
        self.initialze_upgrades()

    def initialze_assets(self):
        self.last_auto_click = pygame.time.get_ticks()
        self.screen = pygame.display.set_mode((WIDTH, HEIGHT))
        pygame.display.set_caption("Christmas Clicker")
        self.clock = pygame.time.Clock()

        # Fonts
        self.font = pygame.font.SysFont("Arial", 30)
        self.button_font = pygame.font.SysFont("Arial", 25)
        self.floating_font = pygame.font.SysFont("Arial", 15)

        # Sprites
        self.background = pygame.image.load("resources/background.png").convert()
        background_width = self.background.get_width()
        self.present = pygame.image.load("resources/present.png").convert_alpha()

        # Resize if necessary
        self.background = pygame.transform.scale_by(self.background, WIDTH/background_width)
        self.present = pygame.transform.scale(self.present, (200, 200))

        # Buttons
        self.active_button = pygame.image.load(
            "resources/button.png"
        ).convert_alpha()
        self.inactive_button = pygame.image.load(
            "resources/button-inactive.png"
        ).convert_alpha()

        self.present_button = self.present.get_rect(center=(450, 380))

    # Upgrades
    def increase_clicking_power(self):
        self.clicking_power += 1

    def increase_auto_clickers(self):
        self.auto_clickers += 1

    def initialze_upgrades(self):
        self.upgrades = [
            Upgrade(
                "Dollar Store Gloves",
                "More presents per click",
                40,
                self.increase_clicking_power,
                650,
                100,
                self.active_button,
                self.inactive_button,
                self.button_font
            ),
            Upgrade(
                "Elderly Elf",
                "Automatically make presents",
                50,
                self.increase_auto_clickers,
                650,
                210,
                self.active_button,
                self.inactive_button,
                self.button_font

            )
        ]

    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.points = False

            if event.type == pygame.MOUSEBUTTONDOWN:
                if self.present_button.collidepoint(event.pos):
                    self.points += self.clicking_power
                    self.floating_texts.append(
                        FloatingText(*event.pos, f"+{self.clicking_power}", self.floating_font)
                    )

                for upgrade in self.upgrades:
                    if upgrade.rect.collidepoint(event.pos):
                        self.points = upgrade.purchase(self.points)


    def update(self, dt):
        # Autoclickers
        current_time = pygame.time.get_ticks()
        if self.auto_clickers > 0:
            if current_time - self.last_auto_click >= AUTO_CLICK_RATE:
                self.points += self.auto_clickers
                self.last_auto_click = current_time

        # Floating numbers
        for text in self.floating_texts:
            text.update(dt)

        self.floating_texts = [text for text in self.floating_texts if text.alive]


    def draw(self):
        mouse_pos = pygame.mouse.get_pos()

        self.screen.blit(self.background, (0,0))

        # Draw score
        score_text = self.font.render(f"Total: {self.points}", True, "red")
        clicking_power_text = self.font.render(f"Presents per click: {self.clicking_power}", True, "red")
        auto_clickers_text = self.font.render(f"Autoclickers: {self.auto_clickers}", True, "red")
        self.screen.blit(score_text, (20, 20))
        self.screen.blit(clicking_power_text, (300, 5))
        self.screen.blit(auto_clickers_text, (300, 45))

        # Draw main present button
        hovering_present = self.present_button.collidepoint(mouse_pos)
        pressed_present = pygame.mouse.get_pressed()[0] and hovering_present

        present_scale = 0.95 if pressed_present else 1.05 if hovering_present else 1

        scaled_present = pygame.transform.rotozoom(self.present, 0, present_scale)
        present_rect = scaled_present.get_rect(center=self.present_button.center)

        self.screen.blit(scaled_present, present_rect)

        # Draw floating numbers
        for text in self.floating_texts:
            text.draw(self.screen)

        # Draw upgrades
        for upgrade in self.upgrades:
            is_hovering = upgrade.rect.collidepoint(mouse_pos)
            scale = 1.05 if is_hovering else 1

            upgrade.draw(self.screen, self.points, scale)

        # Update display
        pygame.display.flip()
