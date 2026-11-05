import pygame
import sys
# Make sure to keep your font imports if you have a separate file
from golffonts import * 


pygame.init()
pygame.mixer.init() 

screen = pygame.display.set_mode((920, 640))

clock = pygame.time.Clock() 

golf_start_sound = pygame.mixer.Sound('freesound_community-minigolf-putt-right-into-the-hole-96699.mp3')

game_start = False
game_play = False
running = True


while running:

    screen.fill((117, 182, 80)) 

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
    
while game_start:
    
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    text = myfontstart.render('Game', True, (0, 0, 0))
    screen.fill((75, 255, 75))
    text_rect = text.get_rect()
    text_rect.center = (50, 50)
    screen.blit(text, text_rect)
    
   
    pygame.display.flip()
    clock.tick(60)