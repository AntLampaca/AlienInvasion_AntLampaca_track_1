import pygame

class Enemy(pygame.sprite.Sprite):
    """
    Simple enemy sprite that is displayed and moves in game

    has its own sprite, has a position and collision, and movement speed
    """
    def __init__(self, pos):
        """
        Initializes the enemy at a given position.
        """
        super().__init__()
        self.image = pygame.image.load('game_images/alien.png').convert_alpha()
        self.rect = self.image.get_rect(topleft=pos)
        self.speed = 2
    
    def update(self):
        """
        Used to update the enemy state each frame.

        currently does nothing
        """
        pass