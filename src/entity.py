from pathlib import Path

import pygame

from tool import Tool

SPRITES = Path(__file__).parent / "sprites"
TILE = 16  # taille d'une case de la carte, en pixels


# Entity : un personnage qui se déplace case par case sur la carte
class Entity(pygame.sprite.Sprite):
    # Ordre des lignes dans la planche de sprites
    DIRECTIONS = ("down", "left", "right", "up")
    VECTORS = {"down": (0, 1), "left": (-1, 0), "right": (1, 0), "up": (0, -1)}

    def __init__(self, x: int, y: int, spritesheet: str):
        """x, y : coin haut gauche de la case de départ, en pixels."""
        super().__init__()
        sheet = pygame.image.load(SPRITES / spritesheet).convert_alpha()
        self.frames = self.load_frames(sheet)

        self.hitbox = pygame.Rect(x, y, TILE, TILE)  # la case occupée
        self.direction = "down"
        self.speed = 1       # pixels par image
        self.remaining = 0   # pixels restant avant la case suivante
        self.foot = 0        # alterne pied gauche / pied droit

        self.image = self.frames["down"][0]
        self.rect = self.image.get_rect(midbottom=self.hitbox.midbottom)

    @staticmethod
    def load_frames(sheet: pygame.Surface) -> dict:
        """Découpe une planche de 4 colonnes (animation) x 4 lignes (directions)."""
        width, height = sheet.get_width() // 4, sheet.get_height() // 4
        return {
            direction: [Tool.split_image(sheet, col * width, row * height, 24, height) for col in range(4)]
            for row, direction in enumerate(Entity.DIRECTIONS)
        }

    @property
    def moving(self) -> bool:
        return self.remaining > 0

    def start_step(self, direction: str, bounds: pygame.Rect, collisions: list):
        """Se tourne vers la direction et avance d'une case si elle est libre."""
        self.direction = direction
        dx, dy = self.VECTORS[direction]
        target = self.hitbox.move(dx * TILE, dy * TILE)
        if bounds.contains(target) and target.collidelist(collisions) == -1:
            self.remaining = TILE

    def update(self):
        frame = 0
        if self.moving:
            move = min(self.speed, self.remaining)
            dx, dy = self.VECTORS[self.direction]
            self.hitbox.move_ip(dx * move, dy * move)
            self.remaining -= move
            # la jambe avance pendant la première moitié du pas
            if self.remaining >= TILE // 2:
                frame = 1 if self.foot == 0 else 3
            if self.remaining == 0:
                self.foot = 1 - self.foot

        self.image = self.frames[self.direction][frame]
        self.rect.midbottom = self.hitbox.midbottom
