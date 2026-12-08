import random

import pygame

from circleshape import CircleShape
from constants import ASTEROID_MAX_RADIUS, ASTEROID_MIN_RADIUS, LINE_WIDTH
from logger import log_event


class Asteroid(CircleShape):
    def __init__(self, x: float, y: float, radius: float):
        super().__init__(x, y, radius)

    def draw(self, screen: pygame.Surface):
        pygame.draw.circle(
            screen, "white", self.position, radius=self.radius, width=LINE_WIDTH
        )

    def update(self, dt: float):
        self.position += self.velocity * dt

    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        log_event("asteroid_split")
        random_angle = random.uniform(20, 50)
        rotated_a1 = self.velocity.rotate(random_angle)
        rotated_a2 = self.velocity.rotate(-random_angle)
        self.radius -= ASTEROID_MIN_RADIUS
        asteroid_a1 = Asteroid(self.position.x, self.position.y, self.radius)
        asteroid_a2 = Asteroid(self.position.x, self.position.y, self.radius)
        asteroid_a1.velocity = rotated_a1 * 1.2
        asteroid_a2.velocity = rotated_a2 * 1.2
