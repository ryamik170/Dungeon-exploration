"""
Cours : Programmation, INFO-F101
étudiant : Ryan Emeraude Mikobi, 26/02/2005
année : BA1
Professeur : Thierry Massart
"""
import os
from random import *
seed(10)

"########################### FONCTIONS PERMETTANT DE CREER LA MATRICE/ LE DONJON ###########################"

def chercher_niveau():
    MESSAGE_BIENVENUE = "### Nouvelle partie initiée ! ###\nBienvenue dans l'exploration de donjon !\n"
    print(MESSAGE_BIENVENUE)
    MESSAGE_INPUT = int(input("Choisissez la difficulté (0: Facile, 1: Moyen, 2: Difficile) : "))
    while MESSAGE_INPUT not in [0, 1, 2]:
        MESSAGE_INPUT = int(input("Vous devez choisir soit 0, soit 1 ou soit 2 : "))
    return (MESSAGE_INPUT)

def lire_carte(fichier):
    "Ouverture du fichier"
    with open(fichier, "r", encoding='utf-8') as file:
        dikt = {}
        for ligne in file:
            ligne = ligne.strip().split()
            l = len(ligne)
            if l == 3:
                dikt[ligne[0]] = int(ligne[2])
            elif l > 3:
                if 'Monstre' in ligne:
                    lettre = ligne[1]
                    dikt[lettre] = []
                    for elem in ligne[3:]:
                        if elem != ';':
                            positions = (int(elem[0]), int(elem[2]))
                            dikt[lettre].append(positions)
    return dikt

dictionnaire = lire_carte('carte.txt')
liste_dictionnaire = list(dictionnaire.keys())
taille = liste_dictionnaire[0]
liste_monstres = liste_dictionnaire[1:]

def matrice():
    " Création de la matrice"
    return [['*' for i in range(dictionnaire[taille])] for j in range(dictionnaire[taille])]

def ajout_monstre(grille):
    "Modification de la matrice en y mettant les monstres visibles"
    for lettre in liste_monstres:
        for i in range(len(grille)):
            for j in range(len(grille[0])):
                tupl = (i, j)
                if tupl in dictionnaire[lettre]:
                    grille[i][j] = lettre

    return grille

def monstre_valide_niveau2(grille, x, y, coord_tresor):
    "Verifie dans la matrice/ le donjon, si il est possible de placer un monstre à la coordonnée donné"
    return (((x, y) not in coord_tresor) and
            (grille[x][y] not in liste_monstres) and
            ( grille[x][y] != "P") and
            (grille[x][y] != "+") and (grille[x][y] != "S"))

def coord_aleatoire(grille):
    x, y = randint(0, dictionnaire[taille] - 1), randint(0, dictionnaire[taille] - 1)

    while grille[x][y] != "*":
        x, y = randint(0, dictionnaire[taille] - 1), randint(0, dictionnaire[taille] - 1)

    return x, y

def ajout_monstre_niveau2(grille, coord_tresor):
    "Fonction qui rajoutera des monstres dans le donjon tout les 5 tours au niveau 2 du jeu"
    chiffre = randint(65, 74)
    new_monstre = chr(chiffre)
    coord = ()            # pas de valeur assigné

    while True:
        x, y = coord_aleatoire(grille)      # ligne 69, coord_aleatoire

        if grille[x][y] == "*" and monstre_valide_niveau2(grille, x, y, coord_tresor):     # ligne 62, monstre_valide_niveau2
            grille[x][y] = new_monstre
            coord = (x, y)
            break
    if new_monstre not in dictionnaire:      # ligne 38, dictionnaire == variable global
        dictionnaire[new_monstre] = [coord]
    else:
        dictionnaire[new_monstre].append(coord)

    liste_monstres.append(new_monstre)

    return grille

def list_position(liste):
    "Création d'une liste de tuple des positions des monstres dans la grille. Fonction d'aide pour la fonction ajout_tresor"
    return [dictionnaire[i][j] for i in liste for j in range(len(dictionnaire[i]))]

