import pygame
import random

SCREEN_WIDTH,SCREEEN_HEIGHT=400,300
MOVEMENT_SPEED=5
FRONT_SIZE=40

pygame.init()
backgroound_image=pygame.transform.scale(pygame.image.load("GameBg.png"),(SCREEN_WIDTH,SCREEEN_HEIGHT))
font=pygame.font.SysFont("Times New Roman",FRONT_SIZE)
screen=pygame.display.set_mode((SCREEN_WIDTH,SCREEEN_HEIGHT))
pygame.display.set_caption("TAN'S WINDOW")

screen=pygame.display.set_mode((400,300))

done=False

while not done:
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            done=True
    pygame.draw.rect(screen,(0,155,255),pygame.Rect(30,30,60,60))
    pygame.display.flip()