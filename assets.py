import pygame
import math

#golf ball w:18 h:20 x:1376 y:768

tilemap = pygame.image.load('Gemini_Generated_image_d0n0gxd0n0gxd0n0 (1).jpg')
golfball = (1096, 713, 20, 20)
golfclub = (1275, 547 , 74, 94)

class Ball(pygame.sprite.Sprite):
    def __init__(self):
        
        
        
        
    def handle_event(self, event):
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.MOUSECLICK:
                pygame.mouse.get_rel(x, y)
                
            
    
    def update(self):
        