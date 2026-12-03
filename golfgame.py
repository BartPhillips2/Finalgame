import pygame
import sys
from golffonts import * 
from utilites import *
from ball import Ball
from hole import Hole

pygame.init()
pygame.mixer.init() 

pygame.mixer.music.load('GolfTournament.mp3')
pygame.mixer.music.set_volume(0.7) # turns down music so doesnt overpower putt sound
pygame.mixer.music.play()


screen = pygame.display.set_mode((920, 640))

clock = pygame.time.Clock() 

golf_start_sound = pygame.mixer.Sound('freesound_community-minigolf-putt-right-into-the-hole-96699.mp3')

tile_green2 = pygame.Surface((40, 40))
tile_green2.fill(green2)

game_start = False
game_play = False
running = True
is_dragging = False
hole_finish = False
drag_start_pos = (0, 0)
ball = Ball()
hole = Hole()


hole_positions = [(460, 150), (150, 150), (780, 200)] #hole position for each level
level = 0 #starting level
hole.rect.center = hole_positions[level] #makes the x,y coord in the list each hole position based on level

start_ticks = 0 #starting time
final_ticks = 0 #time is 0 so actual time can be added as it passes

# =-=-=-=-=-=-=-=-=-=-=-=-=
#     START SCREEN
# =-=-=--==--==-=-==-=-=-=-
while running:#runs start screen until space bar pressed

    screen.fill(green) 

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit() 

        if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:#space to start game and initialize game screen
            running = False#ends start screen loop
            game_start = True# starts game loop


    text = myfontgolf.render('Golf Game', True, (0, 0, 0))
    text_rect = text.get_rect()
    text_rect.center = (460, 320)#golf text
    screen.blit(text, text_rect)
    
    text = fontgolf.render('Press Space to start', True, (0, 0, 0))
    text_rect = text.get_rect()
    text_rect.center = (460, 500)
    screen.blit(text, text_rect)#draws prompt text onto screen

    pygame.display.flip()
    clock.tick(60)#limitsto 60 frames per second
    
    
    
    
#          GAME SCREEN

while game_start:
    screen.fill(green)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
        if event.type == pygame.KEYDOWN and event.key == pygame.K_r:
            ball.x = 400
            ball.y = 500 #reset position with penalty
            ball.vx = 0
            ball.vy = 0
            ball.rect.center = (400, 500)
            ball.strokes += 1#+1 pentaly stroke if reset position
        ball.handle_event(event)
        
    ball.update()
    
    seconds = (pygame.time.get_ticks() - start_ticks) //1000
    
    if ball.rect.colliderect(hole.rect.scale_by(0.5, 0.5)):#rect is half the size so it disapears when in the middle
        golf_start_sound.play()
        level += 1
        if level < len(hole_positions):
            ball.x = 400
            ball.y = 500
            ball.vx = 0
            ball.vy = 0
            hole.rect.center = hole_positions[level]
        else:
            final_time = seconds
            game_start = False #exits gameplay loop
            hole_finish = True #enters completion screen loop
    
    screen.fill(green)
    flip = False
    for x in range(0, 920, 40):#makes the course striped
        for y in range(0, 640, 40):
            if flip: #draws other green when it is true
                screen.blit(tile_green2, (x, y))
            flip = not flip #flips between true and false so that it switches green shades

    
    
    
    screen.blit(hole.image, hole.rect)

    if not hole_finish:
        screen.blit(ball.image, ball.rect)
    
    display = fontgolf.render(f'Hole: {level + 1}/3   Strokes: {ball.strokes}   Time: {seconds}s', True, (0, 0, 0))
    screen.blit(display, (20, 20))
    
    
    pygame.display.flip()
    clock.tick(60)

    
while hole_finish:
    screen.fill(green) 

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit() 

        if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
            running = False
            
    text = myfontgolf.render('Course complete', True, (0, 0, 0))
    text_rect = text.get_rect()
    text_rect.center = (460, 320)
    screen.blit(text, text_rect)

    text = fontgolf.render(f'Strokes:{ball.strokes} Time:{final_time}', True, (0, 0, 0))
    text_rect = text.get_rect()
    text_rect.center = (460, 500)
    screen.blit(text, text_rect)
    


    pygame.display.flip()
    clock.tick(60)