def ajout_tresor(grille, n_tresor, niveau):
    "Modification de la matrice en y mettant les trésors visibles"
    coord_tresor = []
    list_pos_monstres = list_position(liste_monstres)     # ligne 95, list_position
    while len(coord_tresor) != n_tresor:
        x, y = coord_aleatoire(grille)        # ligne 69, coord_aleatoire
        if (x, y) != (0, 0) and (x, y) not in list_pos_monstres:
            if grille[x][y] == "*":
                if niveau == 0:
                    grille[x][y] = "T"
                    tpl_coord = (x, y)
                    if tpl_coord not in coord_tresor:
                        coord_tresor.append(tpl_coord)
                else:
                    tpl_coord = (x, y)
                    if tpl_coord not in coord_tresor:
                        coord_tresor.append(tpl_coord)

    return (grille, coord_tresor)

def ajout_joueur(grille):
    grille[0][0] = "P"
    return grille

def ajout_piege(grille):
    lst_coord_piege = []
    for i in range(3):
        x, y = coord_aleatoire(grille)       # ligne 69, coord_aleatoire
        grille[x][y] = "S"          # S == piege
        lst_coord_piege.append((x, y))
    return (grille, lst_coord_piege)

def gerer_piege(grille, lst_coord_piege):
    pieges_adjacents = 0
    n_ligne = len(grille)
    n_col = len(grille[0])

    for x, y in lst_coord_piege:
        if (grille[x][y + 1] == "P") and (y + 1 < n_col):  # à droite
            pieges_adjacents += 1

        elif (grille[x - 1][y] == "P") and (x - 1 >= 0):  # en haut
            pieges_adjacents += 1

        elif (grille[x + 1][y] == "P") and (x + 1 < n_ligne):  # en bas
            pieges_adjacents += 1

        elif (grille[x][y - 1] == "P") and (y - 1 >= 0):  # à gauche
            pieges_adjacents += 1

        elif grille[x - 1][y + 1] == "P":        # diagonale en haut à droite
            pieges_adjacents += 1

        elif grille[x - 1][y - 1] == "P":        # diagonale en haut à gauche
            pieges_adjacents += 1

        elif grille[x + 1][y + 1] == "P":        # diagonale en bas à droite
            pieges_adjacents += 1

        elif grille[x + 1][y - 1] == "P":        # diagonale en bas à gauche
            pieges_adjacents += 1

    if pieges_adjacents > 0:
        print(f"Attention ! Nous avons détecté {pieges_adjacents} piège(s) dans les cases adjacentes ou diagonales.")

def afficher_grille(grille, vie, tresors_restants):
    #os.system('cls')
    ajout_cadre = formule_cadre = 2
    print("-" * (dictionnaire[taille] * formule_cadre + ajout_cadre) + "-")     # ligne 38 et ligne 40, dictionnaire et taille
    print(grille, end="")
    print("-" * (dictionnaire[taille] * formule_cadre + ajout_cadre) + "-")
    MESSAGE_VIE_TRESOR = f"Vie(s) : {vie}, Trésor(s) restant(s) : {tresors_restants}"
    print(MESSAGE_VIE_TRESOR)

"########################### FONCTIONS QUI GERE LES MONSTRES ###########################"

def trouver_plus_grand_monstre():
    "Cette fonction permet de trouver le monstre ayant le plus grand nombre de dégât du jeu pour qu'il puisse bouger dans le niveau 1"
    res = []
    num = 0
    lettre = ""
    for lettre_monstre in liste_monstres:    # ligne 41, liste_monstres == variable global
        if num < ord(lettre_monstre):
            num = ord(lettre_monstre)
            lettre = lettre_monstre
    res.append(lettre)
    res.append(dictionnaire[lettre][0])
    return res

def mouvement_valide_monstre(new_x, new_y, grille, coord_tresor):
    return (0 <= new_x < len(grille) and
            0 <= new_y < len(grille[0]) and
            (new_x, new_y) not in coord_tresor)

def new_pos_monstre(x, y, mouvement):
    if mouvement == 1:    # aller à droite
        return x, y + 1
    elif mouvement == 2:  # aller en haut
        return x - 1, y
    elif mouvement == 3:  # aller en bas
        return x + 1, y
    elif mouvement == 4:  # aller à gauche
        return x, y - 1
    elif mouvement == 5:      # diagonale en haut à droite
        return x - 1, y + 1
    elif mouvement == 6:      # diagonale en haut à gauche
        return x - 1, y - 1
    elif mouvement == 7:      # diagonale en bas à droite
        return x + 1, y + 1
    elif mouvement == 8:      # diagonale en bas à gauche
        return x + 1, y - 1
    return x, y

