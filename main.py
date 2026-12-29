import pygame
from game import Game
import os
import sys

if getattr(sys, "frozen", False):
    os.chdir(sys._MEIPASS)

pygame.init()

game = Game()

while game.running:
    dt = game.clock.tick(60) / 1000

    game.handle_events()
    game.update(dt)
    game.draw()

pygame.quit()
