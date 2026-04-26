import pygame
from bullet import Bullet

class Player(pygame.sprite.Sprite):
    """
    This is the player class (which is the character you play)

    Handles movement, shooting bullets, screen boundry constraints
    """
    def __init__(self, pos, speed):
        """
        Initializes the player sprite.

        has:
        Starting position of the player
        Boundry for the player
        movement speed of the player
        """
        super().__init__()
        self.image = pygame.image.load('game_images/player.png').convert_alpha()
        self.rect = self.image.get_rect(midleft = pos)

        self.speed = speed

        self.bullets = pygame.sprite.Group()
        self.max_bullets = 5

    def get_input(self):
        """
        gets keyboard input making the player move up and down
        """
        keys = pygame.key.get_pressed()

        if keys[pygame.K_w]: #up
            self.rect.y -= self.speed
        if keys[pygame.K_s]: #down
            self.rect.y += self.speed

    def shoot(self):
        """
        Creates and fires a "bullet" from the player's position
        Limits the number of bullets
        """
        if len(self.bullets) < self.max_bullets:
            bullet = Bullet(self.rect.midright)
            self.bullets.add(bullet)

    def constraint(self):
        """
        Constrains the player to the screen boundry
        """
        if self.rect.top < 0:
            self.rect.top = 0
        if self.rect.bottom > 800:
            self.rect.bottom = 800

    def update(self):
        """
        Updates the player state each frame

        handles input, constraints and bullet count
        """
        self.get_input()
        self.constraint()
        self.bullets.update()