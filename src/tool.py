import pygame

# Tool class provides a static method to split a spritesheet into individual images based on specified coordinates and dimensions
class Tool:
    # Static method to split a spritesheet into individual images
    @staticmethod 
    def split_image(spritesheet: pygame.Surface, x: int, y: int, witdh: int, height: int):
        return spritesheet.subsurface(pygame.Rect(x, y, witdh, height))