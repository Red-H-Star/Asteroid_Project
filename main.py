import pygame
from constants import *
from logger import log_state, log_event
from player import Player
from asteroid import Asteroid
from asteroidfield import AsteroidField
from shot import Shot
import sys

def main():
    pygame.init()

    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")

    # Screen settings
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

    # Time tracker (For FPS)
    clock = pygame.time.Clock()
    delta_time = 0

    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()

    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()

    Asteroid.containers = (asteroids, updatable, drawable)
    AsteroidField.containers = (updatable)

    Player.containers = (updatable, drawable)
    Shot.containers = (shots, updatable, drawable)

    # Init player
    player_ship = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)

    # Init AsteroidField (?)
    game_field = AsteroidField()

    while True:
        log_state()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return

        screen.fill("black")
        
        updatable.update(delta_time)

        for asteroid in asteroids:
            if asteroid.collides_with(player_ship):
                log_event("player_hit")
                print("Game over!")
                sys.exit()
                
        for asteroid in asteroids:
            for shot in shots:
                if shot.collides_with(asteroid):
                    log_event("asteroid_shot")
                    shot.kill()
                    asteroid.split()
                
            

        for entity in drawable:
            entity.draw(screen)

        pygame.display.flip()
        
        # Limiting game framerate to 06 FPS
        delta_time = clock.tick(60)/1000

if __name__ == "__main__":
    main()
