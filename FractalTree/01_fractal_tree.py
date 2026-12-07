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
max_generations = 13
ratio = 0.7
theta = 0.60
alea = 0.26
progres = 0

#############
# Variables #
#############
quitter = False

##################
# Initialisation #
##################
ecran = pygame.display.set_mode(resolution)
pygame.display.set_caption("Arbre fractal")

def dessine_ligne(ecran, couleur, debut, fin, largeur, angle_debut, angle_fin):
    #pygame.draw.line(ecran, noir, debut, fin, largeur)
    points = [
    (
      debut[0] + largeur/2 * math.cos(angle_debut),
      debut[1] + largeur/2 * math.sin(angle_debut)
    ),
    (
      debut[0] - largeur/2 * math.cos(angle_debut),
      debut[1] - largeur/2 * math.sin(angle_debut),
    ),
    (
      fin[0] - largeur/2 * math.cos(angle_fin),
      fin[1] - largeur/2 * math.sin(angle_fin),
    ),
    (
      fin[0] + largeur/2 * math.cos(angle_fin),
      fin[1] + largeur/2 * math.sin(angle_fin)
    ),
    ]
    pygame.draw.polygon(ecran, couleur, points)


class Branche(object):

  def __init__(self, debut, fin, largeur, generation, angle_debut, angle_fin):
    self._debut = debut
    self._fin = fin
    self._largeur = largeur
    self._generation = generation
    self._angle_debut = angle_debut
    self._angle_fin = angle_fin
    self._couleur = noir

  def dessine(self, ecran):
      proportion = min(1.0, (progres/100.0) - self._generation)
      if proportion > 0.0:
          fin = (
                  self._debut[0] + (self._fin[0] - self._debut[0])*proportion,
                  self._debut[1] + (self._fin[1] - self._debut[1])*proportion,
          )
          largeur = self._largeur * proportion
          dessine_ligne(ecran, self._couleur, self._debut, fin, largeur, self._angle_debut, self._angle_fin)


class Arbre(object):

  def __init__(self):
      self._generations = []
      self.cree_branches(self._generations, (largeur/2, hauteur), 0, 0, 0)

  def cree_branches(self, generations, debut, angle_precedent, angle, generation):
      ratio_total = ratio**generation
      longueur = 200*ratio_total
      largeur = int(100*ratio_total)
      fin = (
        debut[0] + longueur * math.sin(angle) * random.uniform(1.0-alea, 1.0+alea),
        debut[1] - longueur * math.cos(angle) * random.uniform(1.0-alea, 1.0+alea)
      )
      while len(generations) <= generation:
        generations.append([])
      if not generations[generation]:
        generations[generation] = []
      generations[generation].append(Branche(debut, fin, largeur, generation, angle_precedent, angle))
      if generation < max_generations:
          self.cree_branches(generations, fin, angle, angle - theta, generation+1)
          self.cree_branches(generations, fin, angle, angle + theta, generation+1)

  def dessine(self, ecran):
      for gen in self._generations:
          for branche in gen:
            branche.dessine(ecran)

#####################
# Boucle principale #
#####################
arbre = Arbre()
pause = False
while quitter != True:
    # Boucle d'evenements
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            quitter = True
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                quitter = True
            if event.key == pygame.K_UP:
                max_generations += 1
            if event.key == pygame.K_DOWN:
                max_generations -= 1
            if event.key == pygame.K_p:
                ratio += 0.05
                arbre = Arbre()
            if event.key == pygame.K_m:
                ratio -= 0.05
                arbre = Arbre()
            if event.key == pygame.K_w:
                theta += 0.03
                arbre = Arbre()
            if event.key == pygame.K_n:
                theta -= 0.03
                arbre = Arbre()
            if event.key == pygame.K_r:
                alea += 0.01
                arbre = Arbre()
            if event.key == pygame.K_d:
                alea -= 0.01
                arbre = Arbre()
            if event.key == pygame.K_i:
                print("max_generations: %s" % max_generations)
                print("ratio: %s" % ratio)
                print("theta: %s" % theta)
                print("alea: %s" % alea)
            if event.key == pygame.K_s:
                pause = not pause
            if event.key == pygame.K_z:
                progres = 0

    ecran.fill(blanc)
    arbre.dessine(ecran)
    if not pause:
        progres += 1

    pygame.display.flip()

###############
# Terminaison #
###############
pygame.quit()
