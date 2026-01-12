import pygame

class Screen:
    def __init__(self):                                                 # Initialize the Screen class
        self.display = pygame.display.set_mode((1280, 720))             # Set the display size
        pygame.display.set_caption("projet Bastion")                    # Set the window title
        self.clock = pygame.time.Clock()                                # Initialize the clock for framerate control
        self.framerate = 60                                             # Set the desired framerate
    
    def update(self):
        pygame.display.flip()
        pygame.display.update()
        self.clock.tick(self.framerate)
        self.display.fill((0, 0, 0))                                    # Control the framerate
        
    def get_size(self):                                                 # Get the size of the display
        return self.display.get_size()                                  # Return the width and height as a tuple

    def get_display(self):
        return self.display                                             # Return the display surface