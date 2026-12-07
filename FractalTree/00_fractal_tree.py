#!/usr/bin/python3
import pygame, random, math
pygame.init()

##############
# Constantes #
##############
resolution = largeur, hauteur = 1000, 1000

noir = 0, 0, 0
rouge = 255, 0, 0
vert = 0, 255, 0
blanc = 255, 255, 255

#############
# Variables #
#############
quitter = False

##################
# Initialisation #
##################
ecran = pygame.display.set_mode(resolution)
pygame.display.set_caption("Arbre fractal")

#####################
# Boucle principale #
#####################
while quitter != True:
    # Boucle d'evenements
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            quitter = True
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                quitter = True

    ecran.fill(blanc)
    pygame.display.flip()

###############
# Terminaison #
###############
pygame.quit()
