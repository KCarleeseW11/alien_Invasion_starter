from pathlib import Path
class Settings:
    def __init__(self):
        self.name: str= 'Alien Invasion'
        self.screen_w = 1200
        self.screen_h = 800
        self.FPS = 60
        
       
        self.image_folder = Path.cwd() / 'Assets' / 'images'
        self.sound_folder = Path.cwd() / 'Assets' / 'sound'
        self.laser_sound_file = self.sound_folder / 'laser.mp3'
        
        self.bg_file = self.image_folder / 'Starbasesnow.png'

       
        self.ship_file = self.image_folder / 'ship2(no bg).png'
        self.ship_w = 80
        self.ship_h = 80

        
        self.bullet_w = 8
        self.bullet_h = 25
        self.bullet_color = (255, 0, 0)
        self.bullet_speed = 5

        self.alien_file = self.image_folder / 'enemy_4.png'
        self.alien_w = 60
        self.alien_h = 60

        self.alien_speed = 2

# Alien fleet
        self.fleet_drop_speed = 20
        self.fleet_direction = 1

# Explosion sound
        self.explosion_sound_file = self.sound_folder / 'impactSound.mp3'
        self.background_music_file = self.sound_folder / 'retro_space_background.wav'
        self.button_sound_file = self.sound_folder / 'button_click.mp3'