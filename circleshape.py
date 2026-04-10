import pygame

# Base class for game objects
class CircleShape(pygame.sprite.Sprite):
    def __init__(self, x, y, radius):
        # need this for later
        if hasattr(self, "containers"):
            super().__init__(self.containers)
        else:
            super().__init__()

        self.position = pygame.Vector2(x, y)
        self.velocity = pygame.Vector2(0, 0)
        self.radius = radius

    def draw(self, screen):
        # Must be overrided
        pass

    def update(self, dt):
        # Must be overrided
        pass
    
    def collides_with(self, other):
        radius_sum = self.radius + other.radius
        distance_objects = self.position.distance_to(other.position)
        return distance_objects <= radius_sum
            
        