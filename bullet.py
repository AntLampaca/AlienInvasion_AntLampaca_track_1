import pygame

class Bullet(pygame.sprite.Sprite):
    """
    Projectile fired by the player, that moves horizontally to the right

    has a visual, a starting position and its own collision.
    and a horizontal movement speed of the bullet
    """
    def __init__(self, pos):
        """
        Initializes a bullet from the position of the ship/player
        """
        super().__init__()
        self.image = pygame.Surface((10, 5))
        self.image.fill("red")
        self.rect = self.image.get_rect(midleft=pos)
        self.speed = 10

    def update(self):
        """
        Updates the bullet to move across the screen
        and if it reaches the screen boundry, it gets removed
        """
        self.rect.x += self.speed

        if self.rect.left > 1200:
            self.kill()