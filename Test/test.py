import pygame
import time
from pygame.locals import *
pygame.init()
sample_surface = pygame.display.set_mode((1600,  900))
image = pygame.image.load("img/Enderman profile.jpg")
pygame.display.set_icon(image)
sample_surface.blit(image,(0,0))
pygame.display.flip()
circle_positions = []
circle_radius = 50
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        elif event.type == MOUSEBUTTONDOWN:
        	postion = event.pos
        	circle_positions.append(postion)

        keys = pygame.key.get_pressed()
        if keys[pygame.K_a]:
            pygame.draw.circle(sample_surface,(0,255,255),(800,450),circle_radius)


    for position in circle_positions:
    	pygame.draw.circle(sample_surface,(0,255,255),position,circle_radius)

    pygame.display.update()