def mouvement_monstre_aleatoire(niveau):
    if niveau == 1:
        return randint(1, 4)
    elif niveau == 2:
        return randint(1, 8)

def verif_monstre_dans_grille(grille, lettre_monstre):
    for ligne in grille:
        if lettre_monstre in ligne:
            return True
    return False

def deplacer_monstre(grille, position_monstre, lettre, coord_tresor, niveau, vie):
    res = verif_monstre_dans_grille(grille, lettre)              # ligne 235, verif_monstre_dans_grille
    essai = 0
    x, y = position_monstre
    while essai != 4:
        if res:
            mouvement = mouvement_monstre_aleatoire(niveau)        # ligne 229, mouvement_monstre_aleatoire
            new_x, new_y = new_pos_monstre(x, y, mouvement)        # ligne 210, new_pos_monstre

            mouvement_valide = mouvement_valide_monstre(new_x, new_y, grille, coord_tresor)   # ligne 205, mouvement_valide_monstre

            if mouvement_valide:
                if grille[new_x][new_y] == "*":
                    grille[x][y] = "*"
                    grille[new_x][new_y] = lettre
                    position_monstre = (new_x, new_y)
                    return (grille, position_monstre, lettre, vie)
                if grille[new_x][new_y] == "P":
                    vie = rencontre_monstre(x, y, grille, vie)
                    grille[x][y] = "*"
                    return (grille, position_monstre, lettre, vie)

        essai += 1

    return (grille, position_monstre, lettre, vie)

def deplacer_tout_les_monstres(grille, coord_tresor, niveau, vie):
    for lettre in liste_monstres:            # ligne 41, liste_monstres == variable global
        if lettre in dictionnaire:
            positions = dictionnaire[lettre][:]

            if len(positions) == 0:
                return grille, vie

            if len(positions) == 1:
                grille, new_position_monstre, lettre, vie = deplacer_monstre(grille, positions[0], lettre, coord_tresor, niveau, vie)

                if len(dictionnaire[lettre]) > 0:
                    dictionnaire[lettre][0] = new_position_monstre

            if len(positions) > 1:
                for i in range(len(positions)):
                    grille, new_position_monstre, lettre, vie = deplacer_monstre(grille, positions[i], lettre, coord_tresor, niveau, vie)

                    if len(dictionnaire[lettre]) == len(positions):
                        dictionnaire[lettre][i] = new_position_monstre
    return grille, vie

"########################### FONCTIONS QUI GERE LE PERSONNAGE ###########################"

def new_pos_joueur(x, y, new_x, new_y, grille):
    grille[x][y] = "*"
    grille[new_x][new_y] = "P"
    return (new_x, new_y)

def degat_monstre(lettre):
    terme = 3 * (ord(lettre) - 64)
    return terme

def rencontre_monstre(x, y, grille, vie):
    lettre_monstre = grille[x][y]
    degat = degat_monstre(lettre_monstre)       #ligne 279, degat_monstre
    vie -= degat

    print("Vous rencontrez un monstre", lettre_monstre, "! Vous perdrez", degat, "points de vie.")

    for lettre in liste_monstres:            # ligne 41, liste_monstres == variable global
        if lettre in dictionnaire:
            if (x, y) in dictionnaire[lettre]:
                dictionnaire[lettre].remove((x, y))
                if len(dictionnaire[lettre]) == 0:
                    liste_monstres.remove(lettre)
    return vie

def deplacer_personnage(direction, position_personnage, grille, vie):
    if direction == "d":
        tupl = deplacer_droite(position_personnage, grille, vie)
        return tupl

    if direction == "h":
        tupl = deplacer_haut(position_personnage, grille, vie)
        return tupl

    if direction == "b":
        tupl = deplacer_bas(position_personnage, grille, vie)
        return tupl

    if direction == "g":
        tupl = deplacer_gauche(position_personnage, grille, vie)
        return tupl

