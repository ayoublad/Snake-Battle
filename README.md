# 🐍 Snake Battle
[![Tests Snake Battle](https://github.com/ayoublad/Snake-Battle/actions/workflows/tests.yml/badge.svg)](https://github.com/ayoublad/Snake-Battle/actions/workflows/tests.yml)

🎮 [Jouer en ligne](https://ayoublad.github.io/Snake-Battle/)

Jeu de Snake en Python qui oppose un serpent contrôlé par le joueur à un serpent piloté par une IA, dans une arène parsemée de murs à éviter. Le premier serpent qui percute un mur, l’autre serpent ou son propre corps a perdu.

![Partie en cours](https://github.com/user-attachments/assets/c6430cbf-c1a9-47d3-9cb3-62e6bba850c5)
 
## Sommaire
 
- [Fonctionnalités](#fonctionnalités)
- [Règles du jeu](#règles-du-jeu)
- [Installation](#installation)
- [Lancer le jeu](#lancer-le-jeu)
- [Commandes](#commandes)
- [Les IA](#les-ia)
- [Architecture](#architecture)
- [Tests](#tests)
- [Pistes d'amélioration](#pistes-damélioration)
 
## Fonctionnalités
 
- **Deux interfaces** : une version console et une version graphique (pygame-ce).
- **Arènes aléatoires garanties jouables** : les murs changent à chaque partie, mais aucun serpent n'est enfermé et aucune zone n'est isolée (vérifié par un parcours en largeur).
- **Trois IA** de niveau croissant : aléatoire, prudente et stratégique.
- **Mode tournoi** pour faire s'affronter deux IA sur des centaines de parties.
- **Écrans complets** en version graphique : accueil, saisie du nom, fin de partie avec score cumulé, rejouer.
- **Plus de 500 tests automatisés** avec pytest.
 
| Accueil | Saisie du nom | Fin de partie |
| --- | --- | --- |
| ![Écran d'accueil](https://github.com/user-attachments/assets/ab4baa57-f09e-4ecb-8ffb-0678d3bcb81e) | ![Saisie du nom](https://github.com/user-attachments/assets/9f5e05bd-13b0-479d-aca6-40927ad7fdd3) | ![Fin de partie](https://github.com/user-attachments/assets/d3d83104-5aef-41a4-b352-48ab32797859) |
 
## Règles du jeu
 
| Règle | Fonctionnement |
| --- | --- |
| Tour par tour | Un tirage au sort désigne le premier joueur, puis les joueurs jouent chacun leur tour, comme aux échecs. |
| Déplacement | À chaque tour, le serpent avance d'une case : haut, bas, gauche ou droite. |
| Croissance | Les deux serpents grandissent d'une case aux tours 0, 5, 10, 15… |
| Demi-tour | Interdit : le coup est refusé et le joueur doit en choisir un autre. |
| Collisions | Un mur, le bord de l'arène, son propre corps ou le corps adverse : le serpent meurt et l'adversaire gagne. |
| Sa propre queue | Autorisé lors d'un tour normal (la queue se libère en même temps), mortel lors d'un tour de croissance. |
| Départ | Les deux serpents partent de positions symétriques, au milieu des côtés gauche et droit. |
 
Il n'y a jamais d'égalité : les coups étant successifs, un seul serpent peut mourir à la fois.
 
## Installation
 
Prérequis : **Python 3** (développé et testé avec Python 3.14) et **Git**.

# 1. Récupérer le projet
```bash
git clone https://github.com/ayoublad/Snake-Battle.git
cd Snake-Battle
```

# 2. Créer et activer un environnement virtuel
```bash
python3 -m venv .venv
source .venv/bin/activate        # Linux, macOS, WSL
.venv\Scripts\activate         # Windows (PowerShell ou cmd)
```

# 3. Installer les dépendances (pytest et pygame-ce)
```bash
pip install -r requirements.txt
```
 
> **Pourquoi pygame-ce et pas pygame ?** pygame ne fournit pas encore de version précompilée pour Python 3.14. pygame-ce, sa version communautaire, s'installe sans problème et s'utilise exactement de la même façon (`import pygame`).
 
> **Sous WSL**, la fenêtre graphique s'ouvre directement dans Windows grâce à WSLg (Windows 11, ou Windows 10 à jour).
 
## Lancer le jeu
 
Toutes les commandes se lancent **depuis la racine du projet**, environnement virtuel activé.
 
| Commande | Mode |
| --- | --- |
| `python main.py` | Version graphique (recommandée) |
| `python main_console.py` | Version console |
| `python tournament.py` | Tournoi entre deux IA, sans affichage |
 
## Commandes
 
**Version graphique**
 
| Écran | Touches |
| --- | --- |
| Accueil | `Entrée` pour commencer, `Échap` pour quitter |
| Saisie du nom | lettres au clavier, `Retour arrière` pour effacer, `Entrée` pour valider |
| Partie | `↑` `↓` `←` `→` |
| Fin de partie | `R` pour rejouer, `Échap` pour quitter |
 
**Version console** : `Z` (haut), `Q` (gauche), `S` (bas), `D` (droite), puis `Entrée`.
 
## Les IA
 
| IA | Stratégie |
| --- | --- |
| Aléatoire | Joue un coup au hasard parmi ceux qui ne sont pas refusés. |
| Prudente | Joue au hasard, mais seulement parmi les coups qui ne la tuent pas. |
| Stratégique | Pour chaque coup possible, compte les cases encore atteignables ensuite (parcours en largeur) et choisit le coup qui lui laisse le plus d'espace. |
 
Résultats du mode tournoi, sur 200 parties :
 
| Match | Score |
| --- | --- |
| Prudente contre Stratégique | 16 – 184 |
| Stratégique contre Stratégique | 91 – 109 |
 
Le second match montre que le jeu est équitable : deux IA identiques obtiennent des résultats proches.
 
## Architecture
 
La logique du jeu ne dépend ni des joueurs ni de l'affichage : chaque joueur respecte la même interface (`choose_direction(game)`) et chaque affichage aussi (`show_turn`, `show_refused`, `show_move`, `show_game_over`). C'est ce qui permet de passer de la console à l'interface graphique, ou de faire jouer deux IA entre elles, sans toucher aux règles.
 
```mermaid
flowchart TD
    M["main.py / main_console.py / tournament.py"] --> P["play_game<br/>boucle de jeu"]
    P --> J["Joueurs<br/>humain console, humain pygame,<br/>IA aléatoire, prudente, stratégique"]
    P --> A["Affichages<br/>console, pygame"]
    P --> G["Game<br/>validation et application des coups"]
    G --> S["Snake<br/>corps du serpent (deque)"]
    G --> R["Arena<br/>murs, parcours en largeur"]
    G --> E["Direction, MoveResult<br/>énumérations"]
```
 
```text
Snake-Battle/
├── main.py                  # partie graphique
├── main_console.py          # partie en console
├── tournament.py            # tournoi entre IA
├── requirements.txt
├── assets/                  # couleurs, police
├── game/
│   ├── directions.py        # Direction et next_cell
│   ├── move_result.py       # VALID, REFUSED, FATAL
│   ├── snake.py             # Snake
│   ├── arena.py             # Arena, generate_arena, start_positions
│   ├── game.py              # Game : règles et état de la partie
│   ├── play.py              # create_game, play_game
│   ├── human_player.py      # joueur console
│   ├── pygame_human_player.py
│   ├── random_ai_player.py
│   ├── prudent_ai_player.py
│   ├── strategic_ai_player.py
│   ├── console_display.py
│   └── pygame_display.py
└── tests/                   # un fichier de tests par module
```
 
## Tests
 
```bash
pytest                         # tous les tests
pytest -v                      # avec le détail de chaque test
pytest tests/test_game.py      # un seul fichier
```
 
## Pistes d'amélioration
 
- [ ] Une IA qui anticipe les coups de l'adversaire (minimax)
- [ ] Un mode deux joueurs humains sur le même clavier
- [ ] Un choix de difficulté sur l'écran d'accueil
- [ ] Des sons et des animations
- [ ] Une intégration continue (GitHub Actions) qui lance les tests à chaque push
 
## Auteur
 
**Ayoub Ladjici** - [@ayoublad](https://github.com/ayoublad)
 
Projet personnel réalisé pour progresser en Python, en algorithmique et en conception logicielle.