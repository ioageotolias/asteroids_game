import pygame
from circleshape import CircleShape
from constants import ASTEROID_MIN_RADIUS, PLAYER_RADIUS,LINE_WIDTH,PLAYER_TURN_SPEED,PLAYER_SPEED
from logger import log_event
import random

class Asteroid(CircleShape):
    def __init__(self, x: float, y: float, radius: float) -> None:
        super().__init__(x, y, radius)

    def draw(self,screen):
        pygame.draw.circle(screen,color='white',center=self.position,radius=self.radius,width=LINE_WIDTH)

    def update(self, dt: float) -> None:
        self.position+=self.velocity*dt

    def split(self):
        self.kill()
        if self.radius<=ASTEROID_MIN_RADIUS:
            return
        else:
            log_event('asteroid_split')
            ang=random.uniform(20,50)
            v1=self.velocity.rotate(ang)
            v2=self.velocity.rotate(-ang)
            r=self.radius-ASTEROID_MIN_RADIUS
            a1=Asteroid(self.position.x,self.position.y,r)
            a2=Asteroid(self.position.x,self.position.y,r)
            a1.velocity=v1*1.2
            a2.velocity=v2*1.2
