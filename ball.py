import pygame
import math

#golf ball w:18 h:20 x:1376 y:768


golfclub = (1275, 547 , 74, 94)

class Ball(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        tilemap_image = pygame.image.load('Gemini_Generated_image_d0n0gxd0n0gxd0n0 (1).jpg')
        golfball = (2194, 1429, 20, 20)
        self.image = pygame.Surface((20, 20), pygame.SRCALPHA)
        pygame.draw.circle(self.image, (255,255,255),(10,10),10)
        self.rect = self.image.get_rect()
        self.x = 460
        self.y = 550
        self.vx = 0
        self.vy = 0
        self.friction = 0.95
        self.is_dragging = False
        self.drag_start = (0, 0)
        
    def is_moving(self):
        return self.vx !=0 or self.vy !=0
        
        
        
    def handle_event(self, event):
        if event.type == pygame.MOUSEBUTTONDOWN:
            if not self.is_moving():
                self.is_dragging = True
                self.drag_start = event.pos
        elif event.type == pygame.MOUSEBUTTONUP:
            if self.is_dragging:
                self.is_dragging = False
                drag_end = event.pos
                dx = self.drag_start[0] - drag_end[0]
                dy = self.drag_start[1] - drag_end[1]
                power = 0.1 
                self.vx = dx * power
                self.vy = dy * power
                
                
                
                
            
    
    def update(self):
        self.x += self.vx
        self.y += self.vy
        self.vx = self.vx*self.friction#apply friction to the speed so slows down
        self.vy = self.vy*self.friction
        
        if abs(self.vx) < 0.1: # takes the absolute value so not negative
            self.vx = 0
        if abs(self.vy) < 0.1:
            self.vy = 0
            
        self.rect.center = (int(self.x), int(self.y))
        
        
        

    
    
    
    
    
    
    
