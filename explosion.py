import pygame

class Explosion:
    """Create a visual explosion when an alien is hit."""

    def __init__(self, center):
        self.center = center
        self.start_time = pygame.time.get_ticks()
        self.duration = 300
    def draw(self, screen):
      """Draw explosion"""
      elapsed = pygame.time.get_ticks() - self.start_time
      progress = elapsed / self.duration
      radius = int(8 + progress * 30)
      
      pygame.draw.circle(screen, (255, 0, 0), self.center, radius)
      pygame.draw.circle(screen, (255, 140, 0), self.center, int(radius * 0.7))
      pygame.draw.circle(screen, (255, 255, 0), self.center, int(radius * 0.35))
      return elapsed < self.duration