def deplacer_droite(position_personnage, grille, vie):
    x, y = position_personnage[0], position_personnage[1]

    if y + 1 >= len(grille[x]):
        return (False, position_personnage, grille, vie)

    if grille[x][y + 1] == "T":
        position_personnage = new_pos_joueur(x, y, x, y + 1, grille)
        return (True, position_personnage, grille, vie)

    if grille[x][y + 1] == "+":
        position_personnage = new_pos_joueur(x, y, x, y + 1, grille)
        vie += 5
        return (True, position_personnage, grille, vie)

    if grille[x][y + 1] == "S":     #S == Piege
        position_personnage = new_pos_joueur(x, y, x, y + 1, grille)
        vie = 0
        print("Vous avez trouvé un piège !")
        return (True, position_personnage, grille, vie)

    if 65 <= ord(grille[x][y + 1]) <= 74:
        vie = rencontre_monstre(x, y + 1, grille, vie)
        position_personnage = new_pos_joueur(x, y, x, y + 1, grille)
        return (True, position_personnage, grille, vie)
    else:
        position_personnage = new_pos_joueur(x, y, x, y + 1, grille)
        return (True, position_personnage, grille, vie)

def deplacer_haut(position_personnage, grille, vie):
    x, y = position_personnage[0], position_personnage[1]

    if x - 1 < 0: return (False, position_personnage, grille, vie)

    if grille[x - 1][y] == "T":
        position_personnage = new_pos_joueur(x, y, x - 1, y, grille)
        return  (True, position_personnage, grille, vie)

    if grille[x - 1][y] == "+":
        position_personnage = new_pos_joueur(x, y, x - 1, y, grille)
        vie += 5
        return (True, position_personnage, grille, vie)

    if grille[x - 1][y] == "S":            # S == piege
        position_personnage = new_pos_joueur(x, y, x - 1, y, grille)
        vie = 0
        print("Vous avez trouvé un piège !")
        return (True, position_personnage, grille, vie)

    if 65 <= ord(grille[x - 1][y]) <= 74:
        vie = rencontre_monstre(x - 1, y, grille, vie)
        position_personnage = new_pos_joueur(x, y, x - 1, y, grille)
        return (True, position_personnage, grille, vie)

    else:
        position_personnage = new_pos_joueur(x, y, x - 1, y, grille)
        return (True, position_personnage, grille, vie)

def deplacer_bas(position_personnage, grille, vie):
    x, y = position_personnage[0], position_personnage[1]

    if x + 1 >= len(grille): return (False, position_personnage, grille, vie)

    if grille[x + 1][y] == "T":
        position_personnage = new_pos_joueur(x, y, x + 1, y, grille)
        return (True, position_personnage, grille, vie)

    if grille[x + 1][y] == "+":
        position_personnage = new_pos_joueur(x, y, x + 1, y, grille)
        vie += 5
        return (True, position_personnage, grille, vie)

    if grille[x + 1][y] == "S":               # S == Piege
        position_personnage = new_pos_joueur(x, y, x + 1, y, grille)
        vie = 0
        print("Vous avez trouvé un piège !")
        return (True, position_personnage, grille, vie)

    if 65 <= ord(grille[x + 1][y]) <= 74:
        vie = rencontre_monstre(x + 1, y, grille, vie)
        position_personnage = new_pos_joueur(x, y, x + 1, y, grille)
        return (True, position_personnage, grille, vie)

    else:
        position_personnage = new_pos_joueur(x, y, x + 1, y, grille)
        return (True, position_personnage, grille, vie)

def deplacer_gauche(position_personnage, grille, vie):
    x, y = position_personnage

    if y - 1 < 0: return (False, position_personnage, grille, vie)

    if grille[x][y - 1] == "T":
        position_personnage = new_pos_joueur(x, y, x, y - 1, grille)
        return (True, position_personnage, grille, vie)

    if grille[x][y - 1] == "+":
        position_personnage = new_pos_joueur(x, y, x, y - 1, grille)
        vie += 5
        return (True, position_personnage, grille, vie)

    if grille[x][y - 1] == "S":                #S == Piege
        position_personnage = new_pos_joueur(x, y, x, y - 1, grille)
        vie = 0
        print("Vous avez trouvé un piège !")
        return (True, position_personnage, grille, vie)

    if 65 <= ord(grille[x][y - 1]) <= 74:
        vie = rencontre_monstre(x, y - 1, grille, vie)
        position_personnage = new_pos_joueur(x, y, x, y - 1, grille)
        return (True, position_personnage, grille, vie)

    else:
        position_personnage = new_pos_joueur(x, y, x, y - 1, grille)
        return (True, position_personnage, grille, vie)

