import pygame
import sys
from golffonts import * 
from utilites import *
from ball import Ball

pygame.init()
pygame.mixer.init() 

screen = pygame.display.set_mode((920, 640))

clock = pygame.time.Clock() 

golf_start_sound = pygame.mixer.Sound('freesound_community-minigolf-putt-right-into-the-hole-96699.mp3')

game_start = False
game_play = False
running = True
is_dragging = False
drag_start_pos = (0, 0)
ball = Ball()

# =-=-=-=-=-=-=-=-=-=-=-=-=
#     START SCREEN
# =-=-=--==--==-=-==-=-=-=-
while running:

    screen.fill(green) 

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit() 

        if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
            golf_start_sound.play() 
            
            running = False 
            game_start = True 

    text = myfontgolf.render('Golf Game', True, (0, 0, 0))
    text_rect = text.get_rect()
    text_rect.center = (460, 320)
    screen.blit(text, text_rect)
    
    text = fontgolf.render('Press Space to start', True, (0, 0, 0))
    text_rect = text.get_rect()
    text_rect.center = (460, 500)
    screen.blit(text, text_rect)

    pygame.display.flip()
    clock.tick(60)
    
    
    
    
#          GAME SCREEN

while game_start:
    screen.fill(green)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
        ball.handle_event(event)
    ball.update()



    screen.fill(green)
    screen.blit(ball.image, ball.rect)
    
    pygame.display.flip()
    clock.tick(60)
