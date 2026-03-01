import pygame
from asteroidfield import AsteroidField
from constants import *
from logger import log_state, log_event
from player import *
from asteroid import *
from shot import *
import sys

def main():
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")
    
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    clock = pygame.time.Clock()
    dt = 0

    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()
    Player.containers = (drawable, updatable)
    Asteroid.containers = (asteroids, updatable, drawable)
    AsteroidField.containers = (updatable,)
    Shot.containers = (shots, drawable, updatable)
    asteroid_field = AsteroidField()

    player = Player(x = SCREEN_WIDTH/2, y = SCREEN_HEIGHT/2)

    while True:
        if False:
            break
        log_state()
        
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return

        screen.fill("black")
        updatable.update(dt)

        #collision check player
        for asteroid in asteroids:
            if asteroid.collides_with(player) == True:
                log_event("player_hit")
                print("Game over!")
                sys.exit()

        #collision check shots
        for asteroid_shot in asteroids:
            for shot in shots:
                if asteroid_shot.collides_with(shot):
                    log_event("asteroid_shot")
                    asteroid_shot.split()
                    shot.kill()

        for shape in drawable:
            shape.draw(screen)
        
        pygame.display.flip()

        dt = clock.tick(60) / 1000

main()