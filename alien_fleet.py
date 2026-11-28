import pygame
from alien import Alien


class AlienFleet:
    """Manage the group of aliens."""

    def __init__(self, ai_game):
        self.screen = ai_game.screen
        self.settings = ai_game.settings
        self.aliens = pygame.sprite.Group()

        self.create_fleet()

    def create_fleet(self):
        """Create aliens in a V formation."""
        alien = Alien(self)
        alien_width = alien.rect.width

        center_x = self.settings.screen_w // 2
        start_y = 50
        spacing = 90

        positions = [
            (center_x, start_y),
            (center_x - spacing, start_y + spacing),
            (center_x + spacing, start_y + spacing),
            (center_x - spacing * 2, start_y + spacing * 2),
            (center_x + spacing * 2, start_y + spacing * 2),
        ]

        for x, y in positions:
            new_alien = Alien(self)
            new_alien.rect.x = x
            new_alien.rect.y = y
            new_alien.x = float(x)
            self.aliens.add(new_alien)

    def update(self):
        """Move aliens."""
        self.aliens.update()

    def draw(self):
        """Draw aliens."""
        self.aliens.draw(self.screen)
