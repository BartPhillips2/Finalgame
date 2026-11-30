import pygame
import math

#golf ball w:18 h:20 x:1376 y:768


golfclub = (1275, 547 , 74, 94)

class Ball(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.image = pygame.Surface((20, 20), pygame.SRCALPHA)
        pygame.draw.circle(self.image, (255,255,255),(10,10),10)
        self.rect = self.image.get_rect()
        self.x = 400
        self.y = 500
        self.vx = 0
        self.vy = 0
        self.friction = 0.95
        self.is_dragging = False
        self.drag_start = (0, 0)
        self.strokes = 0
        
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
                dist = math.hypot(dx, dy)
                if dist> 5:
                    angle = math.atan2(dy, dx)
                    self.vx = math.cos(angle)*(dist*power)
                    self.vy = math.sin(angle)*(dist*power)
                    self.strokes += 1

                              
            
    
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
        

        if self.rect.left < 0:
           self.x = 10
           self.vx *=-1
        elif self.rect.right > 920:
            self.x = 910
            self.vx *= -1
        if self.rect.top < 0:
            self.y = 10          
            self.vy *= -1        
        elif self.rect.bottom > 640:
            self.y = 630         
            self.vy *= -1
            
        color = (255, 255, 0) if self.is_moving() else (255, 255, 255)
        pygame.draw.circle(self.image, color, (10, 10), 10)

    
    
    
    
    
    
    
