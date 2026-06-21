import pygame
from constants import SCREEN_HEIGHT, SCREEN_WIDTH, PLAYER_RADIUS
from logger import log_state, log_event
from player import Player
from asteroid import Asteroid
from asteroidfield import AsteroidField
from shot import Shot
import sys

def main():
    log_state()
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    clocky = pygame.time.Clock()
    dt = 0.0
    drawable = pygame.sprite.Group()
    updatable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()
    Asteroid.containers = (asteroids, updatable, drawable)
    Player.containers = (updatable, drawable)
    AsteroidField.containers = (updatable)
    Shot.containers = (shots,drawable, updatable)
    playa = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)
    stroids = AsteroidField()
    while True:
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        screen.fill("Black")
        for draws in drawable:
            draws.draw(screen)
        updatable.update(dt)
        for stroid in asteroids:
            if stroid.collides_with(playa):
                log_event("player_hit")
                print("Game over!")
                sys.exit()
            for shoota in shots:
                if shoota.collides_with(stroid):
                    log_event("asteroid_shot")
                    stroid.split()
                    shoota.kill()
        pygame.display.flip()
        dt = clocky.tick(60) / 1000
        print(dt)
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")


if __name__ == "__main__":
    main()
