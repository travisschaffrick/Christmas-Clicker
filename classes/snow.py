import random
import pygame

class Snow:
    def __init__(self, width, height, count=120):
        self.width = width
        self.height = height
        # each flake is [x, y, speed, size]
        self.flakes = [
            [random.uniform(0, width), random.uniform(0, height),
             random.uniform(20, 60), random.choice((4, 6, 8))]
            for _ in range(count)
        ]

    def update(self, dt):
        for flake in self.flakes:
            flake[1] += flake[2] * dt
            if flake[1] > self.height:
                flake[0] = random.uniform(0, self.width)
                flake[1] = -flake[3]

    def draw(self, screen):
        for x, y, _, size in self.flakes:
            pygame.draw.rect(screen, "white", (round(x), round(y), size, size))
