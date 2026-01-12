import pygame # Initialize the pygame library

from game import Game # Import the Game class from game module

pygame.init() # Set up the display


if __name__ == "__main__":
    game = Game()
    game.run()