#!/usr/bin/python2
import pygame, random, math
pygame.init()

##############
# Constantes #
##############
resolution = largeur, hauteur = 800, 600

noir = 0, 0, 0
rouge = 255, 0, 0
vert = 0, 255, 0
bleu = 0, 0, 255
blanc = 255, 255, 255

rayon_orbite1 = 151500
rayon_orbite2 = 151400
period1 = 0.695*24*3600
period2 = 0.694*24*3600
rayon_saturne = 60268
rayon_janus = 190
rayon_epimethee = 130
rayon_janus = 1900
rayon_epimethee = 1300
# Masse saturne: 584.46 e24
# Masse janus: 1.92 e18
# Masse epimethee: 5.4 e17
m_s = 58646000000
m_j = 192
m_e = 54

ratio = 2*(max(rayon_orbite1, rayon_orbite2) + rayon_saturne) / min(largeur, hauteur)
v_ratio = 75
v_ratio = 59
a_ratio = 0.00000000001

g = 9.81 * a_ratio

#############
# Variables #
#############

quitter = False

##################
# Initialisation #
##################
ecran = pygame.display.set_mode(resolution)
pygame.display.set_caption("Janus et Epimethee")

pos_s = (ratio*largeur/2, ratio*hauteur/2)
pos_j = (pos_s[0] + rayon_orbite1, pos_s[1])
pos_e = (pos_s[0] + rayon_orbite2, pos_s[1])

v_s = (0, 0)
v_j = (0, v_ratio*2*math.pi*rayon_orbite1/period1)
v_e = (0, v_ratio*2*math.pi*rayon_orbite2/period2)

print("S:", pos_s)
print("J:", pos_j)
print("E:", pos_e)
print("VS:", v_s)
print("VJ:", v_j)
print("VE:", v_e)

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
    d_js = math.sqrt((pos_j[0]-pos_s[0])**2 + (pos_j[1]-pos_s[1])**2)
    d_es = math.sqrt((pos_e[0]-pos_s[0])**2 + (pos_e[1]-pos_s[1])**2)
    d_je = math.sqrt((pos_j[0]-pos_e[0])**2 + (pos_j[1]-pos_j[1])**2)
    accel_js = (-g*m_s*(pos_j[0] - pos_s[0])/d_js, -g*m_s*(pos_j[1] - pos_s[1])/d_js)
    accel_es = (-g*m_s*(pos_e[0] - pos_s[0])/d_es, -g*m_s*(pos_e[1] - pos_s[1])/d_es)
    accel_je = (-g*m_e*(pos_j[0] - pos_e[0])/d_je, -g*m_e*(pos_j[1] - pos_e[1])/d_je)
    accel_ej = (-g*m_j*(pos_e[0] - pos_j[0])/d_je, -g*m_j*(pos_e[1] - pos_j[1])/d_je)
    v_j = (v_j[0] + accel_js[0] + accel_je[0], v_j[1] + accel_js[1] + accel_je[1])
    v_e = (v_e[0] + accel_es[0] + accel_ej[0], v_e[1] + accel_es[1] + accel_ej[1])
    pos_j = (pos_j[0] + v_j[0], pos_j[1] + v_j[1])
    pos_e = (pos_e[0] + v_e[0], pos_e[1] + v_e[1])
    print("AJS:", accel_js)
    print("AES:", accel_es)
    print("AJE:", accel_je)
    print("AEJ:", accel_ej)
    print("VJ:", v_j)
    print("VE:", v_e)
    print("PJ:", (pos_j[0]/ratio, pos_j[1]/ratio))
    print("PE:", (pos_e[0]/ratio, pos_e[1]/ratio))

#pygame.draw.circle(ecran, blanc, (int(pos_s[0]/ratio), int(pos_s[1]/ratio)), int(rayon_orbite1/ratio))
    pygame.draw.circle(ecran, rouge, (int(pos_s[0]/ratio), int(pos_s[1]/ratio)), int(rayon_saturne/ratio))
    pygame.draw.circle(ecran, vert, (int(pos_j[0]/ratio), int(pos_j[1]/ratio)), int(rayon_janus/ratio))
    pygame.draw.circle(ecran, bleu, (int(pos_e[0]/ratio), int(pos_e[1]/ratio)), int(rayon_epimethee/ratio))
    pygame.display.flip()

###############
# Terminaison #
###############
pygame.quit()
