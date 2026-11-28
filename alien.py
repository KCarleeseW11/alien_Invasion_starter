import pygame
from pygame.sprite import Sprite


class Alien(Sprite):
    """Create an alien for the fleet."""

    def __init__(self, ai_game):
        super().__init__()

        self.screen = ai_game.screen
        self.settings = ai_game.settings

        self.image = pygame.image.load(
            self.settings.alien_file
        )
        self.image = pygame.transform.scale(
            self.image,
            (self.settings.alien_w, self.settings.alien_h)
        )

        self.rect = self.image.get_rect()
        self.rect.x = self.rect.width
        self.rect.y = self.rect.height

        self.x = float(self.rect.x)

    def draw(self):
        """Draw the alien on the screen."""
        self.screen.blit(self.image, self.rect)

    def update(self):
    
        self.x += self.settings.alien_speed
        self.rect.x = self.x
