
"""Python Programming
Kennedy Walker 
Starter code was given via Github
I will be modifying how the game looks and plays
Date 10/25/2026
"""

import sys
import pygame
from settings import Settings
from ship import Ship  
from bullet import Bullet
from alien_fleet import AlienFleet
from game_stats import GameStats
from explosion import Explosion
from button import Button


class AlienInvasion:

    def __init__(self) -> None: 

        pygame.init()
        pygame.mixer.init()
        self.settings = Settings()
        self.screen = pygame.display.set_mode(
            (self.settings.screen_w, self.settings.screen_h)
        )
        pygame.display.set_caption(self.settings.name)

        self.running = True
        self.clock = pygame.time.Clock()
        
        self.laser_sound = pygame.mixer.Sound(self.settings.laser_sound_file)
        self.explosion_sound = pygame.mixer.Sound(self.settings.explosion_sound_file)
        self.button_sound = pygame.mixer.Sound(str(self.settings.button_sound_file))

        pygame.mixer.music.load(self.settings.background_music_file)
        pygame.mixer.music.play(-1)
       
        self.bg_image = pygame.image.load(self.settings.bg_file)
        self.bg_image = pygame.transform.scale(
        self.bg_image,
        (self.settings.screen_w, self.settings.screen_h)
)
        self.ship = Ship(self)
        self.bullets = pygame.sprite.Group()
        self.aliens = AlienFleet(self)
        self.stats = GameStats(self)
        self.explosions = []
        self.play_button = Button(self, "Play")



    def run_game(self) -> None:
        # Game Loop
        while self.running:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.running = False

                elif event.type == pygame.MOUSEBUTTONDOWN:
                    mouse_pos = pygame.mouse.get_pos()

                    if self.play_button.rect.collidepoint(mouse_pos):
                        if not self.stats.game_active:
                            self.button_sound.play()
                            self.stats.game_active = True

                elif event.type == pygame.KEYDOWN:
                    if self.stats.game_active:
                        self._check_keydown_event(event)

                elif event.type == pygame.KEYUP:
                    self._check_keyup_event(event)

            if self.stats.game_active:
                self.ship.update()
                self.bullets.update()
                self.aliens.update()

            # Check for laser and alien collisions
            collisions = pygame.sprite.groupcollide(
                self.bullets, self.aliens.aliens, True, True
            )

            if collisions:
                self.explosion_sound.play()

                for aliens_hit in collisions.values():
                    for alien in aliens_hit:
                        self.explosions.append(
                            Explosion(alien.rect.center)
                        )

            # Draw background and game objects
            self.screen.blit(self.bg_image, (0, 0))

            self.ship.draw()
            self.aliens.draw()

            for bullet in self.bullets.sprites():
                bullet.draw_bullet()

            if not self.stats.game_active:
                self.play_button.draw_button()

            pygame.display.flip()

            

            # Draw explosions
            self.explosions = [
                explosion for explosion in self.explosions
                if explosion.draw(self.screen)
            ]

            pygame.display.flip()
            self.clock.tick(self.settings.FPS)

    def _check_keyup_event(self, event) -> None:
        if event.key == pygame.K_RIGHT:
            self.ship.moving_right = False
        elif event.key == pygame.K_LEFT:
            self.ship.moving_left = False
    def _check_keydown_event(self, event) -> None:
        if event.key == pygame.K_RIGHT:
            self.ship.moving_right = True
        elif event.key == pygame.K_LEFT:
            self.ship.moving_left = True 
        elif event.key == pygame.K_SPACE:
            self._fire_bullet()   
        elif event.key == pygame.K_q:
            self.running = False

    def _fire_bullet(self):
        """Create a new laser."""
        new_bullet = Bullet(self)
        self.bullets.add(new_bullet)
        self.laser_sound.play()
        
if __name__ == '__main__':
    ai = AlienInvasion()
    ai.run_game()

       
