import pygame
import math



class Hole(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.image = pygame.Surface((20, 20), pygame.SRCALPHA)
        pygame.draw.circle(self.image, (0,0,0),(10, 10),10)
        self.rect = pygame.Rect((500, 400), (10, 10))
        self.x = 600
        self.y = 500