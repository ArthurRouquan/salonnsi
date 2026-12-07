---
icon: lucide/square
---

# Pixel Run

## Description

Un pixel file à toute vitesse dans un couloir qui serpente. Le joueur le déplace vers le haut ou vers le bas avec les flèches du clavier&nbsp;: **s'il touche un mur, la partie est perdue.** Le couloir est **généré au hasard** au fur et à mesure&nbsp;: il ne se termine jamais.

![](assets/pixelrun-q16.gif){ .center-img .rounded-img .pixel-img width="300" style="margin: 1rem auto" }
/// caption
Beaucoup plus fun que GTA 6 !
///

On va programmer ce jeu avec le module **Pyxel** qui permet de créer des jeux rétro en Python.


## Le programme minimal

Pyxel fonctionne avec une **boucle de jeu**&nbsp;: tant que la fenêtre est ouverte, Pyxel appelle la fonction `#!py update`, puis la fonction `#!py draw`, et recommence, ici 60 fois par seconde.

![](assets/boucle.svg){ .center-img }

Voici le plus petit programme Pyxel possible. Cliquer sur les :material-plus-circle: pour lire les explications.

```python
import pyxel  # (1)!

LARGEUR = 60  # (2)!
HAUTEUR = 40

def update():  # (3)!
    pass

def draw():  # (4)!
    pass

pyxel.init(LARGEUR, HAUTEUR, title="Pixel Run", fps=60)  # (5)!
pyxel.run(update, draw)  # (6)!
```

1. On importe le module Pyxel. Toutes ses fonctions commencent par `#!py pyxel.`

2. Les dimensions de l'écran sont rangées dans deux **constantes**&nbsp;: des variables dont la valeur ne change jamais pendant le jeu. Par convention, on les écrit en MAJUSCULES. On en aura besoin à plusieurs endroits&nbsp;; pour changer la taille de l'écran, il suffira de modifier ces deux lignes.

3. Cette fonction mettra à jour les données du jeu. Pour l'instant, il n'y a rien à faire&nbsp;: `#!py pass` signifie « ne rien faire ».

4. Cette fonction dessinera l'image. Pour l'instant, rien non plus.

5. On crée une **fenêtre** de `#!py LARGEUR` × `#!py HAUTEUR` pixels, soit 60 × 40, intitulée « Pixel Run », qui s'actualise **60 fois par seconde**.

6. On démarre la boucle de jeu. Les fonctions `#!py update` et `#!py draw` sont écrites **sans parenthèses**&nbsp;: on ne les appelle pas nous-mêmes, on les **donne** à Pyxel, qui les appellera à chaque image.

<div class="sl-steps" start="1" markdown>

1. Recopier ce programme dans **Thonny** et l'exécuter. Que voit-on&nbsp;? Quelle touche permet de fermer la fenêtre&nbsp;?
</div>


## Un premier pixel

On remplit maintenant `#!py draw` pour dessiner quelque chose&nbsp;: un fond bleu foncé et un pixel blanc. Les lignes ajoutées sont surlignées.

```python hl_lines="10-11"
import pyxel

LARGEUR = 60
HAUTEUR = 40

def update():
    pass

def draw():
    pyxel.cls(1)  # (1)!
    pyxel.pset(10, 20, 7)  # (2)!

pyxel.init(LARGEUR, HAUTEUR, title="Pixel Run", fps=60)
pyxel.run(update, draw)
```

1. On efface l'écran en le remplissant avec la couleur 1 (bleu foncé). `#!py draw` redessine **toute** l'image à chaque fois, en partant de zéro.

2. On allume le pixel de coordonnées $(10\,;\,20)$ avec la couleur 7 (blanc).

??? info "Documentation&nbsp;: `pyxel.cls` et `pyxel.pset`"
    `#!py pyxel.cls(col)` efface l'écran avec la couleur `col`, et `#!py pyxel.pset(x, y, col)` dessine un pixel de couleur `col` en `(x, y)`. Les couleurs sont numérotées de 0 à 15&nbsp;:
    
    ![](assets/palette-pyxel.png){ .center-img .rounded-img .pixel-img .callout-img }

![](assets/pixelrun-q2.png){ .center-img .rounded-img .pixel-img width="300" style="margin: 1rem auto" }


<div class="sl-steps" start="2" markdown>

2. Changer la couleur du fond et celle du pixel.

3. Pour vous entraînez, afficher un pixel dans chacun des quatre coins de l'écran. Quelles sont les coordonnées du pixel en bas à droite&nbsp;? Pourquoi n'est-ce pas $(60, 40)$&nbsp;?
</div>


