import pygame

from circleshape import CircleShape
from constants import LINE_WIDTH, SHOOT_RADIUS


class Shot(CircleShape):
    def __init__(self, x, y):
        super().__init__(x, y, SHOOT_RADIUS)

    def draw(self, screen: pygame.Surface):
        pygame.draw.circle(
            screen, "white", self.position, radius=self.radius, width=LINE_WIDTH
        )

    def update(self, dt: float):
        self.position += self.velocity * dt
