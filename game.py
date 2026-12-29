from classes.upgrade import Upgrade
from classes.floating_text import FloatingText
from classes.shop import Shop
from classes.grinch import Grinch
from classes.snow import Snow
from classes.golden import GoldenPresent
from classes.format import format_number

from functools import partial
import random
import pygame

WIDTH = 1000
HEIGHT = int(WIDTH / 16 * 9)
AUTO_CLICK_RATE = 1000 #ms

class Game:
    def __init__(self):
        pygame.init()

        self.started = False

        self.points = 0
        self.total_points = 0
        self.total_stolen = 0
        self.clicking_power = 1
        self.auto_clickers = 0

        self.floating_texts = []
        self.upgrades = []

        self.running = True

        self.initialze_assets()
        self.initialze_upgrades()

        self.shop = Shop(self.screen, self.upgrades)

        self.game_over_time = None

        self.grinch = Grinch(self.present_button.left, self.present_button.centery)
        self.grinches = 0
        self.grinches_killed = 0

        self.snow = Snow(WIDTH, HEIGHT)
        self.music_on = True
        self.golden = GoldenPresent()

        self.multiplier = 1
        self.space_to_click = False

    def increase_multiplier(self, amount):
        self.multiplier *= amount

    def initialze_assets(self):
        self.last_auto_click = pygame.time.get_ticks()
        self.screen = pygame.display.set_mode((WIDTH, HEIGHT))
        pygame.display.set_caption("Christmas Clicker")
        self.clock = pygame.time.Clock()

        # Fonts
        self.big_font = pygame.font.Font("resources/PixelifySans-Regular.ttf", 50)
        self.font = pygame.font.Font("resources/PixelifySans-Regular.ttf", 30)
        self.button_font = pygame.font.Font("resources/PixelifySans-Regular.ttf", 25)
        self.floating_font = pygame.font.Font("resources/PixelifySans-Regular.ttf", 20)

        # Sprites
        self.background = pygame.image.load("resources/background.png").convert()
        background_width = self.background.get_width()
        self.present = pygame.image.load("resources/present.png").convert_alpha()

        # Resize if necessary
        self.background = pygame.transform.scale_by(self.background, WIDTH/background_width)
        self.present = pygame.transform.scale(self.present, (200, 200))

        # Audio
        self.hit_sound = pygame.mixer.Sound("resources/hit.wav")
        pygame.mixer.music.load("resources/background.mp3")
        pygame.mixer.music.set_volume(0.2)
        pygame.mixer.music.play(-1)

        # Buttons
        self.red_active_button = pygame.image.load(
            "resources/button.png"
        ).convert_alpha()
        self.red_inactive_button = pygame.image.load(
            "resources/button-inactive.png"
        ).convert_alpha()
        self.green_active_button = pygame.image.load(
            "resources/mint-button.png"
        ).convert_alpha()
        self.green_inactive_button = pygame.image.load(
            "resources/mint-button-inactive.png"
        ).convert_alpha()
        self.blue_active_button = pygame.image.load(
            "resources/blue-button.png"
        ).convert_alpha()
        self.blue_inactive_button = pygame.image.load(
            "resources/blue-button-inactive.png"
        ).convert_alpha()
        self.purple_active_button = pygame.image.load(
            "resources/purple-button.png"
        ).convert_alpha()
        self.purple_inactive_button = pygame.image.load(
            "resources/purple-button-inactive.png"
        ).convert_alpha()

        self.present_button = self.present.get_rect(center=(450, 380))

        # App icon
        pygame.display.set_icon(pygame.image.load("resources/present.png"))

    # Upgrades
    def increase_clicking_power(self, amount):
        self.clicking_power += amount

    def increase_auto_clickers(self, amount):
        self.auto_clickers += amount

    def set_space_to_click(self):
        self.space_to_click = True

    def end_game(self):
        if self.game_over_time is None:  # don't restart the timer
            self.game_over_time = pygame.time.get_ticks()
            pygame.mixer.music.fadeout(3000)

    def draw_game_over(self):
        panel = pygame.Rect(0, 0, 700, 320)
        panel.center = self.screen.get_rect().center

        surface = pygame.Surface(panel.size, pygame.SRCALPHA)
        pygame.draw.rect(surface, (90, 45, 30, 240), surface.get_rect(), border_radius=12)
        self.screen.blit(surface, panel)
        pygame.draw.rect(self.screen, (230, 190, 100), panel, width=3, border_radius=12)

        seconds = (self.game_over_time - self.start_time) // 1000
        minutes, seconds = divmod(seconds, 60)

        if self.grinches_killed:
            title = ["Yay... you murdered the grinch", "in cold blood... great..."]
        else:
            title = ["Christmas is saved!", "The Grinch lives to steal again"]

        rows = [
            (35, title[0]),
            (70, title[1]),
            (120, f"Time: {minutes}:{seconds:02}"),
            (150, f"Presents earned: {self.total_points:,}"),
            (180, f"Presents stolen: {self.total_stolen:,}"),
            (210, f"Grinches stopped: {self.grinches_killed}/{self.grinches}"),
            (240, f"Golden presents: {self.golden.claimed}/{self.golden.total}"),
            (290, "Click to play again"),
        ]
        for y, line in rows:
            text = self.font.render(line, False, (255, 245, 220))
            self.screen.blit(text, text.get_rect(center=(panel.centerx, panel.y + y)))

    def initialze_upgrades(self):
        gloves = Upgrade(
            "Dollar Store Gloves", "Yeah these will do I guess (+2 per click)",
            40, partial(self.increase_clicking_power, 2),
            self.green_active_button, self.green_inactive_button,
            self.button_font, 1
        )
        elf = Upgrade(
            "Elderly Elf", "Came out of retirement for this (+1 per sec)",
            50, partial(self.increase_auto_clickers, 1),
            self.red_active_button, self.red_inactive_button,
            self.button_font, 3
        )
        reindeer = Upgrade(
            "Reindeer Helper", "They're just helping, not working. This isn't illegal. (+5 per sec)",
            300, partial(self.increase_auto_clickers, 5),
            self.red_active_button, self.red_inactive_button,
            self.button_font, 3,
            requires=[elf]
        )
        workshop = Upgrade(
            "Santa's Workshop", "Not OSHA approved (+15 per sec)",
            1000, partial(self.increase_auto_clickers, 15),
            self.red_active_button, self.red_inactive_button,
            self.button_font, 3,
            requires=[reindeer]
        )
        mittens = Upgrade(
            "Mitten", "One mitten?? (+10 per click)",
            1200, partial(self.increase_clicking_power, 10),
            self.green_active_button, self.green_inactive_button,
            self.button_font, 2,
            requires=[gloves]
        )
        gingerbread = Upgrade(
            "Gingerbread Men", "Slave labour? Buy once, work forever. (+35 per sec)",
            4_000, partial(self.increase_auto_clickers, 35),
            self.red_active_button, self.red_inactive_button,
            self.button_font, 3,
            requires=[workshop]
        )
        soot_remover = Upgrade(
            "Soot Remover", "For the working man. (+40 per click)",
            10_000, partial(self.increase_clicking_power, 40),
            self.green_active_button, self.green_inactive_button,
            self.button_font, 2,
            requires=[mittens]
        )
        conveyor = Upgrade(
            "Candy Cane Conveyor", "Not sure how these count as presents but whatever (+80 per sec)",
            10_000, partial(self.increase_auto_clickers, 80),
            self.red_active_button, self.red_inactive_button,
            self.button_font, 3,
            requires=[workshop]
        )
        magic = Upgrade(
            "Christmas Magic", "Now we're cooking... (+120 per click)",
            40_000, partial(self.increase_clicking_power, 120),
            self.green_active_button, self.green_inactive_button,
            self.button_font, 2,
            requires=[soot_remover]
        )
        double_handed = Upgrade(
            "Double Handed Wrapping", "Able to click with spacebar as well",
            75_000, self.set_space_to_click,
            self.purple_active_button, self.purple_inactive_button,
            self.floating_font, 1,
            requires=[magic]
        )
        sleigh = Upgrade(
            "Sleigh Express", "Free shipping, chimney fees apply (+250 per sec)",
            20_000, partial(self.increase_auto_clickers, 250),
            self.red_active_button, self.red_inactive_button,
            self.button_font, 3,
            requires=[conveyor]
        )
        drugs = Upgrade(
            "Steroids for Santa", "+1,000 per click. Do it",
            100_000, partial(self.increase_clicking_power, 1_000),
            self.green_active_button, self.green_inactive_button,
            self.button_font, 4, requires=[sleigh, magic]
        )
        delivery = Upgrade(
            "Global Delivery", "Reindeer, but everywhere (x10 everything)",
            100_000, partial(self.increase_multiplier, 10),
            self.blue_active_button, self.blue_inactive_button,
            self.button_font, 4, requires=[sleigh, magic], growth=10
        )
        save_christmas = Upgrade(
            "Save Christmas", "A present for every person on earth",
            8_000_000_000, self.end_game,
            self.blue_active_button, self.blue_inactive_button,
            self.button_font, 1,
            requires=[sleigh, magic]
        )

        self.upgrades = [
            gloves,
            elf,
            reindeer,
            workshop,
            mittens,
            gingerbread,
            soot_remover,
            conveyor,
            magic,
            double_handed,
            sleigh,
            drugs,
            delivery,
            save_christmas
        ]


    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False

            if event.type == pygame.KEYDOWN and event.key == pygame.K_m:
                self.music_on = not self.music_on
                if self.music_on:
                    pygame.mixer.music.unpause()
                else:
                    pygame.mixer.music.pause()

            if not self.started:
                if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                    self.started = True
                    self.start_time = pygame.time.get_ticks()
                continue

            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                # Restart
                if self.game_over_time is not None and \
                    pygame.time.get_ticks() - self.game_over_time > 2000:
                    self.__init__()  # quick full reset, back to the start screen
                    continue

                # Present clicking
                if self.present_button.collidepoint(event.pos):
                    gain = self.clicking_power * self.multiplier
                    self.points += gain
                    self.total_points += gain
                    self.floating_texts.append(
                        FloatingText(*event.pos, f"+{gain:,}", self.floating_font)
                    )

                # Golden presents
                if self.golden.active and self.golden.rect.collidepoint(event.pos):
                    bonus = max(100, self.auto_clickers * 15) * self.multiplier
                    self.points += bonus
                    self.total_points += bonus
                    self.floating_texts.append(
                        FloatingText(*event.pos, f"+{bonus}", self.font)
                    )
                    self.golden.claimed += 1
                    self.golden.reset()
                    continue

                # Grinchy activity ...
                if self.grinch.active and self.grinch.rect.collidepoint(event.pos):
                    self.hit_sound.play()
                    if self.grinch.hit():
                        bonus = (50 + self.auto_clickers * 20) * self.multiplier
                        self.points += bonus
                        self.total_points += bonus
                        self.floating_texts.append(
                            FloatingText(*event.pos, f"+{bonus}", self.font)
                        )
                        self.grinches_killed += 1
                    continue

            # Spacebar clicking
            if self.space_to_click and \
                (event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE):
                mouse_pos = pygame.mouse.get_pos()
                if self.present_button.collidepoint(mouse_pos):
                    gain = self.clicking_power * self.multiplier
                    self.points += gain
                    self.total_points += gain
                    self.floating_texts.append(
                        FloatingText(*mouse_pos, f"+{gain:,}", self.floating_font)
                    )

            self.points = self.shop.handle_event(event, self.points)

    def update(self, dt):
        if not self.started:
            self.snow.update(dt)
            return

        if self.game_over_time is not None:
            return
        # Autoclickers
        current_time = pygame.time.get_ticks()
        if self.auto_clickers > 0:
            if current_time - self.last_auto_click >= AUTO_CLICK_RATE:
                self.points += self.auto_clickers
                self.total_points += self.auto_clickers
                self.last_auto_click = current_time

        # Floating numbers
        for text in self.floating_texts:
            text.update(dt)

        self.floating_texts = [text for text in self.floating_texts if text.alive]

        # Grinch stuffs
        was_active = self.grinch.active
        reached_present = self.grinch.update(dt)

        if self.grinch.active and not was_active:
            self.floating_texts.append(
                FloatingText(300, 100, "He's coming!", self.big_font)
            )
            self.grinches += 1

        if reached_present:
            stolen = self.points // 10
            self.points -= stolen
            self.total_stolen += stolen
            self.floating_texts.append(
                FloatingText(*self.present_button.center, f"-{stolen}", self.font)
            )


        self.golden.update(dt)

        self.snow.update(dt)

    def draw_stats(self):
        panel = pygame.Rect(20, 20, 320, 170)

        # Semi-transparent wood background
        # TODO: Make art
        surface = pygame.Surface(panel.size, pygame.SRCALPHA)
        pygame.draw.rect(surface, (90, 45, 30, 220), surface.get_rect(), border_radius=12)
        self.screen.blit(surface, panel)
        pygame.draw.rect(self.screen, (230, 190, 100), panel, width=3, border_radius=12)

        total = self.font.render(f"{format_number(self.points)} presents", False, (255, 245, 220))
        self.screen.blit(total, total.get_rect(midtop=(panel.centerx, panel.y + 12)))

        pygame.draw.line(self.screen, (230, 190, 100),
                        (panel.x + 20, panel.y + 58), (panel.right - 20, panel.y + 58), 2)

        lines = [
            f"Per click: {self.clicking_power * self.multiplier:,}",
            f"Per second: {self.auto_clickers * self.multiplier:,}",
            f"After multiplier: {self.multiplier:,}" if self.multiplier != 1 else "",
        ]
        for i, line in enumerate(lines):
            text = self.button_font.render(line, False, (190, 230, 170))
            self.screen.blit(text, (panel.x + 20, panel.y + 66 + i * 28))

    def draw_start_screen(self):
        self.screen.blit(self.background, (0, 0))
        self.snow.draw(self.screen)
        lines = [
            (self.big_font, "Christmas Clicker"),
            (self.button_font, "Click the present. Watch out for the Grinch."),
            (self.button_font, "Click anywhere to start (M toggles music)")
        ]
        for i, (font, line) in enumerate(lines):
            text = font.render(line, True, (60, 30, 20))
            self.screen.blit(text, text.get_rect(center=(WIDTH // 2, 50 + i * 50)))
        pygame.display.flip()


    def draw(self):
        if not self.started:
            self.draw_start_screen()
            return
        mouse_pos = pygame.mouse.get_pos()

        self.screen.blit(self.background, (0,0))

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

        self.snow.draw(self.screen)

        self.golden.draw(self.screen)

        # Music label
        music_label = "M: music on" if self.music_on else "M: music off"
        music_hint = self.floating_font.render(music_label, True, (40, 60, 90))
        self.screen.blit(music_hint, (10, HEIGHT - 24))

        self.shop.draw_shop(self.points)
        self.shop.draw_tooltip(self.floating_font)

        self.draw_stats()

        self.grinch.draw(self.screen)

        if self.game_over_time is not None:
            self.draw_game_over()


        # Update display
        pygame.display.flip()
