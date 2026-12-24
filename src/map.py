from pathlib import Path

import pygame
import pytmx
import pyscroll


from screen import Screen

MAPS = Path(__file__).parent / "map"
# Calques de la carte Tiled qui bloquent le passage
SOLID_LAYERS = ("forest", "house", "Calque de Tuiles 4")


class Map:
    def __init__(self, screen: Screen):
        self.screen = screen
        self.tmx_data = None
        self.map_layer = None
        self.group = None
        self.player = None

        self.switch_map("map0")

    def switch_map(self, map: str):
        self.tmx_data = pytmx.load_pygame(str(MAPS / f"{map}.tmx"))
        map_data = pyscroll.data.TiledMapData(self.tmx_data)
        self.map_layer = pyscroll.BufferedRenderer(map_data, self.screen.get_size())
        self.map_layer.zoom = 3
        self.group = pyscroll.PyscrollGroup(map_layer=self.map_layer, default_layer=7)
        self.collisions = self.load_collisions()

    def load_collisions(self) -> list[pygame.Rect]:
        """Une case est bloquée si un calque solide y dessine autre chose qu'une ombre."""
        width, height = self.tmx_data.tilewidth, self.tmx_data.tileheight
        collisions = []
        for name in SOLID_LAYERS:
            for x, y, image in self.tmx_data.get_layer_by_name(name).tiles():
                # au moins un quart de pixels opaques : ignore ombres et bouts de feuillage
                if pygame.mask.from_surface(image, 200).count() >= width * height // 4:
                    collisions.append(pygame.Rect(x * width, y * height, width, height))
        return collisions

    def get_bounds(self) -> pygame.Rect:
        return pygame.Rect(0, 0,
                           self.tmx_data.width * self.tmx_data.tilewidth,
                           self.tmx_data.height * self.tmx_data.tileheight)

    def add_player(self, player):
        self.player = player
        self.group.add(player)

    def update(self):
        self.group.update()
        if self.player:
            self.group.center(self.player.rect.center)  # la caméra suit le joueur
        self.group.draw(self.screen.get_display())
