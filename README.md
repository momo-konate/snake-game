# 🐍 Snake Game

Jeu du serpent développé en Python avec le module `turtle`.

## Fonctionnalités

- Déplacement du serpent avec les flèches du clavier
- Nourriture qui apparaît à une position aléatoire
- Le serpent grandit à chaque nourriture mangée
- Détection des collisions (bords de l'écran et corps du serpent)
- Écran « GAME OVER » puis redémarrage automatique
- Affichage du score en direct et enregistrement via `Scoreboard`
- Affichage dernier meilleur score stocké dans data.txt

## Prérequis

- Python 3.8 ou plus récent
- Le module `turtle` (inclus dans l'installation standard de Python)

## Lancer le jeu

```bash
python main.py
```

Au démarrage, entre ton nom dans la fenêtre qui s'affiche.

## Commandes

| Touche | Action             |
|--------|--------------------|
| ⬆️     | Aller vers le haut |
| ⬇️     | Aller vers le bas  |
| ⬅️     | Aller à gauche     |
| ➡️     | Aller à droite     |

## Structure du projet

```
├── main.py          # Boucle principale du jeu
├── snake.py         # Classe Snake (serpent et déplacements)
├── direction.py     # Classe Direction
├── snake_food.py    # Classe Food (nourriture)
└── scoreboard.py    # Classe Scoreboard (scores des joueurs)
```

## Règles

1. Mange la nourriture pour gagner des points.
2. Évite les bords de l'écran et ton propre corps.
3. En cas de collision, le score est enregistré et une nouvelle partie commence.

## Améliorations possibles

- Augmenter la vitesse avec le score
- Afficher le meilleur score
- Ajouter un menu de démarrage

## Auteur

Projet réalisé par Mohamed konate dans le cadre de ma formation.