## Le joueur se déplace

Ce petit pixel sera notre joueur&nbsp;! Il reste toujours dans la colonne $x = 10$, mais il peut monter et descendre. Sa coordonnée $y$ doit donc pouvoir **varier**&nbsp;: on la stocke dans une **variable** `#!py joueur_y`.

Cette variable doit être utilisée par **deux** fonctions&nbsp;: `#!py update` (qui la modifie) et `#!py draw` (qui s'en sert pour dessiner). On la crée donc **en dehors** des fonctions, tout en haut du programme&nbsp;: c'est une **variable globale**.

```python hl_lines="6 9-11 15"
import pyxel

LARGEUR = 60
HAUTEUR = 40

joueur_y = 20  # (1)!

def update():
    global joueur_y  # (2)!
    if pyxel.btn(pyxel.KEY_DOWN):  # (3)!
        joueur_y += 1  # (4)!

def draw():
    pyxel.cls(1)
    pyxel.pset(10, joueur_y, 7)  # (5)!

pyxel.init(LARGEUR, HAUTEUR, title="Pixel Run", fps=60)
pyxel.run(update, draw)
```

1. La variable globale `#!py joueur_y` est créée **une seule fois**, au lancement du programme. Le joueur démarre au milieu de l'écran.

2. Sans cette ligne, Python refuserait de **modifier** la variable globale dans la fonction (essayer de l'enlever pour voir l'erreur).

3. `#!py pyxel.btn(touche)` renvoie `#!py True` si la touche est **enfoncée** au moment où l'image est calculée, `#!py False` sinon. Ici, la touche ++down++.

4. Raccourci pour `#!py joueur_y = joueur_y + 1`. Descendre, c'est **augmenter** $y$ (l'axe est orienté vers le bas).

5. Le pixel est dessiné à la position **actuelle** du joueur, qui change d'une image à l'autre.

??? info "Documentation&nbsp;: `pyxel.btn` et `pyxel.btnp`"
    `#!py pyxel.btn(key)` renvoie `#!py True` si la touche est enfoncée. `#!py pyxel.btnp(key)` renvoie `#!py True` seulement à l'image où la touche **vient d'être** pressée. Les noms des touches (`#!py pyxel.KEY_UP`, `#!py pyxel.KEY_SPACE`…) sont listés dans la [documentation de Pyxel](https://kitao.dev/pyxel/api-reference/#input), rubrique « Constantes de touches ».

<div class="sl-steps" start="4" markdown>

![](assets/pixelrun-q4.gif){ .center-img .rounded-img .pixel-img width="300" style="margin: 1rem auto" }


4. Ajouter la touche ++up++ pour faire monter le joueur.

5. Remplacer `#!py pyxel.btn` par `#!py pyxel.btnp`. Que se passe-t-il&nbsp;? Laquelle garder pour notre jeu&nbsp;?

6. Faire en sorte que le joueur ne puisse pas sortir de l'écran.

</div>

!!! info "Pourquoi éviter les variables globales&nbsp;?"
    D'habitude, on évite les variables globales&nbsp;: une fonction devrait seulement dépendre de ses **paramètres**. Mais à notre niveau, c'est la solution la plus simple.

## Le couloir, une liste

Bon, le fun est assez limité. On veut maintenant ajouter un **couloir** dans lequel le joueur doit se faufiler. Sa **hauteur** est toujours la même&nbsp;: c'est une constante `#!py TAILLE_COULOIR`. En revanche, sa **position** varie d'une colonne à l'autre.

Pour comprendre, prenons un petit écran de 8 × 7 pixels avec `#!py TAILLE_COULOIR = 3`. Les <span class="px px-mur"></span> sont les murs, les <span class="px px-couloir"></span> sont le couloir.

/// html | div.schema-couloir[data-couloir="1,1,2,3,3,2,1,1" data-hauteur="7" data-taille="3"]
///

Pour décrire ce couloir, il suffit de connaître, pour chaque colonne $x$, **la coordonnée $y$ où commence le couloir**, c'est-à-dire celle de son pixel le plus haut. On range ces coordonnées dans une liste `#!py couloir_y` de gauche à droite&nbsp;:

```python
couloir_y = [1, 1, 2, 3, 3, 2, 1, 1]
```

Par exemple, `#!py couloir_y[4]` vaut `#!py 3`&nbsp;: le couloir dans la colonne $x = 4$ commence en $y = 3$.


<div class="sl-steps" start="7" markdown>

7. Sur le schéma ci-dessus&nbsp;:

    * Combien d'éléments contient la liste `#!py couloir_y`&nbsp;? Quel est le lien avec l'écran&nbsp;?
    * Que vaut `#!py couloir_y[3]`&nbsp;? Et `#!py couloir_y[-1]`&nbsp;?
    * Exprimer, en fonction de `#!py couloir_y[x]` et de `#!py TAILLE_COULOIR`, le $y$ du **dernier** pixel du couloir dans la colonne $x$.
</div>

Pour l'**affichage** &nbsp;:

*  on remplit tout l'écran avec la couleur des murs&nbsp;: `#!py pyxel.cls(4)` par exemple&nbsp;;
* pour chaque colonne $x$, on trace un **trait vertical** de couleur 0, du premier au dernier pixel du couloir. Il y a donc **un appel à `#!py pyxel.line` par colonne**.

/// html | div.schema-couloir[data-couloir="1,1,2,3,3,2,1,1" data-hauteur="7" data-taille="3" data-appels="oui"]
///

??? info "Documentation&nbsp;: `pyxel.line`"
    `#!py pyxel.line(x1, y1, x2, y2, col)` dessine une ligne de couleur `col` de `(x1, y1)` à `(x2, y2)`, **les deux extrémités comprises**.

<div class="sl-steps" start="8" markdown>

8. Ajouter une constante `#!py TAILLE_COULOIR = 15` et une variable globale `#!py couloir_y` qui contient une liste de `#!py 10`, autant que de colonnes dans l'écran (pour l'instant, le couloir est tout plat).

    ??? tip "Indication"
        Deux possibilités&nbsp;: partir d'une liste vide et ajouter les éléments un par un avec une boucle `#!py for` et `#!py append`, ou utiliser le raccourci `#!py [10] * 4`, qui vaut `#!py [10, 10, 10, 10]`.