"########################### FONCTIONS QUI GERE LE JEU ###########################"

def indication_monstres():
    "Affiche au debut du jeu, les types de monstre, la position de chaque monstre et le nombre de monstre"
    for lettre_monstre in liste_monstres:
        l = len(dictionnaire[lettre_monstre])
        degat = degat_monstre(lettre_monstre)
        if l == 1:
            print(l, "monstre", lettre_monstre, "avec", degat, "dégâts est ajouté à la position", dictionnaire[lettre_monstre][0])
        else:
            MESSAGE_AJOUT_DES_MONSTRES = f"{l} monstres {lettre_monstre} avec {degat} dégâts sont ajoutés aux emplacements "
            phrase = ""
            for i in range(l):
                if i + 1 != l:
                    phrase += str(dictionnaire[lettre_monstre][i]) + ","
                else:
                    phrase += str(dictionnaire[lettre_monstre][i])
            MESSAGE_AJOUT_DES_MONSTRES += phrase
            print(MESSAGE_AJOUT_DES_MONSTRES)

def ajout_kit_de_soin(grille, pos_joueur, coord_tresor):
    pos_coord_kit = []
    while len(pos_coord_kit) != 1:
        coord_kit = coord_aleatoire(grille)
        if coord_kit != pos_joueur and coord_kit not in coord_tresor:
            if grille[coord_kit[0]][coord_kit[1]] == "*":
                grille[coord_kit[0]][coord_kit[1]] = "+"
                pos_coord_kit.append(coord_kit)

    pos_coord_kit = []
    return grille

def condition_victoire_defaite(vie, tresors_restants):
    if tresors_restants == 0:
        print("Félicitations, vous avez collecté tous les trésors !")
    else:
        print()
        print("Vie(s) :", vie, ", Trésor(s) restant(s) :", tresors_restants)
        print("Vous êtes mort... Game over")

def grille_string(grille):
    "Créaton de la grille sous forme de string avec les bordures"
    ajout_cadre = formule_cadre = 2
    string_grille = ""
    for i in range(len(grille)):
        string_grille += "| "
        for j in range(len(grille[0])):
            if grille[i][j] == "S":
                string_grille += "*" + " "
            else:
                string_grille += grille[i][j] + " "
        string_grille += "|" + "\n"

    return string_grille

def invite_deplacement():
    mouvement = input("Déplacez-vous (h: haut, b: bas, g: gauche, d: droite) : ")

    while mouvement not in ["d", "b", "g", "h"]:
        mouvement = input("Seulement 4 déplacements possibles (h: haut, b: bas, g: gauche, d: droite) : ")

    return mouvement

def mouvement_joueur(pos_joueur, matrice_finale, vie):
    mouvement = invite_deplacement()
    res = deplacer_personnage(mouvement, pos_joueur, matrice_finale, vie)

    while res[0] == False:
        print("Déplacement impossible")
        mouvement = invite_deplacement()
        res = deplacer_personnage(mouvement, pos_joueur, matrice_finale, vie)

    return res

def niveau_0(matrice_finale, pos_joueur, niveau):
    indication_monstres()

    tresors_restants = 3
    vie = 100

    res = ajout_tresor(matrice_finale, tresors_restants, niveau)
    coord_tresor = res[1]

    str_grille = grille_string(matrice_finale)
    afficher_grille(str_grille, vie, tresors_restants)

    gameplay_n0(tresors_restants, pos_joueur, matrice_finale, vie, coord_tresor)

def gameplay_n0(tresors_restants, pos_joueur, matrice_finale, vie, coord_tresor):
    while tresors_restants != 0:
        res = mouvement_joueur(pos_joueur, matrice_finale, vie)
        pos_joueur = res[1]
        matrice_finale = res[2]
        vie = res[3]

        if vie <= 0:
            break

        donjon = grille_string(matrice_finale)
        if pos_joueur in coord_tresor:
            tresors_restants -= 1
            coord_tresor.remove(pos_joueur)
            afficher_grille(donjon, vie, tresors_restants)
            print("Vous avez trouvé un trésor !")
        else:
            afficher_grille(donjon, vie, tresors_restants)

    condition_victoire_defaite(vie, tresors_restants)

    return  pos_joueur, matrice_finale, vie

