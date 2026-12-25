import pygame
from game import Game

pygame.init()

game = Game()

while game.running:
    dt = game.clock.tick(60) / 1000

    game.handle_events()
    game.update(dt)
    game.draw()

pygame.quit()
