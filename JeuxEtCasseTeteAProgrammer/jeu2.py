#!/usr/bin/python3
# -*- coding: utf8 -*-"

import random

# Logique commune entre tous les types de joueurs (ordi ou humain).
class Joueur():

    def __init__(self):
        self.score = 0
        self.victoires = 0

    def reinit(self):
        self.score = 0

    def lance_de(self):
        result = random.randint(1, 6)
        return result

    def joue_tour(self):
        self.score += self.tour()

    def fini(self):
        if self.score >= 100:
            self.victoires += 1


# Logique pour faire jouer l'ordi.
class Ordi(Joueur):

    def __init__(self, per_tour_min):
        super().__init__()
        self.per_tour_min = per_tour_min

    def tour(self):
        coups = []
        score_tour = 0
        while True:
            score_lance = self.lance_de()
            coups.append(score_lance)
            score_tour += score_lance
            # print("L'ordi fait un %s." % score_lance)
            if score_lance == 1:
                score_tour = 0
                break
            # print("  Score tour: %s - Score total (si il arrete): %s" % (score_tour, self.score + score_tour))
            # Stratégie simple mais devrait etre efficace ...
            if self.score + score_tour >= 100 or score_tour > self.per_tour_min:
                break
        if VERBOSE:
            print("Lancés de l'ordi: %s - Score total: %s" % (coups, self.score + score_tour))
        return score_tour


# Logique pour faire jouer l'humain.
class Humain(Joueur):

    def tour(self):
        score_tour = 0
        while True:
            score_lance = self.lance_de()
            print("Vous avez fait un %s" % score_lance)
            if score_lance == 1:
                return 0
            score_tour += score_lance
            print("  Score tour: %s - Score total (si vous arretez): %s" % (score_tour, self.score + score_tour))
            reponse = None
            while reponse not in ["o", "n"]:
                reponse = input("voulez vouz relancer (o/n)? ")
            if reponse == "n":
                return score_tour


# Logique pour orchestrer le jeu.
class Game():

    def __init__(self, joueur1, joueur2):
        self.joueur1 = joueur1
        self.joueur2 = joueur2

    def start_game(self):
        self.joueur1.reinit()
        self.joueur2.reinit()

    def finished(self):
        return self.joueur1.score >= 100 or self.joueur2.score >= 100

    def joue_tour(self):
        self.joueur1.joue_tour()
        self.joueur2.joue_tour()

    def resultat(self):
        print("Score joueur 1: ", self.joueur1.score)
        print("Score joueur 2: ", self.joueur2.score)
        self.joueur1.fini()
        self.joueur2.fini()

    def resultat_final(self):
        print("")
        print("Victoires joueur 1: ", self.joueur1.victoires)
        print("Victoires joueur 2: ", self.joueur2.victoires)


# 24 est une valeur magique déterminée de manière empirique
JOUEUR1 = Ordi(24)
JOUEUR2 = Humain()

# Si l'ordi joue contre lui-même, il joue 10k parties et ne donne pas trop de détails.
GAMES = 10000
VERBOSE = False

# Si un humain est là, il contrôle quand le jeu s'arrête et on donne tous les détails.
if isinstance(JOUEUR1, Humain) or isinstance(JOUEUR2, Humain):
    GAMES = None
    VERBOSE = True

game = Game(JOUEUR1, JOUEUR2)

i = 0
while GAMES is None or i < GAMES:
    i += 1
    game.start_game()
    while not game.finished():
        game.joue_tour()
    game.resultat()
    print("")
    if GAMES is None:
        rejouer = None
        while rejouer not in ["o", "n"]:
            rejouer = input("Rejouer (o/n)? ")
        if rejouer == "n":
            break

game.resultat_final()