def niveau_1(matrice_finale, pos_joueur, niveau):
    indication_monstres()

    tresors_restants = 6
    vie = 20

    res = ajout_tresor(matrice_finale, tresors_restants, niveau)
    coord_tresor = res[1]

    str_grille = grille_string(matrice_finale)
    afficher_grille(str_grille, vie, tresors_restants)

    gameplay_n1(tresors_restants, pos_joueur, matrice_finale, vie, coord_tresor, niveau)

def gameplay_n1(tresors_restants, pos_joueur, matrice_finale, vie, coord_tresor, niveau):
    lettre_monstre, pos_monstre = trouver_plus_grand_monstre()
    while tresors_restants != 0:
        res = mouvement_joueur(pos_joueur, matrice_finale, vie)

        pos_joueur = res[1]
        matrice_finale = res[2]
        vie = res[3]

        matrice_finale, pos_monstre, lettre_monstre, vie = deplacer_monstre(matrice_finale, pos_monstre, lettre_monstre, coord_tresor, niveau, vie)

        if vie <= 0:
            break

        donjon = grille_string(matrice_finale)
        if pos_joueur in coord_tresor:
            tresors_restants -= 1
            coord_tresor.remove(pos_joueur)
            afficher_grille(donjon, vie, tresors_restants)
            print("Vous avez trouvé un trésor !")
        else:
            afficher_grille(donjon, vie, tresors_restants)

    condition_victoire_defaite(vie, tresors_restants)

    return  pos_joueur, matrice_finale, vie

def niveau_2(matrice_finale, pos_joueur, niveau):
    indication_monstres()

    tresors_restants = 10
    vie = 10

    res = ajout_tresor(matrice_finale, tresors_restants, niveau)
    coord_tresor = res[1]

    res2 = ajout_piege(matrice_finale)
    coord_piege = res2[1]

    str_grille = grille_string(matrice_finale)
    afficher_grille(str_grille, vie, tresors_restants)

    gameplay_n2(tresors_restants, pos_joueur, matrice_finale, vie, coord_tresor, niveau, coord_piege)

def gameplay_n2(tresors_restants, pos_joueur, matrice_finale, vie, coord_tresor, niveau, coord_piege):
    tour = 1
    while tresors_restants != 0:
        res = mouvement_joueur(pos_joueur, matrice_finale, vie)

        if tour % 3 == 0:
            matrice_finale = ajout_kit_de_soin(matrice_finale, pos_joueur, coord_tresor)
            print("Un kit de soin est apparu dans le donjon ! Va récupérer tes 5 points de vie !")
        elif tour % 5 == 0:
            matrice_finale = ajout_monstre_niveau2(matrice_finale, coord_tresor)
        pos_joueur = res[1]
        matrice_finale = res[2]
        vie = res[3]


        matrice_finale, vie = deplacer_tout_les_monstres(matrice_finale, coord_tresor, niveau, vie)

        if vie <= 0:
            break

        donjon = grille_string(matrice_finale)
        if pos_joueur in coord_tresor:
            tresors_restants -= 1
            coord_tresor.remove(pos_joueur)
            afficher_grille(donjon, vie, tresors_restants)
            print("Vous avez trouvé un trésor !")
        else:
            afficher_grille(donjon, vie, tresors_restants)

        tour += 1
        gerer_piege(matrice_finale, coord_piege)


    condition_victoire_defaite(vie, tresors_restants)

    return pos_joueur, matrice_finale, vie


def main():
    niveau = chercher_niveau()

    grille = matrice()
    ajout_monstre(grille)
    ajout_joueur(grille)

    pos_joueur = (0, 0)

    if niveau == 0:
        niveau_0(grille, pos_joueur, niveau)

    if niveau == 1:
        niveau_1(grille, pos_joueur, niveau)

    if niveau == 2:
        niveau_2(grille, pos_joueur, niveau)

if __name__ == '__main__':
    main()
