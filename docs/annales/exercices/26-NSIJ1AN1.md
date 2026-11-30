---
hide:
  - navigation
---

[:lucide-arrow-left: Retour aux sujets](../index.md#sujets-2026){ .retour }

# Sujet 2026 Amérique du Nord Jour 1

/// html | div.pdf-links
[:lucide-file-down: Sujet complet](../pdfs/26-NSIJ1AN1.pdf){ download="26-NSIJ1AN1.pdf" }
[:lucide-file-down: Exercice 1](../pdfs/26-NSIJ1AN1-1.pdf){ download="26-NSIJ1AN1-1.pdf" }
[:lucide-file-down: Exercice 2](../pdfs/26-NSIJ1AN1-2.pdf){ download="26-NSIJ1AN1-2.pdf" }
[:lucide-file-down: Exercice 3](../pdfs/26-NSIJ1AN1-3.pdf){ download="26-NSIJ1AN1-3.pdf" }
///


## Exercice 1 – Puissance 4 et min-max

*Cet exercice porte sur la programmation orientée objet et la récursivité.*

Le jeu puissance 4 se joue à deux joueurs dans une grille de 6 lignes et 7 colonnes. Une couleur de pion, blanc ou noir, est attribuée à chaque joueur. Les joueurs jouent à tour de rôle. Lorsque c’est à son tour de jouer, un joueur choisit une colonne dans laquelle il introduit un pion de sa couleur. La grille de jeu est placée verticalement de sorte que le pion introduit tombe dans la colonne choisie et bute soit sur le bas de la grille, soit sur un autre pion déjà placé. Le but du jeu pour chaque joueur est d’aligner au moins quatre pions de sa couleur dans n’importe quelle direction (horizontalement, verticalement, en diagonale). Le premier à y parvenir a gagné.

![](assets/26-NSIJ1AN1-1.1.svg){ .center-img }
/// caption
Figure 1. Une partie gagnée par le joueur blanc.
///

Le but de l’exercice est d’implémenter un algorithme appelé min-max permettant à un joueur d’optimiser ses chances de victoire selon un principe simple&nbsp;: à chaque coup possible du joueur, on associe un score calculé en fonction de tous les futurs coups possibles, les siens, mais aussi ceux de son adversaire. Le coup qui a le meilleur score est celui qu’il faut choisir.

Pour simuler l’ensemble des coups possibles, on utilise un arbre dont les nœuds correspondent à un coup. Chaque fils d’un nœud correspond à une possibilité de coup suivant le coup considéré.

### Partie A&nbsp;: grille de jeu et score associé

Dans la suite, les deux joueurs seront notés 1 et 2.

Pour gérer la grille de jeu, on va écrire une classe `Grille`. L’unique attribut d’un objet instance de la classe `Grille` est un tableau nommé `grille` de 6 lignes et 7 colonnes, représenté en Python par une liste de listes. Ce tableau contient des entiers qui ne peuvent prendre que trois valeurs&nbsp;: 0, 1 ou 2. La valeur 0 signifie que la case du jeu correspondante est vide. La valeur 1 qu’un pion du joueur 1 se trouve dans la case et la valeur 2 qu’un pion du joueur 2 s’y trouve. La convention de numérotation des lignes et des colonnes dans le tableau est présentée sur la figure 1.

<div class="sl-steps" markdown>

1. Écrire la méthode `__init__(self)` de la classe `Grille` qui définit l’attribut `grille` comme un tableau rempli de 0.

    //// html | div.reponse
    ```python
    def __init__(self):
        self.grille = [[0] * 7 for _ in range(6)]
    ```

    On crée une nouvelle liste pour chaque ligne. Écrire `#!py [[0] * 7] * 6` serait une erreur&nbsp;: les 6 lignes seraient la **même** liste, et placer un pion le placerait dans toutes les lignes.
    ////

2. Recopier et compléter les lignes 4, 6, 7 et 9 de la méthode `joue(self, colonne, joueur)` suivante de la classe `Grille`. Son but est de tenter de placer un pion du joueur `joueur` dans la colonne dont le numéro est `colonne`. Si le coup est possible, c’est-à-dire si la colonne ne contient pas déjà six pions, alors le pion est placé dans la grille au bon endroit et la fonction renvoie `#!py True`. Si le coup n’est pas possible, la fonction renvoie simplement `#!py False`.

    **Remarque importante**&nbsp;: la recherche d’une case où placer le pion se fait de bas en haut.

    ```python linenums="1"
    def joue(self, colonne, joueur):
        ligne = 5  # on part de la rangée la plus basse
        while ligne != -1 and self.grille[ligne][colonne] != 0:
            ligne = ...
        if ligne != -1:
            self.grille[ligne][colonne] = ...
            return ...
        else:
            return ...
    ```

    //// html | div.reponse
    ```python linenums="1"
    def joue(self, colonne, joueur):
        ligne = 5  # on part de la rangée la plus basse
        while ligne != -1 and self.grille[ligne][colonne] != 0:
            ligne = ligne - 1
        if ligne != -1:
            self.grille[ligne][colonne] = joueur
            return True
        else:
            return False
    ```
    ////

</div>

Voici un exemple de tableau représentant la grille de jeu obtenue à la fin du troisième coup&nbsp;:

```python
[[0, 0, 0, 0, 0, 0, 0],
 [0, 0, 0, 0, 0, 0, 0],
 [0, 0, 0, 0, 0, 0, 0],
 [0, 0, 0, 0, 0, 0, 0],
 [0, 0, 0, 1, 0, 0, 0],
 [0, 0, 1, 2, 0, 0, 0]]
```

<div class="sl-steps" start="3" markdown>

3. Écrire le code Python nécessaire pour créer cette grille de jeu en utilisant uniquement les méthodes de la classe `Grille`. Elle sera stockée dans une variable `jeu1`.

    //// html | div.reponse
    ```python
    jeu1 = Grille()
    jeu1.joue(2, 1)  # 1er coup : joueur 1, colonne 2
    jeu1.joue(3, 2)  # 2e coup : joueur 2, colonne 3
    jeu1.joue(3, 1)  # 3e coup : joueur 1, colonne 3 (au-dessus du pion du joueur 2)
    ```
    ////

</div>

À présent, on va écrire une méthode de la classe `Grille` qui associe à une grille un score en fonction des pions déjà placés.

On suppose qu’on a déjà écrit une fonction `valeur_case(ligne, colonne)` qui renvoie le nombre d’alignements de quatre cases contenant la case `(ligne, colonne)`. Par exemple, l’appel `valeur_case(0, 1)` renvoie 4. En effet, il y a quatre alignements de quatre cases qui contiennent la case `(0, 1)` et qui sont représentés à la figure 2.

![](assets/26-NSIJ1AN1-1.2.svg){ .center-img }
/// caption
Figure 2. Alignements contenant la case (0, 1).
///

Le score d’une grille est calculé en additionnant les valeurs de toutes les cases occupées par un pion du joueur 2 et en soustrayant les valeurs de toutes les cases occupées par un pion du joueur 1, la valeur d’une case étant obtenue à l’aide de la fonction `valeur_case`.

<div class="sl-steps" start="4" markdown>

4. Donner le score associé à la grille de jeu `jeu1` donnée à la question 3 en expliquant bien le calcul effectué.

    //// html | div.reponse
    On compte, pour chaque pion, les alignements de quatre cases qui le contiennent&nbsp;:

    * case (5, 3), joueur 2&nbsp;: 4 horizontaux, 1 vertical, 1 sur chaque diagonale, soit **7**&nbsp;;
    * case (5, 2), joueur 1&nbsp;: 3 horizontaux, 1 vertical, 0 sur la diagonale descendante, 1 sur l’autre, soit **5**&nbsp;;
    * case (4, 3), joueur 1&nbsp;: 4 horizontaux, 2 verticaux, 2 sur chaque diagonale, soit **10**.

    Le score vaut donc $7 - 5 - 10 = -8$.
    ////

5. Écrire la méthode `score(self)` qui renvoie le score associé à la grille de jeu représentée par l’objet.

    //// html | div.reponse
    ```python
    def score(self):
        s = 0
        for ligne in range(6):
            for colonne in range(7):
                if self.grille[ligne][colonne] == 2:
                    s = s + valeur_case(ligne, colonne)
                elif self.grille[ligne][colonne] == 1:
                    s = s - valeur_case(ligne, colonne)
        return s
    ```
    ////

</div>

### Partie B&nbsp;: algorithme min-max et création de l’arbre de coups

Dans la suite, on associe un arbre de coups à un joueur et à une grille de jeu. Il permet de simuler tous les coups possibles pour le joueur et son adversaire et de calculer les scores associés à chaque coup en respectant l’algorithme min-max décrit ci-dessous&nbsp;:

* on ne calcule qu’un nombre maximum donné de coups à l’avance. On note `niveau_max` ce nombre qui correspond donc au niveau de profondeur maximale atteint par l’arbre, avec la convention que sa racine est au niveau 0. `niveau_max` est une valeur qu’on considérera comme une constante accessible en tant que variable globale&nbsp;;
* si un nœud correspond à un coup gagnant pour un des deux joueurs, son score est égal à $-(100 + 10 \times (niveau\_max - niveau))$ pour le joueur 1 et $100 + 10 \times (niveau\_max - niveau)$ pour le joueur 2, où `niveau` désigne le niveau de profondeur du nœud dans l’arbre de coups&nbsp;;
* si un nœud se trouve au niveau `niveau_max`, son score est égal au score de la grille de jeu, calculé grâce à la méthode `score` écrite dans la partie A&nbsp;;
* enfin, dans tous les autres cas, le score d’un nœud est le minimum des scores de ses fils s’il s’agit d’un coup du joueur 1 et le maximum des scores de ses fils s’il s’agit d’un coup du joueur 2.

Afin d’optimiser ses chances de victoire, quand c’est à son tour de jouer, le joueur 1 doit choisir le nœud de niveau 1 correspondant au coup ayant le score le plus petit tandis qu’à son tour, le joueur 2 doit choisir le coup ayant le score le plus grand.

Pour construire l’arbre de coups, on va utiliser une classe `Noeud`.

Une instance de la classe `Noeud` a trois attributs&nbsp;:

* `colonne` qui vaut soit `#!py -1`, soit le numéro de la colonne où le coup est joué, de 0 à 6&nbsp;;
* `score` qui correspond au score associé au coup&nbsp;;
* `suivants` qui est la liste de ses nœuds fils.

La racine d’un arbre de coups est un nœud ne représentant pas un coup, son attribut `colonne` est initialisé à `#!py -1`, ses fils représentent tous les premiers coups possibles pour le joueur 1.

![](assets/26-NSIJ1AN1-1.3.svg){ .center-img }
/// caption
Figure 3. Schéma partiel de l’arbre de coups avec `niveau_max = 2` où l’on a indiqué la valeur de l’attribut `colonne`.
///

<div class="sl-steps" start="6" markdown>

6. Compléter la méthode `__init__(self, colonne)` de la classe `Noeud` permettant de créer un nœud de l’arbre symbolisant un coup joué dans la colonne `colonne` avec un score nul et aucun nœud fils.

    ```python linenums="1"
    class Noeud:
        def __init__(self, colonne):
            ...
            ...
            ...
    ```

    //// html | div.reponse
    ```python linenums="1"
    class Noeud:
        def __init__(self, colonne):
            self.colonne = colonne
            self.score = 0
            self.suivants = []
    ```
    ////

7. Écrire une méthode `colonne_score_min` de la classe `Noeud` qui renvoie le couple `(colonne, score)` correspondant au numéro de la colonne et au score d’un des fils du nœud pour lequel le score est le plus petit. On suppose que le nœud a au moins un fils.

    //// html | div.reponse
    ```python
    def colonne_score_min(self):
        meilleur = self.suivants[0]
        for fils in self.suivants:
            if fils.score < meilleur.score:
                meilleur = fils
        return (meilleur.colonne, meilleur.score)
    ```
    ////

</div>

On suppose dans la suite qu’on a écrit de même une méthode `colonne_score_max` qui renvoie un couple `(colonne, score)` correspondant au numéro de la colonne et au score d’un des fils du nœud pour lequel le score est le plus grand.

On suppose qu’on a ajouté les méthodes suivantes à la classe `Grille`&nbsp;:

* `gagnant(self)` renvoyant le numéro du joueur gagnant (1 ou 2) s’il existe un alignement de quatre de ses pions dans la grille représentée par l’objet, ou 0 s’il n’y a aucun gagnant. On suppose qu’il ne peut y avoir qu’un gagnant&nbsp;;
* `copie_grille(self)` renvoyant une grille de jeu, copie exacte de la grille représentée par l’objet. Ainsi, si on modifie une copie de la grille, la grille n’est pas modifiée.

<div class="sl-steps" start="8" markdown>

8. Recopier et compléter le code de la méthode `calcule_score(self, niveau, joueur, grille)` de la classe `Noeud` suivante, qui attribue un score au nœud représenté par l’objet conformément à l’algorithme min-max décrit plus haut. `niveau` est le niveau de profondeur du nœud dans l’arbre de coups. `joueur` est le numéro du joueur dont le nœud représente le coup. `grille` est un objet `Grille` représentant le jeu juste après que le coup correspondant au nœud a été joué.

    ```python linenums="1"
    def calcule_score(self, niveau, joueur, grille):
        g = grille.gagnant()
        if g == 1:
            self.score = ...
        elif g == 2:
            self.score = ...
        elif niveau == niveau_max:
            self.score = ...
        else:
            for colonne in range(7):
                grille2 = grille.copie_grille()
                if grille2.joue(colonne, joueur):
                    nouveau_noeud = ...
                    self.suivants.append(...)
                    nouveau_noeud.calcule_score(...)
            if joueur == 1:
                self.score = ...
            else:
                self.score = ...
    ```

    //// html | div.reponse
    ```python linenums="1"
    def calcule_score(self, niveau, joueur, grille):
        g = grille.gagnant()
        if g == 1:
            self.score = -(100 + 10 * (niveau_max - niveau))
        elif g == 2:
            self.score = 100 + 10 * (niveau_max - niveau)
        elif niveau == niveau_max:
            self.score = grille.score()
        else:
            for colonne in range(7):
                grille2 = grille.copie_grille()
                if grille2.joue(colonne, joueur):
                    nouveau_noeud = Noeud(colonne)
                    self.suivants.append(nouveau_noeud)
                    nouveau_noeud.calcule_score(niveau + 1, 3 - joueur, grille2)
            if joueur == 1:
                self.score = self.colonne_score_min()[1]
            else:
                self.score = self.colonne_score_max()[1]
    ```

    À la ligne 12, les fils sont joués par `joueur`&nbsp;: c’est donc le joueur des **fils** du nœud, et leurs propres fils sont joués par l’adversaire, `3 - joueur` (1 devient 2, 2 devient 1). Le joueur 1 cherche le score le plus petit, d’où le minimum des fils, et le joueur 2 le plus grand.
    ////

9. Indiquer pourquoi il n’est pas réaliste d’utiliser cet algorithme pour explorer l’ensemble des parties, ce qui correspond à la valeur 42 pour `niveau_max`.

    //// html | div.reponse
    Chaque nœud a jusqu’à 7 fils&nbsp;: l’arbre peut compter de l’ordre de $7^{42}$ nœuds, soit plus de $10^{35}$. Le nombre de nœuds croît exponentiellement avec `niveau_max`&nbsp;: ni le temps de calcul ni la mémoire ne permettent de construire un tel arbre.
    ////

</div>

### Partie C&nbsp;: choix du meilleur coup à jouer

<div class="sl-steps" start="10" markdown>

10. Utiliser les fonctions précédentes et la classe `Noeud` afin d’écrire une fonction `choisit_coup(grille, joueur)` prenant en arguments une grille de jeu et le numéro d’un joueur et renvoyant le numéro de la colonne où devrait jouer le joueur pour optimiser ses chances de victoire selon le principe de l’algorithme min-max.

    //// html | div.reponse
    ```python
    def choisit_coup(grille, joueur):
        racine = Noeud(-1)
        racine.calcule_score(0, joueur, grille)  # les fils de la racine sont les coups de joueur
        if joueur == 1:
            return racine.colonne_score_min()[0]
        else:
            return racine.colonne_score_max()[0]
    ```
    ////

</div>

## Exercice 2 – Réseau Gamerzz

*Cet exercice porte sur l’architecture matérielle (réseau), les structures de données et la programmation orientée objet.*

Voici un schéma du réseau de l’entreprise Gamerzz, qui propose à ses clients&nbsp;:

* une salle pour jouer à des jeux vidéos en ligne (Salle Gaming Online)&nbsp;;
* une autre pour jouer en réalité virtuelle (Salle Gaming VR)&nbsp;;
* un site pour réserver, organiser des évènements et gérer les classements des joueurs en réalité virtuelle.

![](assets/26-NSIJ1AN1-2.1.svg){ .center-img }
/// caption
Figure 1. Réseau de l’entreprise Gamerzz.
///

On y a fait figurer les différents sous-réseaux qui la composent en donnant leur notation CIDR.

La notation `a.b.c.d/n`, appelée notation CIDR (*Classless Inter Domain Routing*), signifie que les `n` premiers bits à gauche de l’adresse IP représentent la partie «&nbsp;réseau&nbsp;», les bits à droite qui suivent représentent la partie «&nbsp;machine&nbsp;». L’adresse IPv4 dont tous les bits de la partie «&nbsp;machine&nbsp;» sont à 0 est appelée «&nbsp;adresse du réseau&nbsp;». L’adresse IPv4 dont tous les bits de la partie «&nbsp;machine&nbsp;» sont à 1 est appelée «&nbsp;adresse de diffusion&nbsp;», les autres adresses peuvent être attribuées à des machines telles que des routeurs, des serveurs ou des ordinateurs.

<div class="sl-steps" markdown>

1. Donner le nombre d’adresses IP qui peuvent être attribuées à des machines dans le réseau «&nbsp;Administration&nbsp;», ainsi qu’une adresse possible pour le routeur E.

    //// html | div.reponse
    Le réseau Administration est `10.42.0.80/29`&nbsp;: il reste $32 - 29 = 3$ bits pour la partie machine, soit $2^3 = 8$ adresses. En retirant l’adresse du réseau (`10.42.0.80`) et l’adresse de diffusion (`10.42.0.87`), **6 adresses** peuvent être attribuées, de `10.42.0.81` à `10.42.0.86`.

    Le routeur E peut par exemple avoir l’adresse `10.42.0.81`.
    ////

</div>

Des tentatives de téléchargements non autorisés sont détectées depuis l’IP `10.42.0.70`.

<div class="sl-steps" start="2" markdown>

2. Indiquer dans quel réseau se situe la machine correspondante.

    //// html | div.reponse
    Le réseau Salle Gaming Online `10.42.0.64/28` contient les $2^4 = 16$ adresses de `10.42.0.64` à `10.42.0.79`. La machine `10.42.0.70` se trouve donc dans le réseau **Salle Gaming Online**.
    ////

</div>

Les réseaux qui interconnectent les routeurs sont en /30 ce qui permet d’attribuer une adresse à exactement deux machines, les deux autres adresses étant l’adresse de réseau et l’adresse de diffusion. On choisit, sur un tel réseau, d’attribuer les adresses IP des routeurs dans le même ordre que celui des lettres qui les désignent sur la figure 1.

<div class="sl-steps" start="3" markdown>

3. Donner les adresses IP attribuées, selon ce principe, aux routeurs C et F dans le réseau `10.42.0.16/30`, ainsi que les adresses IP attribuées aux routeurs C et D dans le réseau `10.42.0.12/30`.

    //// html | div.reponse
    * Réseau `10.42.0.16/30` (adresses `.16` à `.19`)&nbsp;: C reçoit `10.42.0.17` et F reçoit `10.42.0.18`.
    * Réseau `10.42.0.12/30` (adresses `.12` à `.15`)&nbsp;: C reçoit `10.42.0.13` et D reçoit `10.42.0.14`.
    ////

</div>

On choisit de configurer les routeurs suivant le protocole RIP. Le protocole RIP permet de minimiser le nombre de routeurs traversés par les paquets. Voici alors la table de routage du routeur B&nbsp;:

<div class="center-table" markdown>
| Réseau | Passerelle | Nombre de sauts |
|:---:|:---:|:---:|
| DMZ | connecté | 0 |
| Gaming Online | 10.42.0.2 | 1 |
| Internet | 10.42.0.33 | 1 |
| Gaming VR | 10.42.0.2 | 2 |
| Administration | 10.42.0.10 | 1 |
| Application | 10.42.0.6 | 1 |
| SGBD | 10.42.0.6 | 2 |
</div>

<div class="sl-steps" start="4" markdown>

4. Donner une table possible pour le routeur C, en suivant le protocole RIP.

    //// html | div.reponse
    D’après la table de B, sur le réseau `10.42.0.0/30` B a l’adresse `10.42.0.1` et C l’adresse `10.42.0.2`. D’après la question 3, D a l’adresse `10.42.0.14` et F l’adresse `10.42.0.18`.

    /// html | div.center-table
    | Réseau | Passerelle | Nombre de sauts |
    |:---:|:---:|:---:|
    | Gaming Online | connecté | 0 |
    | Gaming VR | 10.42.0.18 | 1 |
    | DMZ | 10.42.0.1 | 1 |
    | Internet | 10.42.0.1 | 2 |
    | Administration | 10.42.0.1 | 2 |
    | Application | 10.42.0.14 | 1 |
    | SGBD | 10.42.0.14 | 2 |
    ///

    Pour Administration, on peut aussi passer par D (`10.42.0.14`), avec le même nombre de sauts.
    ////

</div>

On indique en figure 2 les débits des liaisons entre routeurs.

![](assets/26-NSIJ1AN1-2.2.svg){ .center-img }
/// caption
Figure 2. Débits des liaisons.
///

On précise que&nbsp;:

* le coût d’une liaison est donné par $\dfrac{10^{10}}{d}$ où $d$ est le débit de la liaison en bits par seconde&nbsp;;
* le protocole OSPF fait transiter les informations de routeur en routeur en minimisant le coût total de leur acheminement.

<div class="sl-steps" start="5" markdown>

5. Donner, pour chaque débit présent en figure 2, le coût de la liaison.

    //// html | div.reponse
    /// html | div.center-table
    | Débit | $d$ (bit/s) | Coût |
    |:---:|:---:|:---:|
    | 10 Gb/s | $10^{10}$ | 1 |
    | 1 Gb/s | $10^9$ | 10 |
    | 100 Mb/s | $10^8$ | 100 |
    ///
    ////

6. Une information venue d’un client extérieur, par exemple depuis Internet, est acheminée vers le réseau «&nbsp;Application&nbsp;» pour être traitée. Donner un des ordres possibles des routeurs par lesquels cette information transite à partir du routeur A en suivant le protocole OSPF.

    //// html | div.reponse
    Le chemin direct A → B → D coûte $1 + 100 = 101$. Il vaut mieux contourner la liaison lente B–D&nbsp;:

    * A → B → C → D&nbsp;: coût $1 + 10 + 1 = 12$&nbsp;;
    * A → B → E → D&nbsp;: coût $1 + 10 + 1 = 12$.

    Un ordre possible est donc **A, B, C, D** (ou A, B, E, D, de même coût).
    ////

</div>

On s’intéresse désormais à la gestion des paquets TCP par un routeur.

<div class="sl-steps" start="7" markdown>

7. Rappeler si les données d’un segment TCP sont contenues dans un paquet IP, ou bien si les données d’un paquet IP sont contenues dans un segment TCP.

    //// html | div.reponse
    C’est le **segment TCP qui est contenu dans un paquet IP**&nbsp;: la couche transport (TCP) est encapsulée dans la couche réseau (IP).
    ////

</div>

Lorsqu’un routeur reçoit un paquet TCP, il le place dans une file d’attente avant de pouvoir le transmettre.

<div class="sl-steps" start="8" markdown>

8. Expliquer pourquoi il est plus intéressant dans ce cas précis d’utiliser une file plutôt qu’une pile.

    //// html | div.reponse
    Une file transmet les paquets dans leur **ordre d’arrivée** (premier entré, premier sorti). Avec une pile, le dernier paquet arrivé serait transmis en premier&nbsp;: tant que de nouveaux paquets arrivent, les plus anciens resteraient bloqués au fond de la pile et pourraient attendre indéfiniment.
    ////

</div>

On modélise les files en Python à l’aide des fonctions suivantes&nbsp;:

* `cree_file`&nbsp;: renvoie une file vide&nbsp;;
* `est_vide`&nbsp;: renvoie le booléen indiquant si la file `f` passée en paramètre est vide&nbsp;;
* `enfile`&nbsp;: prend en paramètres une file `f` et un élément `x` et ajoute `x` dans `f`&nbsp;;
* `defile`&nbsp;: prend en paramètre une file `f` non vide et supprime l’élément de `f` le plus anciennement ajouté et renvoie sa valeur.

On a par exemple&nbsp;:

```pycon
>>> f = cree_file()
>>> est_vide(f)
True
>>> enfile(f, 0)
>>> enfile(f, 1)
>>> f
| 1 | 0 <- tête
>>> defile(f)
0
>>> f
| 1 <- tête
```

Il arrive qu’un routeur ne puisse pas transmettre l’ensemble des paquets qu’il reçoit, par exemple, si les émetteurs sont très actifs. Dans ce cas, le routeur va ignorer certains paquets.

L’une des démarches utilisées consiste à limiter la taille de la file. Si la file n’a pas atteint sa taille maximale, les paquets reçus sont enfilés. Par contre, si la taille maximale est atteinte, tous les nouveaux paquets reçus sont ignorés. Lorsqu’un paquet est transmis par le routeur, il est défilé.

Cette méthode est appelée *drop tail* en anglais. Un routeur suivant cet algorithme est donc paramétré avec une taille maximale de file `t_max` et il doit garder trace, à chaque instant, de la file `f` contenant les paquets à transmettre et de la taille `t` de celle-ci.

On considère la classe `Routeur_DROP_TAIL` dont on fournit ci-dessous une partie du code.

```python linenums="1"
class Routeur_DROP_TAIL:
    def __init__(..., ...):
        self.f = ...
        self.t_max = ...
        self.t = ...
```

<div class="sl-steps" start="9" markdown>

9. Recopier et compléter la méthode `__init__`.

    //// html | div.reponse
    ```python linenums="1"
    class Routeur_DROP_TAIL:
        def __init__(self, t_max):
            self.f = cree_file()
            self.t_max = t_max
            self.t = 0
    ```
    ////

</div>

La méthode `recoit` de la classe `Routeur_DROP_TAIL` prend en paramètre un paquet `p`. Cette méthode renvoie `#!py True` si le paquet est accepté, `#!py False` dans le cas contraire. On rappelle qu’un paquet est accepté si la taille de la file au moment de sa réception est strictement inférieure à la taille maximale. Dans ce cas le paquet est enfilé.

<div class="sl-steps" start="10" markdown>

10. Recopier et compléter la méthode `recoit` proposée ci-dessous&nbsp;:

    ```python linenums="1"
    def recoit(self, p):
        if ...:
            enfile(..., ...)
            self.t = ...
            return ...
        return ...
    ```

    //// html | div.reponse
    ```python linenums="1"
    def recoit(self, p):
        if self.t < self.t_max:
            enfile(self.f, p)
            self.t = self.t + 1
            return True
        return False
    ```
    ////

</div>

La démarche décrite ci-dessus a pour désavantage d’ignorer indifféremment tous les paquets lorsque la taille maximale de la file est atteinte. Elle peut entraîner un ralentissement général des transmissions car tous les émetteurs vont ralentir leur rythme d’envoi de paquets en même temps.

Pour pallier ce problème, on se propose d’adopter la démarche suivante lors de la réception d’un paquet&nbsp;:

* si la taille actuelle de la file est strictement inférieure à une taille minimale `t_min`, le paquet est accepté&nbsp;;
* si elle est supérieure ou égale à `t_min` mais strictement inférieure à une taille maximale `t_max`, le paquet est rejeté aléatoirement&nbsp;;
* si elle est supérieure ou égale à `t_max`, le paquet est rejeté.

On modélise cette démarche par un objet de la classe `Routeur_ALEA` possédant quatre attributs&nbsp;:

* la file d’attente `f` manipulable par les fonctions décrites plus haut. Cette file est vide initialement&nbsp;;
* la taille minimale `t_min` (nombre entier positif)&nbsp;;
* la taille maximale `t_max` (nombre entier positif)&nbsp;;
* la taille actuelle de la file `t` (nombre entier positif, initialement nul).

La classe `Routeur_ALEA` possède aussi une méthode `tirage_au_sort` qui renvoie un booléen au hasard. Ainsi, l’expression `self.tirage_au_sort()` renverra aléatoirement `#!py True` ou `#!py False`.

La méthode `recoit` de la classe `Routeur_ALEA` prend en paramètre un paquet `p`. Cette méthode met en œuvre la démarche décrite ci-dessus et renvoie `#!py True` si le paquet est accepté, `#!py False` dans le cas contraire.

<div class="sl-steps" start="11" markdown>

11. Recopier et compléter la méthode `recoit` proposée ci-dessous&nbsp;:

    ```python linenums="1"
    def recoit(self, p):
        if ... < ...:
            enfile(self.f, p)
            self.t = ...
            return ...
        elif ... <= ... < ...:
            if self.tirage_au_sort():
                enfile(self.f, p)
                self.t = ...
                return ...
        return ...
    ```

    //// html | div.reponse
    ```python linenums="1"
    def recoit(self, p):
        if self.t < self.t_min:
            enfile(self.f, p)
            self.t = self.t + 1
            return True
        elif self.t_min <= self.t < self.t_max:
            if self.tirage_au_sort():
                enfile(self.f, p)
                self.t = self.t + 1
                return True
        return False
    ```
    ////

</div>

## Exercice 3 – Immeubles avec vue sur mer

*Cet exercice porte sur la récursivité, la programmation dynamique et les bases de données.*

Les deux parties de l’exercice sont indépendantes.

### Partie A

Dans cette partie, on s’intéresse à la gestion des immeubles par une agence immobilière.

On pourra utiliser les clauses du langage SQL pour&nbsp;:

* construire des requêtes d’interrogation à l’aide de `#!sql SELECT`, `#!sql FROM`, `#!sql WHERE` (avec les opérateurs logiques `#!sql AND` et `#!sql OR`), `#!sql JOIN ... ON`&nbsp;;
* construire des requêtes d’insertion et de mise à jour à l’aide de `#!sql UPDATE`, `#!sql INSERT` et `#!sql DELETE`&nbsp;;
* affiner les recherches à l’aide de `#!sql DISTINCT` et `#!sql ORDER BY`.

On considère une base de données composée des deux tables suivantes&nbsp;:

* `#!sql immeuble`&nbsp;:
    * `id_immeuble` est un numéro identifiant l’immeuble&nbsp;;
    * `nb_etage_immeuble` est le nombre d’étages de l’immeuble&nbsp;;
    * `numero_immeuble` est le numéro de l’immeuble dans la rue&nbsp;;
    * `rue_immeuble` est le nom de la rue dans laquelle se trouve l’immeuble.
* `#!sql appartement`&nbsp;:
    * `id_appart` est un numéro identifiant l’appartement&nbsp;;
    * `etage_appart` est l’étage où se trouve l’appartement&nbsp;;
    * `prix_appart` est le prix de l’appartement&nbsp;;
    * `id_immeuble` est le numéro de l’identifiant de l’immeuble dans lequel se trouve l’appartement.

Le schéma relationnel de la base de données est donné en figure 1, avec la convention que les attributs formant une clé primaire sont soulignés tandis que ceux d’une clé étrangère sont précédés d’un croisillon (symbole #) avec une flèche vers l’attribut référencé.

![](assets/26-NSIJ1AN1-3.1.svg){ .center-img }
/// caption
Figure 1. Schéma de la base de données.
///

Dans toute la suite, pour simplifier, l’appartement d’identifiant 603 sera désigné simplement par «&nbsp;appartement 603&nbsp;» et l’immeuble d’identifiant 16 sera désigné par «&nbsp;immeuble 16&nbsp;».

<div class="sl-steps" markdown>

1. Expliquer pourquoi le numéro d’un immeuble dans la rue n’a pas été choisi comme clé primaire de la relation `#!sql immeuble`.

    //// html | div.reponse
    Une clé primaire doit identifier chaque immeuble de façon **unique**. Or deux immeubles situés dans des rues différentes peuvent avoir le même numéro (par exemple le 13 de deux rues différentes).
    ////

2. Donner une requête qui renvoie les identifiants des immeubles de la rue `#!sql 'la mer'` ordonnés dans l’ordre croissant d’identifiants.

    //// html | div.reponse
    ```sql
    SELECT id_immeuble
    FROM immeuble
    WHERE rue_immeuble = 'la mer'
    ORDER BY id_immeuble;
    ```
    ////

3. Donner une requête qui renvoie les identifiants des appartements de l’immeuble 16 et qui se trouvent au moins au 5^e^ étage.

    //// html | div.reponse
    ```sql
    SELECT id_appart
    FROM appartement
    WHERE id_immeuble = 16 AND etage_appart >= 5;
    ```
    ////

</div>

L’immeuble 16 vient d’être détruit. On souhaite effacer les données concernant cet immeuble. On commence par la requête suivante&nbsp;:

```sql
DELETE FROM immeuble WHERE id_immeuble = 16;
```

<div class="sl-steps" start="4" markdown>

4. Expliquer pourquoi cette requête risque de rompre l’intégrité de la base de données.

    //// html | div.reponse
    Les appartements de l’immeuble 16 font référence à cet immeuble par leur clé étrangère `id_immeuble`. Supprimer l’immeuble laisserait ces appartements pointer vers un immeuble qui n’existe plus&nbsp;: la **contrainte de référence** serait violée (le SGBD refuse d’ailleurs la requête). Il faut d’abord supprimer les appartements de l’immeuble 16.
    ////

</div>

Suite à la construction d’un immeuble, on souhaite mettre à jour la table `#!sql immeuble`.

<div class="sl-steps" start="5" markdown>

5. Donner une requête qui ajoute un immeuble de 6 étages, situé au numéro 13 de la rue `#!sql 'Turing'` en lui conférant l’identifiant 140.

    //// html | div.reponse
    ```sql
    INSERT INTO immeuble (id_immeuble, nb_etage_immeuble, numero_immeuble, rue_immeuble)
    VALUES (140, 6, 13, 'Turing');
    ```
    ////

</div>

Suite à la démolition d’un immeuble, l’appartement 603 a maintenant la vue sur la mer et son prix a doublé.

<div class="sl-steps" start="6" markdown>

6. Donner une requête qui modifie en conséquence le prix de cet appartement.

    //// html | div.reponse
    ```sql
    UPDATE appartement
    SET prix_appart = prix_appart * 2
    WHERE id_appart = 603;
    ```
    ////

</div>

La fonction d’agrégation `#!sql MAX` permet d’obtenir la plus grande valeur d’un attribut.

Par exemple, la requête suivante renvoie le nombre maximal d’étages des immeubles dont l’identifiant est inférieur ou égal à 23&nbsp;:

```sql
SELECT MAX(nb_etage_immeuble) FROM immeuble
WHERE id_immeuble <= 23;
```

<div class="sl-steps" start="7" markdown>

7. Donner une requête qui renvoie le prix maximal d’un appartement situé dans un immeuble de la rue `#!sql 'la mer'`.

    //// html | div.reponse
    ```sql
    SELECT MAX(prix_appart)
    FROM appartement
    JOIN immeuble ON appartement.id_immeuble = immeuble.id_immeuble
    WHERE rue_immeuble = 'la mer';
    ```
    ////

</div>

### Partie B

On considère une route perpendiculaire à la mer et des immeubles construits le long de cette route. On dit qu’un immeuble, d’un certain nombre d’étages, bénéficie d’une vue sur la mer lorsque les immeubles situés entre lui et la mer ont moins d’étages que lui. On souhaite que les immeubles de la rue aient tous au moins un appartement avec vue sur mer en détruisant le moins d’immeubles possible.

Pour résoudre ce problème, on considère la liste des nombres d’étages de chaque immeuble de cette rue, en partant de la mer&nbsp;: il s’agit de trouver ce qu’on appelle une sous-séquence strictement croissante de longueur maximale de cette liste.

Une **sous-séquence** d’une liste est une suite d’éléments obtenue en supprimant certains éléments, éventuellement aucun, de la liste d’origine sans changer l’ordre des éléments restants.

Exemples&nbsp;: pour la liste `#!py L1 = [10, 22, 9, 33, 21, 50, 41, 60]`, les listes `#!py [22, 9, 50]`, `#!py [10, 22]` ou `#!py [33]` sont des sous-séquences.

La **longueur** d’une sous-séquence est son nombre d’éléments.

On appelle **sous-séquence strictement croissante** d’une liste une sous-séquence telle que chaque élément est strictement supérieur au précédent.

Exemples&nbsp;: pour la liste `L1` précédente,

* `#!py [10]` est une sous-séquence strictement croissante de longueur 1&nbsp;;
* `#!py [9, 33]` est une sous-séquence strictement croissante de longueur 2&nbsp;;
* `#!py [10, 22, 33, 50, 60]` est une sous-séquence strictement croissante de longueur maximale de `L1`&nbsp;; elle est de longueur 5.

Pour les questions suivantes, on définit la liste `#!py L2 = [3, 1, 8, 2, 5]`.

<div class="sl-steps" start="8" markdown>

8. Donner toutes les sous-séquences strictement croissantes de longueur 2 de la liste `L2`.

    //// html | div.reponse
    `#!py [3, 8]`, `#!py [3, 5]`, `#!py [1, 8]`, `#!py [1, 2]`, `#!py [1, 5]` et `#!py [2, 5]`.
    ////

9. Déterminer la plus longue sous-séquence strictement croissante de la liste `L2`.

    //// html | div.reponse
    `#!py [1, 2, 5]`, de longueur 3. Aucune sous-séquence de longueur 4 n’est strictement croissante.
    ////

10. Écrire une fonction `est_strict_croissante` qui prend en paramètre une liste `seq` et renvoie `#!py True` si la liste est strictement croissante, `#!py False` sinon.

    //// html | div.reponse
    ```python
    def est_strict_croissante(seq):
        for i in range(len(seq) - 1):
            if seq[i] >= seq[i + 1]:
                return False
        return True
    ```
    ////

</div>

#### Récursivité

On cherche à écrire une fonction récursive qui renvoie la longueur d’une plus longue sous-séquence strictement croissante (llsc) d’un tableau donné en paramètre. La fonction `llsc_rec` réalise ce calcul à l’aide d’une fonction auxiliaire appelée `llsc_fin`.

Principe&nbsp;:

* pour chaque élément du tableau, on considère deux possibilités&nbsp;: l’inclure ou non dans la sous-séquence&nbsp;;
* l’appel de la fonction auxiliaire `llsc_fin(i)` donne la longueur maximale d’une sous-séquence strictement croissante se terminant à l’indice `i` du tableau.

<div class="sl-steps" start="11" markdown>

11. Recopier et compléter les lignes 2, 3 et 6 de la fonction `llsc_fin`.

    ```python linenums="1"
    def llsc_fin(tab, i):
        if ...:
            return ...
        max_len = 1
        for j in range(i):
            if tab[j] < ...:
                max_len = max(max_len, llsc_fin(tab, j) + 1)
        return max_len

    def llsc_rec(tab):
        n = len(tab)
        return max([llsc_fin(tab, i) for i in range(n)])
    ```

    //// html | div.reponse
    ```python linenums="1"
    def llsc_fin(tab, i):
        if i == 0:
            return 1
        max_len = 1
        for j in range(i):
            if tab[j] < tab[i]:
                max_len = max(max_len, llsc_fin(tab, j) + 1)
        return max_len
    ```

    Une sous-séquence qui se termine à l’indice 0 ne contient que `tab[0]`&nbsp;: sa longueur est 1. Sinon, on prolonge par `tab[i]` les sous-séquences qui se terminent sur un élément `tab[j]` plus petit.
    ////

</div>

#### Programmation dynamique

Afin de résoudre le même problème, cette fois-ci on utilise la programmation dynamique. On cherche à écrire la fonction `llsc_dyn`.

Principe&nbsp;:

* on crée une liste `dyn` telle que `dyn[i]` contient la longueur d’une plus longue sous-séquence strictement croissante se terminant à l’indice `i`&nbsp;;
* pour chaque `i`, on parcourt les indices `j < i` et si `tab[j] < tab[i]`, on met à jour `dyn[i]`.

<div class="sl-steps" start="12" markdown>

12. Recopier et compléter les lignes 7 et 8 de la fonction `llsc_dyn`. On pourra utiliser la fonction native de Python `max` qui renvoie le maximum des valeurs données en paramètres.

    ```python linenums="1"
    def llsc_dyn(tab):
        n = len(tab)
        dyn = [1] * n
        for i in range(1, n):
            for j in range(i):
                if tab[j] < tab[i]:
                    dyn[i] = max(..., ...)
        return ...
    ```

    //// html | div.reponse
    ```python linenums="1"
    def llsc_dyn(tab):
        n = len(tab)
        dyn = [1] * n
        for i in range(1, n):
            for j in range(i):
                if tab[j] < tab[i]:
                    dyn[i] = max(dyn[i], dyn[j] + 1)
        return max(dyn)
    ```
    ////

13. Citer un avantage de cette implémentation par rapport à l’implémentation récursive.

    //// html | div.reponse
    Chaque valeur `dyn[j]` n’est calculée **qu’une seule fois** puis réutilisée, alors que la version récursive recalcule `llsc_fin(tab, j)` de très nombreuses fois. La version dynamique fait environ $n^2$ opérations, contre un nombre d’appels exponentiel pour la version récursive.
    ////

</div>
