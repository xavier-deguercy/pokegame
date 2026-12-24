import pygame

from entity import Entity
from keylistener import KeyListener


# Player : l'entité pilotée au clavier (ZQSD ou flèches)
class Player(Entity):
    CONTROLS = {
        pygame.K_z: "up", pygame.K_UP: "up",
        pygame.K_s: "down", pygame.K_DOWN: "down",
        pygame.K_q: "left", pygame.K_LEFT: "left",
        pygame.K_d: "right", pygame.K_RIGHT: "right",
    }

    def __init__(self, x: int, y: int, keylistener: KeyListener, bounds: pygame.Rect,
                 collisions: list[pygame.Rect]):
        super().__init__(x, y, "hero_01_red_m_walk.png")
        self.keylistener = keylistener
        self.bounds = bounds  # limites de la carte
        self.collisions = collisions  # cases bloquées

    def update(self):
        if not self.moving:
            # la dernière touche pressée l'emporte
            for key in reversed(self.keylistener.keys):
                if key in self.CONTROLS:
                    self.start_step(self.CONTROLS[key], self.bounds, self.collisions)
                    break
        super().update()
