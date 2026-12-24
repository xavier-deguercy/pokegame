import pygame

from screen import Screen
from map import Map
from keylistener import KeyListener
from player import Player

class Game:
    def __init__(self):
        self.running = True
        self.screen = Screen()
        self.map = Map(self.screen)
        self.keylistener = KeyListener()
        # départ sur le chemin : colonne 8, ligne 10
        self.player = Player(8 * 16, 10 * 16, self.keylistener,
                             self.map.get_bounds(), self.map.collisions)
        self.map.add_player(self.player)

    def run(self):
        while self.running:
            self.handle_events()
            self.map.update()
            self.screen.update()
        pygame.quit()

    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
            elif event.type == pygame.KEYDOWN:
                self.keylistener.add_key(event.key)
            elif event.type == pygame.KEYUP:
                self.keylistener.remove_key(event.key)
            elif event.type == pygame.WINDOWFOCUSLOST:
                self.keylistener.clear()  # évite une touche "coincée"
