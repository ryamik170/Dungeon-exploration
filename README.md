\# Exploration de Donjon



Petit jeu en Python réalisé dans le cadre du cours \*\*Programmation (INFO-F101)\*\*.



Le joueur, représenté par \*\*P\*\*, explore un donjon afin de récupérer tous les trésors tout en évitant ou affrontant des monstres.  

La difficulté augmente selon le niveau choisi : plus il est élevé, plus il y a de trésors, plus les monstres sont nombreux et dangereux, et de nouvelles mécaniques apparaissent.



\## Auteur



\- \*\*Ryan Emeraude Mikobi\*\*

\- \*\*BA1\*\*

\- Cours : \*\*Programmation, INFO-F101\*\*

\- Professeur : \*\*Thierry Massart\*\*



\## Principe du jeu



Le joueur commence en haut à gauche de la carte et doit explorer le donjon pour récupérer tous les trésors.



Selon le niveau choisi :



\- \*\*Niveau 0 (Facile)\*\* :

&#x20; - les trésors sont visibles

&#x20; - les monstres sont fixes

&#x20; - objectif : récupérer 3 trésors



\- \*\*Niveau 1 (Moyen)\*\* :

&#x20; - les trésors sont cachés

&#x20; - le monstre le plus puissant se déplace

&#x20; - objectif : récupérer 6 trésors



\- \*\*Niveau 2 (Difficile)\*\* :

&#x20; - les trésors sont cachés

&#x20; - tous les monstres peuvent se déplacer

&#x20; - de nouveaux monstres apparaissent au fil des tours

&#x20; - des pièges sont présents dans le donjon

&#x20; - des kits de soin peuvent apparaître

&#x20; - objectif : récupérer 10 trésors



\## Éléments présents dans le jeu



\- `P` : le joueur

\- `T` : un trésor visible

\- `\*` : une case vide

\- `S` : un piège

\- `+` : un kit de soin

\- `A`, `B`, `C`, ... : des monstres



Les monstres infligent des dégâts selon leur lettre.  

Plus la lettre est “grande” dans l’alphabet, plus le monstre est dangereux.



\## Déplacements



Le joueur peut se déplacer avec :



\- `h` : haut

\- `b` : bas

\- `g` : gauche

\- `d` : droite



\## Fichiers du projet



\- `dungeon\_exploration.py` : code principal du jeu

\- `carte.txt` : configuration de la carte et des monstres

\- `MESSAGES.txt` : fichier texte lié au projet