9. Compléter `#!py draw` pour dessiner le couloir **avant** le joueur.

    ```python
    def draw():
        pyxel.cls(4)  # tout l'écran en couleur « mur »
        for x in range(...):  # pour chaque colonne : x = 0, puis 1, puis 2…
            pyxel.line(x, ..., x, ..., 0)  # trait vertical, de couleur 0
        pyxel.pset(10, joueur_y, 7)  # le joueur
    ```

    Pourquoi faut-il dessiner le joueur **en dernier**&nbsp;?

    ![](assets/pixelrun-q9.gif){ .center-img .rounded-img .pixel-img width="300" style="margin: 1rem auto" }

10. Modifier à la main quelques valeurs de `#!py couloir_y` pour vérifier que le couloir s'affiche bien comme prévu.

    ![](assets/pixelrun-q10.gif){ .center-img .rounded-img .pixel-img width="300" style="margin: 1rem auto" }
</div>


## Faire défiler le couloir

Pour donner l'impression que le joueur avance vers la droite, on fait **défiler le couloir vers la gauche**, d'un pixel à chaque image. Avec la liste, c'est très simple&nbsp;:

* on **supprime** la première colonne (celle de gauche, qui sort de l'écran)&nbsp;: `#!py couloir_y.pop(0)`&nbsp;;
* on **ajoute** une nouvelle colonne à droite&nbsp;: `#!py couloir_y.append(...)`.

/// html | div.schema-couloir[data-couloir="1,1,2,3,3,2,1,1" data-hauteur="7" data-taille="3" data-ajout="2"]
///


<div class="sl-steps" start="11" markdown>

11. Ajouter dans `#!py update` les deux lignes qui font défiler le couloir (pour l'instant, la nouvelle colonne commence toujours en $y = 10$).

    ```python
    def update():
        ...
        couloir_y.pop(...)  # supprime la première colonne
        couloir_y.append(...)  # ajoute une nouvelle colonne à droite
    ```

    ![](assets/pixelrun-q11.gif){ .center-img .rounded-img .pixel-img width="300" style="margin: 1rem auto" }

    ??? info "Pourquoi pas de `#!py global couloir_y`&nbsp;?"
        `#!py global` n'est nécessaire que pour **remplacer** une variable globale par une nouvelle valeur (`#!py joueur_y = ...`). Ici, `#!py couloir_y` désigne toujours **la même liste**&nbsp;: `#!py pop` et `#!py append` la modifient sur place, sans la remplacer.
</div>

Où faire commencer le couloir dans la nouvelle colonne&nbsp;? Pour que le couloir soit **continu**, la nouvelle colonne doit ressembler à sa voisine de gauche, c'est-à-dire la dernière de la liste, `#!py couloir_y[-1]`. On lui ajoute donc un petit nombre au hasard&nbsp;: `#!py -1`, `#!py 0` ou `#!py 1`.

??? info "Documentation&nbsp;: `pyxel.rndi`"
    `#!py pyxel.rndi(a, b)` renvoie un **entier aléatoire** de `#!py a` à `#!py b`, **inclus**. Par exemple, `#!py pyxel.rndi(1, 6)` simule un dé.

<div class="sl-steps" start="13" markdown>

13. Ajouter à droite une colonne qui commence au même $y$ que la dernière colonne, plus ou moins 1 au hasard.

    ![](assets/pixelrun-q13.gif){ .center-img .rounded-img .pixel-img width="300" style="margin: 1rem auto" }

14. Au bout d'un moment, le couloir finit par sortir de l'écran. Quelles sont la plus petite et la plus grande valeur possible dans `#!py couloir_y`&nbsp;? Corriger le programme pour que le couloir reste toujours entièrement visible.
</div>


## Les collisions

Le joueur est toujours dans la colonne $x = 10$&nbsp;: c'est donc `#!py couloir_y[10]` qui indique où se trouve le couloir à sa hauteur. Le joueur touche un mur s'il est **au-dessus** du premier pixel du couloir, ou **en dessous** du dernier.

Sur le petit exemple, le joueur est dans la colonne $x = 2$, en $y = 4$&nbsp;:

/// html | div.schema-couloir[data-couloir="1,1,2,3,3,2,1,1" data-hauteur="7" data-taille="3" data-joueur="2,4"]
///

??? info "Documentation&nbsp;: `pyxel.text`"
    `#!py pyxel.text(x, y, s, col)` écrit la chaîne `#!py s` en couleur `col`, à partir du point `(x, y)` (coin en haut à gauche du texte).

<div class="sl-steps" start="15" markdown>

15. Sur ce schéma, le joueur est-il dans le couloir&nbsp;? Et s'il était en $y = 1$&nbsp;? En $y = 5$&nbsp;?

16. Ajouter une variable globale `#!py perdu`, qui vaut `#!py False` au départ. Dans `#!py update`, elle passe à `#!py True` quand le joueur touche un mur. Quand la partie est perdue&nbsp;:

    * `#!py update` ne fait plus rien (le couloir s'arrête, le joueur ne bouge plus)&nbsp;;
    * `#!py draw` affiche « PERDU » avec `#!py pyxel.text`.

    ![](assets/pixelrun-q16.gif){ .center-img .rounded-img .pixel-img width="300" style="margin: 1rem auto" }
</div>


## À votre sauce

Le jeu fonctionne&nbsp;! Choisissez une ou plusieurs améliorations, ou inventez-en d'autres.

* **Le score.** Afficher en haut à gauche le nombre de **secondes** passées en vie.

* **Rejouer.** Quand la partie est perdue, la touche ++r++ relance une nouvelle partie.

* **Le record.** Afficher aussi le meilleur score depuis le lancement du programme.

* **De plus en plus dur.** Au fil de la partie, le couloir rétrécit petit à petit (par exemple d'un pixel toutes les X secondes), jusqu'à une taille minimale. `#!py TAILLE_COULOIR` n'est donc plus une constante&nbsp;: elle devient une variable globale `#!py taille_couloir`.

* **Un couloir plus lisse.** Le couloir actuel fait des zigzags. Pour le lisser, on garde la direction actuelle du couloir et on la modifie à peine&nbsp;:

    ```python
    ecart = couloir_y[-1] - couloir_y[-2]  # direction actuelle
    ecart = ecart + pyxel.rndf(-0.15, 0.15)  # on tourne un tout petit peu
    couloir_y.append(couloir_y[-1] + ecart)
    ```

    `#!py pyxel.rndf(a, b)` renvoie un nombre décimal au hasard entre `#!py a` et `#!py b`. Limiter `#!py ecart` entre -1 et 1.

    ![](assets/couloir-ecart.png){ .center-img .rounded-img .pixel-img width="480" style="margin: 1.5rem auto" }

* **Des pièces à ramasser.** Des pièces apparaissent de temps en temps dans le couloir et rapportent des points. Elles sont rangées dans une deuxième liste `#!py pieces`, qui défile comme `#!py couloir_y`&nbsp;: `#!py pieces[x]` est le $y$ de la pièce de la colonne $x$, ou `#!py -1` s'il n'y en a pas.
