from circleshape import CircleShape
import pygame
from constants import ASTEROID_MIN_RADIUS, LINE_WIDTH
from logger import log_event
import random

class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)

    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)
    
    def update(self, dt):
        self.position += self.velocity * dt

    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        log_event("asteroid_split")
        angle = random.uniform(20, 50)
        new_rotation_1 = self.velocity.rotate(angle)
        new_rotation_2 = self.velocity.rotate(-angle)
        new_size = self.radius - ASTEROID_MIN_RADIUS
        new_asteroid_1 = Asteroid(self.position.x, self.position.y, new_size)
        new_asteroid_1.velocity = new_rotation_1 * 1.2
        new_asteroid_2 = Asteroid(self.position.x, self.position.y, new_size)
        new_asteroid_2.velocity = new_rotation_2 * 1.2