import pygame
import random
import sys

pygame.init()

WIDTH=800
HEIGHT=500

screen=pygame.display.set_mode((WIDTH,HEIGHT))
pygame.display.set_caption("Ping Pong")

WHITE=(255,255,255)
BLACK=(0,0,0)
PADEL_WIDTH=10
PADEL_HEIGHT=100
padel_speed=6

p1=pygame.Rect(30,HEIGHT//2-50,PADEL_WIDTH,PADEL_HEIGHT)
p2=pygame.Rect(WIDTH-30,HEIGHT//2-50,PADEL_WIDTH,PADEL_HEIGHT)

ball=pygame.Rect(WIDTH//2-10,HEIGHT//2-10,20,20)
ball_speed_x=5*random.choice((-1,1))
ball_speed_y=5*random.choice((-1,1))

score1=0
score2=0
font=pygame.font.SysFont(None,50)

clock=pygame.time.Clock()
FPS=60
def draw_objects():
    screen.fill(BLACK)
    pygame.draw.rect(screen,WHITE,p1)
    pygame.draw.rect(screen,WHITE,p2)
    pygame.draw.ellipse(screen,WHITE,ball)
    pygame.draw.aaline(screen,WHITE,(WIDTH//2,0),(WIDTH//2,HEIGHT))

    score_text1=font.render(str(score1),True,WHITE)
    score_text2=font.render(str(score2),True,WHITE)
    screen.blit(score_text1,(WIDTH//4,20))
    screen.blit(score_text2,(WIDTH*3//4,20))

    pygame.display.flip()

def reset_ball():
    global ball_speed_x,ball_speed_y
    ball.center=(WIDTH//2,HEIGHT//2)
    ball_speed_x*=random.choice((-1,1))
    ball_speed_y*=random.choice((-1,1))
running=True
while running:
    clock.tick(FPS)
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
           pygame.quit()
           sys.exit()
    keys=pygame.key.get_pressed()
    if keys[pygame.K_w] and p1.top>0:
        p1.y -=padel_speed
    if keys[pygame.K_s] and p1.bottom<HEIGHT:
        p1.y +=padel_speed
    if keys[pygame.K_UP] and p2.top>0:
        p2.y -=padel_speed
    if keys[pygame.K_DOWN] and p2.bottom<HEIGHT:
        p2.y +=padel_speed
    
    ball.x+=ball_speed_x
    ball.y+=ball_speed_y
    if ball.top<=0 or ball.bottom>=HEIGHT:
        ball_speed_y*=-1
    if ball.colliderect(p1) or ball.colliderect(p2):
        ball_speed_x*=-1
    if ball.left<=0:
        score2+=1
        reset_ball()
    if ball.right>=WIDTH:
        score1+=1
        reset_ball()
    draw_objects()
