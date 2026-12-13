import pygame
from constants import SCREEN_HEIGHT,SCREEN_WIDTH
from logger import log_state,log_event
import player
import circleshape
import asteroid
import asteroidfield
import sys
import shot

print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
print(f"Screen width: {SCREEN_WIDTH}")
print(f"Screen height: {SCREEN_HEIGHT}")


def main():
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    clock=pygame.time.Clock()
    dt=0.0
    updatable=pygame.sprite.Group()
    drawable=pygame.sprite.Group()
    asteroids=pygame.sprite.Group()
    shots=pygame.sprite.Group()
    shot.Shot.containers=(shots,drawable,updatable)
    asteroid.Asteroid.containers=(asteroids, updatable, drawable)
    asteroidfield.AsteroidField.containers=(updatable,)
    player.Player.containers = (updatable, drawable)
    asf=asteroidfield.AsteroidField()
    my_player=player.Player(SCREEN_WIDTH/2,SCREEN_HEIGHT/2)
    while True:
        log_state()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                    return

        updatable.update(dt)
        for a in asteroids:
            if a.collides_with(my_player):
                log_event('player_hit')
                print('Game Over!')
                sys.exit()
        for a in asteroids:
            for s in shots:
                if a.collides_with(s):
                    log_event('asteroid_shot')
                    a.split()
                    s.kill()
        screen.fill('black')
        for d in drawable:
            d.draw(screen)
        pygame.display.flip()
        dt=clock.tick(60)/1000
        #print(dt)

if __name__ == "__main__":
    main()
