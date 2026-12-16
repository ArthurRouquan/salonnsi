---
hide:
  - navigation
---

[:lucide-arrow-left: Retour aux sujets](../index.md#sujets-2024){ .retour }

# Sujet zéro 2024 B

/// html | div.pdf-links
[:lucide-file-down: Sujet complet](../pdfs/24-NSI-SUJET0B.pdf){ download="24-NSI-SUJET0B.pdf" }
[:lucide-file-down: Exercice 1](../pdfs/24-NSI-SUJET0B-1.pdf){ download="24-NSI-SUJET0B-1.pdf" }
[:lucide-file-down: Exercice 2](../pdfs/24-NSI-SUJET0B-2.pdf){ download="24-NSI-SUJET0B-2.pdf" }
[:lucide-file-down: Exercice 3](../pdfs/24-NSI-SUJET0B-3.pdf){ download="24-NSI-SUJET0B-3.pdf" }
///


## Exercice 1 – Forage d’un puits

*Cet exercice porte sur la notion de listes, la récursivité et la programmation dynamique.*

Pour extraire de l’eau dans des zones de terrain instable, on souhaite forer un conduit dans le sol pour réaliser un puits tout en préservant l’intégrité du terrain. Pour représenter cette situation, on va considérer qu’en forant à partir d’une position en surface, on s’enfonce dans le sol en allant à gauche ou à droite à chaque niveau, jusqu’à atteindre le niveau de la nappe phréatique.

Le sol pourra donc être représenté par une pyramide d’entiers où chaque entier est le *score de confiance* qu’on a dans le forage de la zone correspondante. Une telle pyramide est présentée sur la figure 1, à gauche, les flèches indiquant les différents déplacements possibles d’une zone à une autre au cours du forage.

Un conduit doit partir du sommet de la pyramide et descendre jusqu’au niveau le plus bas, où se situe l’eau, en suivant des déplacements élémentaires, c’est-à-dire en choisissant à chaque niveau de descendre sur la gauche ou sur la droite. Le score de confiance d’un conduit est la somme des nombres rencontrés le long de ce conduit. Le conduit gris représenté à droite sur la figure 1 a pour score de confiance $4+2+5+1+3=15$.

![](assets/24-NSI-SUJET0B-1.1.svg){ .center-img }
/// caption
Figure 1.
///

On va utiliser un ordinateur pour chercher à résoudre ce problème. Pour cela, on représente chaque niveau par la liste des nombres de ce niveau et une pyramide par une liste de niveaux.

La pyramide ci-dessus est donc représentée par la liste de listes

```python
ex1 = [[4], [6, 2], [3, 5, 7], [5, 1, 6, 2], [4, 7, 3, 5, 2]]
```

<div class="sl-steps" markdown>

1. Dessiner la pyramide représentée par la liste de listes `ex2 = [[3], [1, 2], [4, 5, 9], [3, 6, 2, 1]]`.

    //// html | div.reponse
    ![](assets/24-NSI-SUJET0B-1.1C.svg){ .center-img }

    La pyramide `ex2` à gauche&nbsp;; à droite, un conduit de score maximal (question suivante).
    ////

1. Déterminer un conduit de score de confiance maximal dans la pyramide `ex2` et donner son score.

    //// html | div.reponse
    Le conduit 3 → 2 → 9 → 2 a pour score $3+2+9+2=16$. C’est le maximum&nbsp;: le conduit 3 → 2 → 5 → 6 atteint aussi 16, tous les autres font moins (par exemple 3 → 1 → 5 → 6 donne 15).
    ////

</div>

On souhaite déterminer le score de confiance maximal pouvant être atteint pour une pyramide quelconque. Une première idée consiste à énumérer tous les conduits et à calculer leur score pour déterminer les meilleurs.

<div class="sl-steps" start="3" markdown>

1. Énumérer les conduits dans la pyramide de trois niveaux représentée sur la figure 2.

    ![](assets/24-NSI-SUJET0B-1.2.svg){ .center-img }
    /// caption
    Figure 2.
    ///

    //// html | div.reponse
    Il y a quatre conduits&nbsp;:

    * 2 → 5 → 2 (score 9)&nbsp;;
    * 2 → 5 → 3 (score 10)&nbsp;;
    * 2 → 1 → 3 (score 6)&nbsp;;
    * 2 → 1 → 9 (score 12).
    ////

</div>

Afin de compter le nombre de conduits pour une pyramide de `n` niveaux, on remarque qu’un conduit est uniquement représenté par une séquence de `n` déplacements `gauche` ou `droite`.

<div class="sl-steps" start="4" markdown>

1. En considérant un codage binaire d’un tel conduit, où `gauche` est représenté par `0` et `droite` par `1`, déterminer le nombre de conduits dans une pyramide de `n` niveaux.

    //// html | div.reponse
    Un conduit correspond à un mot binaire, et chaque mot binaire à un conduit. Dans une pyramide de $n$ niveaux, on descend $n-1$ fois (il y a un déplacement entre deux niveaux consécutifs)&nbsp;: il y a donc $2^{n-1}$ conduits. La pyramide de la figure 2 (3 niveaux) en a bien $2^2=4$.

    Remarque&nbsp;: si l’on compte, comme l’énoncé, «&nbsp;$n$ déplacements&nbsp;», on trouve $2^n$&nbsp;; l’ordre de grandeur, exponentiel, est le même.
    ////

1. Justifier que la solution qui consiste à tester tous les conduits possibles pour calculer le score de confiance maximal d’une pyramide n’est pas raisonnable.

    //// html | div.reponse
    Le nombre de conduits croît exponentiellement avec $n$. Pour une pyramide de 100 niveaux, il y aurait $2^{99}\approx 6\times10^{29}$ conduits à examiner, chacun demandant une centaine d’additions&nbsp;: même à un milliard de conduits par seconde, il faudrait des milliers de milliards d’années.
    ////

</div>

On dira dans la suite qu’un conduit est maximal si son score de confiance est maximal. Afin de pouvoir calculer efficacement le score maximal, on peut analyser la structure des conduits maximaux.

![](assets/24-NSI-SUJET0B-1.3.svg){ .center-img }
/// caption
Figure 3.
///

* **Première observation&nbsp;:** si on a des conduits maximaux `cm1` et `cm2` (représentés en gris dans la figure 3) pour les deux pyramides obtenues en enlevant le sommet de `ex1`, on obtient un conduit maximal en ajoutant le sommet 4 devant le conduit de plus grand score parmi `cm1` et `cm2`. Ici le score de `cm1` est $6+5+6+5=22$ et le score de `cm2` est $2+7+6+5=20$ donc le conduit maximal dans `ex1` est celui obtenu à partir de `cm1` et dessiné à droite dans la figure 3.
* **Deuxième observation&nbsp;:** si la pyramide n’a qu’un seul niveau, il n’y a que le sommet, dans ce cas, il n’y a pas de choix à faire, le seul conduit possible est celui qui contient le sommet et le nombre de ce sommet est le score maximal que l’on peut obtenir.

Avec ces deux observations, on peut calculer le score maximal possible pour un conduit dans une pyramide `p` par récurrence. Posons `score_max(i, j, p)` le score maximal possible depuis le nombre d’indice `j` du niveau `i`, c’est-à-dire dans la petite pyramide issue de ce nombre. On a alors les relations suivantes&nbsp;:

* `score_max(len(p)-1, j, p) = p[len(p)-1][j]`&nbsp;;
* `score_max(i, j, p) = p[i][j] + max(score_max(i+1, j, p), score_max(i+1, j+1, p))`.

Le score maximal possible pour `p` toute entière sera alors `score_max(0, 0, p)`.

<div class="sl-steps" start="6" markdown>

1. Écrire la fonction récursive `score_max` qui implémente les règles précédentes.

    //// html | div.reponse
    ```python linenums="1"
    def score_max(i, j, p):
        if i == len(p) - 1:
            return p[i][j]
        return p[i][j] + max(score_max(i+1, j, p), score_max(i+1, j+1, p))
    ```

    On obtient `score_max(0, 0, ex1) = 26` (conduit 4 → 6 → 5 → 6 → 5) et `score_max(0, 0, ex2) = 16`.
    ////

</div>

Si on suit à la lettre la définition de `score_max`, on obtient une résolution dont le coût est prohibitif à cause de la redondance des calculs. Par exemple `score_max(3, 1, p)` va être calculé pour chaque appel à `score_max(2, 0, p)` et `score_max(2, 1, p)`. Pour éviter cette redondance, on décide de mettre en place une approche par programmation dynamique. Pour cela, on va construire une pyramide `s` dont le nombre à l’indice `j` du niveau `i` correspond à `score_max(i, j, p)`, c’est-à-dire au score maximal pour un conduit à partir du nombre correspondant dans `p`.

<div class="sl-steps" start="7" markdown>

1. Écrire une fonction `pyramide_nulle` qui prend en paramètre un entier `n` et construit une pyramide remplie de 0 à `n` niveaux.

    //// html | div.reponse
    Le niveau d’indice `i` contient `i + 1` nombres.

    ```python linenums="1"
    def pyramide_nulle(n):
        return [[0] * (i + 1) for i in range(n)]
    ```
    ////

1. Compléter la fonction `prog_dyn` ci-dessous qui prend en paramètre une pyramide `p`, et qui renvoie le score maximal pour un conduit dans `p`. Pour cela, on construit une pyramide `s` remplie de 0 de la même taille et la remplit avec les valeurs de `score_max` en commençant par le dernier niveau et en appliquant petit à petit les relations données ci-dessus.

    ```python linenums="1"
    def prog_dyn(p):
        n = len(p)
        s = ...
        # remplissage du dernier niveau
        for j in ...
            s[n-1][j] = ...
        # remplissage des autres niveaux
        for i in ...
            for j in ...
                s[i][j] = ...
        # renvoie du score maximal
        return s[0][0]
    ```

    //// html | div.reponse
    Les niveaux sont remplis du bas vers le haut, car chaque case utilise les deux cases situées sous elle.

    ```python linenums="1" hl_lines="3 5 6 8-10"
    def prog_dyn(p):
        n = len(p)
        s = pyramide_nulle(n)
        # remplissage du dernier niveau
        for j in range(n):
            s[n-1][j] = p[n-1][j]
        # remplissage des autres niveaux
        for i in range(n-2, -1, -1):
            for j in range(i+1):
                s[i][j] = p[i][j] + max(s[i+1][j], s[i+1][j+1])
        # renvoie du score maximal
        return s[0][0]
    ```
    ////

1. Montrer que le coût d’exécution de cette fonction est quadratique en `n` pour une pyramide à `n` niveaux.

    //// html | div.reponse
    * `pyramide_nulle(n)` crée $1+2+\dots+n=\frac{n(n+1)}{2}$ cases.
    * Le remplissage du dernier niveau fait $n$ affectations.
    * Les deux boucles imbriquées traitent chaque case des niveaux $0$ à $n-2$ une seule fois, avec un nombre constant d’opérations (une addition, un `max`, une affectation)&nbsp;: $1+2+\dots+(n-1)=\frac{n(n-1)}{2}$ étapes.

    Au total, le nombre d’opérations est de l’ordre de $n^2$&nbsp;: le coût est quadratique, c’est-à-dire proportionnel au nombre de cases de la pyramide.
    ////

1. Expliquer comment adapter la fonction `score_max` pour éviter la redondance des calculs afin d’obtenir également un coût quadratique, tout en gardant une approche récursive.

    //// html | div.reponse
    On utilise la **mémoïsation**&nbsp;: on garde dans un dictionnaire (ou dans une pyramide `s` initialisée avec `None`) les valeurs déjà calculées. Au début de chaque appel, si la valeur de `score_max(i, j, p)` est déjà connue, on la renvoie directement&nbsp;; sinon on la calcule récursivement, on la stocke, puis on la renvoie. Chaque case n’est alors calculée qu’une seule fois, d’où un coût quadratique.

    ```python linenums="1"
    def score_max_memo(i, j, p, memo):
        if (i, j) not in memo:
            if i == len(p) - 1:
                memo[(i, j)] = p[i][j]
            else:
                memo[(i, j)] = p[i][j] + max(score_max_memo(i+1, j, p, memo),
                                             score_max_memo(i+1, j+1, p, memo))
        return memo[(i, j)]
    ```

    On l’appelle avec `score_max_memo(0, 0, p, {})`.
    ////

</div>


## Exercice 2 – Linux, piles et processus

*Cet exercice porte sur les systèmes d’exploitation, les commandes UNIX, les structures de données (de type LIFO et FIFO) et les processus.*

> Linux ou GNU/Linux est une famille de systèmes d’exploitation open source de type Unix fondée sur le noyau Linux, créé en 1991 par Linus Torvalds. De nombreuses distributions Linux ont depuis vu le jour et constituent un important vecteur de popularisation du mouvement du logiciel libre.

/// caption
Source&nbsp;: Wikipédia, extrait de l’article consacré à GNU/Linux.
///

> Windows est au départ une interface graphique unifiée produite par Microsoft, qui est devenue ensuite une gamme de systèmes d’exploitation à part entière, principalement destinés aux ordinateurs compatibles PC. Windows est un système d’exploitation propriétaire.

/// caption
Source&nbsp;: Wikipédia, extrait de l’article consacré à Windows.
///

<div class="sl-steps" markdown>

1. Expliquer succinctement les différences entre les logiciels libres et les logiciels propriétaires.

    //// html | div.reponse
    Un logiciel **libre** garantit à ses utilisateurs quatre libertés&nbsp;: l’utiliser pour tout usage, étudier son fonctionnement (son code source est accessible), le modifier et redistribuer des copies, modifiées ou non.

    Un logiciel **propriétaire** ne donne pas ces libertés&nbsp;: son code source n’est en général pas publié, et sa licence restreint l’utilisation, la copie et la modification (il est souvent payant, mais pas forcément).
    ////

1. Expliquer le rôle d’un système d’exploitation.

    //// html | div.reponse
    Le système d’exploitation est l’intermédiaire entre les logiciels et le matériel. Il gère les ressources de la machine (temps processeur, mémoire, périphériques, fichiers), les partage entre les processus et les utilisateurs, en assurant leur protection, et offre aux programmes une interface commune pour accéder au matériel.
    ////

</div>

On donne ci-dessous une arborescence de fichiers sur un système GNU/Linux (les noms encadrés représentent des répertoires, les noms non encadrés représentent des fichiers, `/` correspond à la racine du système de fichiers)&nbsp;:

![](assets/24-NSI-SUJET0B-2.1.svg){ .center-img }
/// caption
Figure 1. Arborescence de fichiers
///

<div class="sl-steps" start="3" markdown>

1. Indiquer le chemin absolu du fichier `rapport.odt`.

    //// html | div.reponse
    `/home/elsa/documents/boulot/rapport.odt`
    ////

</div>

On suppose que le répertoire courant est le répertoire `elsa`.

<div class="sl-steps" start="4" markdown>

1. Indiquer le chemin relatif du fichier `photo_1.jpg`.

    //// html | div.reponse
    `../max/images/photos_vac/photo_1.jpg`
    ////

</div>

L’utilisatrice Elsa ouvre une console (aussi parfois appelée terminal), le répertoire courant étant toujours le répertoire `elsa`. On fournit ci-dessous un extrait du manuel de la commande UNIX `cp`&nbsp;:

```text
NOM
    cp - copie un fichier

UTILISATION
    cp fichier_source fichier_destination
```

<div class="sl-steps" start="5" markdown>

1. Déterminer le contenu du répertoire `documents` et du répertoire `boulot` après avoir exécuté la commande suivante dans la console&nbsp;:

    ```console
    cp documents/fiche.ods documents/boulot
    ```

    //// html | div.reponse
    `documents/boulot` étant un répertoire, le fichier `fiche.ods` y est copié sous le même nom (l’original reste en place)&nbsp;:

    * `documents` contient le fichier `fiche.ods` et le répertoire `boulot`&nbsp;;
    * `boulot` contient les fichiers `rapport.odt` et `fiche.ods`.
    ////

</div>

> Un système d’exploitation est multitâche (en anglais&nbsp;: multitasking) s’il permet d’exécuter, de façon apparemment simultanée, plusieurs programmes informatiques. GNU/Linux, comme tous les systèmes d’exploitation modernes, gère le multitâche.
>
> Dans le cas de l’utilisation d’un monoprocesseur, la simultanéité apparente est le résultat de l’alternance rapide d’exécution des processus présents en mémoire.

/// caption
Source&nbsp;: Wikipédia, extraits de l’article consacré au Multitâche.
///

Dans la suite de l’exercice, on s’intéresse aux processus. On considère qu’un monoprocesseur est utilisé. On rappelle qu’un processus est un programme en cours d’exécution. Un processus est soit élu, soit bloqué, soit prêt.

<div class="sl-steps" start="6" markdown>

1. Recopier et compléter le schéma ci-dessous avec les termes suivants&nbsp;: *élu*, *bloqué*, *prêt*, *élection*, *blocage*, *déblocage*.

    ![](assets/24-NSI-SUJET0B-2.2.svg){ .center-img }
    /// caption
    Figure 2. Schéma processus
    ///

    //// html | div.reponse
    ![](assets/24-NSI-SUJET0B-2.2C.svg){ .center-img }

    Un processus qui se réveille est d’abord prêt&nbsp;; l’ordonnanceur l’élit, il s’exécute puis se termine (Fin) ou se bloque&nbsp;; une fois débloqué, il redevient prêt (et non directement élu).
    ////

1. Donner l’exemple d’une situation qui contraint un processus à passer de l’état élu à l’état bloqué.

    //// html | div.reponse
    Le processus demande une ressource qui n’est pas immédiatement disponible&nbsp;: par exemple, il attend une lecture sur le disque, une saisie au clavier, ou une ressource déjà utilisée par un autre processus. Il est bloqué jusqu’à ce que la ressource soit disponible.
    ////

</div>

> Dans les systèmes d’exploitation, l’ordonnanceur est le composant du noyau du système d’exploitation choisissant l’ordre d’exécution des processus sur le processeur d’un ordinateur.

/// caption
Source&nbsp;: Wikipédia, extrait de l’article consacré à l’ordonnancement.
///

L’ordonnanceur peut utiliser plusieurs types d’algorithmes pour gérer les processus.

L’algorithme d’ordonnancement par «&nbsp;ordre de soumission&nbsp;» est un algorithme de type FIFO (First In First Out), il utilise donc une file.

<div class="sl-steps" start="8" markdown>

1. Nommer une structure de données linéaire de type LIFO (Last In First Out).

    //// html | div.reponse
    Une **pile**&nbsp;: le dernier élément empilé est le premier dépilé.
    ////

</div>

À chaque processus, on associe un instant d’arrivée (instant où le processus demande l’accès au processeur pour la première fois) et une durée d’exécution (durée d’accès au processeur nécessaire pour que le processus s’exécute entièrement).

Par exemple, l’exécution d’un processus P4 qui a un instant d’arrivée égal à 7 et une durée d’exécution égale à 2 peut être représentée par le schéma suivant&nbsp;:

![](assets/24-NSI-SUJET0B-2.3.svg){ .center-img }
/// caption
Figure 3. Utilisation du processeur
///

L’ordonnanceur place les processus qui ont besoin d’un accès au processeur dans une file, en respectant leur ordre d’arrivée (le premier arrivé étant placé en tête de file). Dès qu’un processus a terminé son exécution, l’ordonnanceur donne l’accès au processus suivant dans la file.

Le tableau suivant présente les instants d’arrivées et les durées d’exécution de cinq processus&nbsp;:

<div class="center-table" markdown>

| Processus | instant d’arrivée | durée d’exécution |
|:---------:|:-----------------:|:-----------------:|
| P1        | 0                 | 3                 |
| P2        | 1                 | 6                 |
| P3        | 4                 | 4                 |
| P4        | 6                 | 2                 |
| P5        | 7                 | 1                 |

</div>

/// caption
5 processus
///

<div class="sl-steps" start="9" markdown>

1. Recopier et compléter le schéma ci-dessous avec les processus P1 à P5 en utilisant les informations présentes dans le tableau ci-dessus et l’algorithme d’ordonnancement «&nbsp;par ordre de soumission&nbsp;».

    ![](assets/24-NSI-SUJET0B-2.4.svg){ .center-img }
    /// caption
    Figure 4. Utilisation du processeur
    ///

    //// html | div.reponse
    Chaque processus s’exécute entièrement, dans l’ordre d’arrivée&nbsp;: P1 de 0 à 3, P2 de 3 à 9, P3 de 9 à 13, P4 de 13 à 15 et P5 de 15 à 16.

    ![](assets/24-NSI-SUJET0B-2.4C.svg){ .center-img }
    ////

</div>

On utilise maintenant un autre algorithme d’ordonnancement&nbsp;: l’algorithme d’ordonnancement «&nbsp;par tourniquet&nbsp;». Dans cet algorithme, la durée d’exécution d’un processus ne peut pas dépasser une durée Q appelée quantum et fixée à l’avance. Si ce processus a besoin de plus de temps pour terminer son exécution, il doit retourner dans la file et attendre son tour pour poursuivre son exécution.

Par exemple, si un processus P1 a une durée d’exécution de 3 et que la valeur de Q a été fixée à 2, P1 s’exécutera pendant deux unités de temps avant de retourner à la fin de la file pour attendre son tour&nbsp;; une fois à nouveau élu, il pourra terminer de s’exécuter pendant sa troisième et dernière unité de temps d’exécution.

<div class="sl-steps" start="10" markdown>

1. Recopier et compléter le schéma ci-dessous, en utilisant l’algorithme d’ordonnancement «&nbsp;par tourniquet&nbsp;» et les mêmes données que pour la question 9, en supposant que le quantum Q est fixé à 2.

    ![](assets/24-NSI-SUJET0B-2.5.svg){ .center-img }
    /// caption
    Figure 5. Utilisation du processeur
    ///

    //// html | div.reponse
    Le début du schéma montre la convention&nbsp;: un processus qui arrive est placé dans la file avant celui dont le quantum se termine au même instant (à l’instant 4, P3 passe devant P2). On suit l’état de la file (tête à gauche)&nbsp;:

    * à 7, P3 a fini son quantum&nbsp;; P4 (arrivé à 6) et P5 (arrivé à 7) sont dans la file&nbsp;: file = P2, P4, P5, P3&nbsp;;
    * P2 s’exécute de 7 à 9 (il lui reste 2 unités) puis retourne en fin de file&nbsp;: P4, P5, P3, P2&nbsp;;
    * P4 de 9 à 11 (terminé), P5 de 11 à 12 (terminé), P3 de 12 à 14 (terminé), P2 de 14 à 16 (terminé).

    ![](assets/24-NSI-SUJET0B-2.5C.svg){ .center-img }
    ////

</div>

On considère deux processus P1 et P2, et deux ressources R1 et R2.

<div class="sl-steps" start="11" markdown>

1. Décrire une situation qui conduit les deux processus P1 et P2 en situation d’interblocage.

    //// html | div.reponse
    P1 obtient la ressource R1, puis P2 obtient la ressource R2. Ensuite P1 demande R2 (détenue par P2) et se bloque, et P2 demande R1 (détenue par P1) et se bloque aussi. Chacun attend une ressource que l’autre ne libérera jamais, puisqu’il est lui-même bloqué&nbsp;: c’est un interblocage.
    ////

</div>


## Exercice 3 – Livres de science-fiction

*Cet exercice porte sur la programmation Python (dictionnaire), la programmation orientée objet, les bases de données relationnelles et les requêtes SQL.*

Cet exercice est composé de 3 parties indépendantes.

On veut créer une application permettant de stocker et de traiter des informations sur des livres de science-fiction. On désire stocker les informations suivantes&nbsp;:

* l’identifiant du livre (`id`)&nbsp;;
* le titre (`titre`)&nbsp;;
* le nom de l’auteur (`nom_auteur`)&nbsp;;
* l’année de première publication (`ann_pub`)&nbsp;;
* une note sur 10 (`note`).

Voici un extrait des informations que l’on cherche à stocker&nbsp;:

<div class="center-table" markdown>

| id | titre                 | auteur   | ann_pub | note |
|:--:|:---------------------:|:--------:|:-------:|:----:|
| 1  | 1984                  | Orwell   | 1949    | 10   |
| 2  | Dune                  | Herbert  | 1965    | 8    |
| 14 | Fondation             | Asimov   | 1951    | 9    |
| 4  | Ubik                  | K.Dick   | 1953    | 9    |
| 8  | Blade Runner          | K.Dick   | 1968    | 8    |
| 7  | Les Robots            | Asimov   | 1950    | 10   |
| 15 | Ravage                | Barjavel | 1943    | 6    |
| 17 | Chroniques martiennes | Bradbury | 1950    | 7    |
| 9  | Dragon déchu          | Hamilton | 2003    | 8    |
| 10 | Fahrenheit 451        | Bradbury | 1953    | 8    |

</div>

/// caption
Livres de science-fiction
///

### Partie A&nbsp;: dictionnaire

Dans cette première partie, on utilise un dictionnaire Python. On considère le programme suivant&nbsp;:

```python linenums="1"
dico_livres = {
    'id' : [1, 2, 14, 4, 5, 8, 7, 15, 9, 10],
    'titre' : ['1984', 'Dune', 'Fondation', 'Ubik', 'Blade Runner',
               'Les Robots', 'Ravage', 'Chroniques martiennes',
               'Dragon déchu', 'Fahrenheit 451'],
    'auteur' : ['Orwell', 'Herbert', 'Asimov',
                'K.Dick', 'K.Dick', 'Asimov', 'Barjavel',
                'Bradbury', 'Hamilton', 'Bradbury'],
    'ann_pub' : [1949, 1965, 1951, 1953, 1968,
                 1950, 1943, 1950, 2003, 1953],
    'note' : [10, 8, 9, 9, 8, 10, 6, 7, 8, 8]
}

a = dico_livres['note']
b = dico_livres['titre'][2]
```

<div class="sl-steps" markdown>

1. Déterminer les valeurs des variables `a` et `b` après l’exécution de ce programme.

    //// html | div.reponse
    * `a` vaut la liste des notes&nbsp;: `[10, 8, 9, 9, 8, 10, 6, 7, 8, 8]`&nbsp;;
    * `b` est le titre d’indice 2 (le troisième)&nbsp;: `'Fondation'`.
    ////

</div>

La fonction `titre_livre` prend en paramètre un dictionnaire (de même structure que `dico_livres`) et un identifiant, et renvoie le titre du livre qui correspond à cet identifiant. Dans le cas où l’identifiant passé en paramètre n’est pas présent dans le dictionnaire, la fonction renvoie `None`.

```python linenums="1"
def titre_livre(dico, id_livre):
    for i in range(len(dico['id'])):
        if dico['id'][i] == ... :
            return dico['titre'][...]
    return ...
```

<div class="sl-steps" start="2" markdown>

1. Recopier et compléter les lignes 3, 4 et 5 de la fonction `titre_livre`.

    //// html | div.reponse
    ```python linenums="1" hl_lines="3-5"
    def titre_livre(dico, id_livre):
        for i in range(len(dico['id'])):
            if dico['id'][i] == id_livre:
                return dico['titre'][i]
        return None
    ```
    ////

1. Écrire une fonction `note_maxi` qui prend en paramètre un dictionnaire `dico` (de même structure que `dico_livres`) et qui renvoie la note maximale.

    //// html | div.reponse
    ```python linenums="1"
    def note_maxi(dico):
        maxi = dico['note'][0]
        for n in dico['note']:
            if n > maxi:
                maxi = n
        return maxi
    ```

    (On pourrait aussi écrire simplement `return max(dico['note'])`.) Avec `dico_livres`, on obtient 10.
    ////

1. Écrire une fonction `livres_note` qui prend en paramètre un dictionnaire `dico` (de même structure que `dico_livres`) et une note `n`, et qui renvoie la liste des titres des livres ayant obtenu la note `n` (on rappelle que `t.append(a)` permet de rajouter l’élément `a` à la fin de la liste `t`).

    //// html | div.reponse
    ```python linenums="1"
    def livres_note(dico, n):
        t = []
        for i in range(len(dico['note'])):
            if dico['note'][i] == n:
                t.append(dico['titre'][i])
        return t
    ```
    ////

1. Écrire une fonction `livre_note_maxi` qui prend en paramètre un dictionnaire `dico` (de même structure que `dico_livres`) et qui renvoie la liste des titres des livres ayant obtenu la meilleure note sous la forme d’une liste Python.

    //// html | div.reponse
    ```python linenums="1"
    def livre_note_maxi(dico):
        return livres_note(dico, note_maxi(dico))
    ```

    Avec `dico_livres`, on obtient `['1984', 'Les Robots']`.
    ////

</div>

### Partie B&nbsp;: programmation orientée objet

Dans cette partie, on utilise le paradigme orienté objet (POO). On propose deux classes&nbsp;: `Livre` et `Bibliotheque`.

```python linenums="1"
class Livre:
    def __init__(self, id_livre, titre, auteur, ann_pub, note):
        self.id = id_livre
        self.titre = titre
        self.auteur = auteur
        self.ann_pub = ann_pub
        self.note = note
    def get_id(self):
        return self.id
    def get_titre(self):
        return self.titre
    def get_auteur(self):
        return self.auteur
    def get_ann_pub(self):
        return self.ann_pub

class Bibliotheque:
    def __init__(self):
        self.liste_livre = []
    def ajout_livre(self, livre):
        self.liste_livre.append(livre)
    def titre_livre(self, id_livre):
        for livre in self.liste_livre :
            if ... == id_livre :
                return ...
        return ...
```

<div class="sl-steps" start="6" markdown>

1. Citer un attribut et une méthode de la classe `Livre`.

    //// html | div.reponse
    Par exemple, l’attribut `titre` (ou `id`, `auteur`, `ann_pub`, `note`) et la méthode `get_titre` (ou `get_id`, `get_auteur`, `get_ann_pub`, ou le constructeur `__init__`).
    ////

1. Écrire la méthode `get_note` de la classe `Livre`. Cette méthode devra renvoyer la note d’un livre.

    //// html | div.reponse
    ```python linenums="16"
        def get_note(self):
            return self.note
    ```
    ////

1. Écrire le programme permettant d’ajouter le livre *Blade Runner* à la fin de la «&nbsp;bibliothèque&nbsp;» en utilisant la classe `Livre` et la classe `Bibliotheque` (voir le tableau en début d’exercice).

    //// html | div.reponse
    On crée une bibliothèque (si elle n’existe pas déjà), puis l’objet `Livre` avec les données du tableau, et on l’ajoute&nbsp;:

    ```python linenums="1"
    biblio = Bibliotheque()
    blade_runner = Livre(8, 'Blade Runner', 'K.Dick', 1968, 8)
    biblio.ajout_livre(blade_runner)
    ```

    Remarque&nbsp;: dans le tableau, *Blade Runner* a l’identifiant 8, alors que dans `dico_livres` de la partie A il a l’identifiant 5. On a suivi le tableau, comme le demande l’énoncé.
    ////

1. Recopier et compléter la méthode `titre_livre` de la classe `Bibliotheque`. Cette méthode prend en paramètre l’identifiant d’un livre et renvoie le titre du livre si l’identifiant existe, ou `None` si l’identifiant n’existe pas.

    //// html | div.reponse
    ```python linenums="22" hl_lines="3-5"
        def titre_livre(self, id_livre):
            for livre in self.liste_livre :
                if livre.get_id() == id_livre :
                    return livre.get_titre()
            return None
    ```
    ////

</div>

### Partie C&nbsp;: bases de données

On utilise maintenant une base de données relationnelle. Les commandes nécessaires ont été exécutées afin de créer une table `livres`. Cette table `livres` contient toutes les données sur les livres. On obtient donc la table suivante&nbsp;:

<div class="center-table" markdown>

| <u>id</u> | titre                 | auteur   | ann_pub | note |
|:---------:|:---------------------:|:--------:|:-------:|:----:|
| 1         | 1984                  | Orwell   | 1949    | 10   |
| 2         | Dune                  | Herbert  | 1965    | 8    |
| 14        | Fondation             | Asimov   | 1951    | 9    |
| 4         | Ubik                  | K.Dick   | 1953    | 9    |
| 8         | Blade Runner          | K.Dick   | 1968    | 8    |
| 7         | Les Robots            | Asimov   | 1950    | 10   |
| 15        | Ravage                | Barjavel | 1943    | 6    |
| 17        | Chroniques martiennes | Bradbury | 1950    | 7    |
| 9         | Dragon déchu          | Hamilton | 2003    | 8    |
| 10        | Fahrenheit 451        | Bradbury | 1953    | 8    |

</div>

/// caption
livres
///

L’attribut `id` est la clé primaire pour la table `livres`.

<div class="sl-steps" start="10" markdown>

1. Expliquer pourquoi l’attribut `auteur` ne peut pas être choisi comme clé primaire.

    //// html | div.reponse
    Une clé primaire doit identifier chaque enregistrement de manière unique. Or un même auteur peut avoir écrit plusieurs livres&nbsp;: par exemple, `'Asimov'` apparaît pour *Fondation* et *Les Robots*.
    ////

1. Donner le résultat renvoyé par la requête SQL suivante&nbsp;:

    ```sql
    SELECT titre
    FROM livres
    WHERE auteur = 'K.Dick';
    ```

    //// html | div.reponse
    /// html | div.center-table
    | titre        |
    |:------------:|
    | Ubik         |
    | Blade Runner |
    ///
    ////

1. Écrire une requête SQL permettant d’obtenir les titres des livres écrits par Asimov publiés après 1950.

    //// html | div.reponse
    ```sql
    SELECT titre
    FROM livres
    WHERE auteur = 'Asimov' AND ann_pub > 1950;
    ```

    Elle renvoie *Fondation* (1951).
    ////

1. Écrire une requête SQL permettant de modifier la note du livre *Ubik* en la passant de 9/10 à 10/10.

    //// html | div.reponse
    ```sql
    UPDATE livres
    SET note = 10
    WHERE titre = 'Ubik';
    ```

    (On peut aussi utiliser la clé primaire&nbsp;: `WHERE id = 4`.)
    ////

</div>

On souhaite proposer plus d’informations sur les auteurs des livres. Pour cela, on crée une deuxième table `auteurs` avec les attributs suivants&nbsp;:

* `id` de type `INT`&nbsp;;
* `nom` de type `TEXT`&nbsp;;
* `prenom` de type `TEXT`&nbsp;;
* `annee_naissance` de type `INT` (année de naissance).

<div class="center-table" markdown>

| <u>id</u> | nom      | prenom | annee_naissance |
|:---------:|:--------:|:------:|:---------------:|
| 1         | Orwell   | George | 1903            |
| 2         | Herbert  | Franck | 1920            |
| 3         | Asimov   | Isaac  | 1920            |
| 4         | K.Dick   | Philip | 1928            |
| 5         | Bradbury | Ray    | 1920            |
| 6         | Barjavel | René   | 1911            |
| 7         | Hamilton | Peter  | 1960            |

</div>

/// caption
auteurs
///

La table `livres` est aussi modifiée comme suit&nbsp;:

<div class="center-table" markdown>

| <u>id</u> | titre                 | id_auteur | ann_pub | note |
|:---------:|:---------------------:|:---------:|:-------:|:----:|
| 1         | 1984                  | 1         | 1949    | 10   |
| 2         | Dune                  | 2         | 1965    | 8    |
| 14        | Fondation             | 3         | 1951    | 9    |
| 4         | Ubik                  | 4         | 1953    | 9    |
| 8         | Blade Runner          | 4         | 1968    | 8    |
| 7         | Les Robots            | 3         | 1950    | 10   |
| 15        | Ravage                | 6         | 1943    | 6    |
| 17        | Chroniques martiennes | 5         | 1950    | 7    |
| 9         | Dragon déchu          | 7         | 2003    | 8    |
| 10        | Fahrenheit 451        | 5         | 1953    | 8    |

</div>

/// caption
livres
///

<div class="sl-steps" start="14" markdown>

1. Expliquer l’intérêt d’utiliser deux tables (`livres` et `auteurs`) au lieu de regrouper toutes les informations dans une seule table.

    //// html | div.reponse
    On évite la **redondance**&nbsp;: les informations sur un auteur (nom, prénom, année de naissance) ne sont stockées qu’une seule fois, même s’il a écrit plusieurs livres. Cela économise de la place et évite les incohérences&nbsp;: une correction (une faute dans un prénom, par exemple) se fait à un seul endroit, et on peut enregistrer un auteur avant d’avoir saisi un de ses livres.
    ////

1. Expliquer le rôle de l’attribut `id_auteur` de la table `livres`.

    //// html | div.reponse
    `id_auteur` est une **clé étrangère**&nbsp;: elle fait référence à la clé primaire `id` de la table `auteurs` et indique qui a écrit le livre. Elle permet de relier les deux tables (par une jointure), et le SGBD vérifie qu’elle correspond bien à un auteur existant (contrainte de référence).
    ////

1. Écrire une requête SQL qui renvoie le nom et le prénom des auteurs des livres publiés après 1960.

    //// html | div.reponse
    ```sql
    SELECT nom, prenom
    FROM auteurs
    JOIN livres ON livres.id_auteur = auteurs.id
    WHERE ann_pub > 1960;
    ```

    Résultat&nbsp;: Herbert Franck (*Dune*), K.Dick Philip (*Blade Runner*) et Hamilton Peter (*Dragon déchu*). On peut ajouter `DISTINCT` après `SELECT` pour qu’un auteur n’apparaisse qu’une fois.
    ////

1. Décrire par une phrase en français le résultat de la requête SQL suivante&nbsp;:

    ```sql
    SELECT titre
    FROM livres
    JOIN auteurs ON id_auteur = auteurs.id
    WHERE ann_pub - annee_naissance < 30;
    ```

    //// html | div.reponse
    La requête renvoie les titres des livres dont l’auteur avait moins de 30 ans l’année de leur publication (à un an près, puisqu’on ne compare que les années).

    Avec les données, seul *Ubik* convient ($1953-1928=25$)&nbsp;; *Les Robots* et *Chroniques martiennes* donnent exactement 30 et ne sont pas retenus.
    ////

</div>

Un élève décide de créer une application d’annuaire pour sa classe. On pourra retrouver, grâce à cette application, différentes informations sur les élèves de la classe&nbsp;: nom, prénom, date de naissance, numéro de téléphone, adresse email, etc.

<div class="sl-steps" start="18" markdown>

1. Expliquer en quoi la réalisation de ce projet pourrait être problématique.

    //// html | div.reponse
    L’application collecte des **données personnelles**, soumises au RGPD. Il faut&nbsp;:

    * obtenir le consentement de chaque élève (et de ses parents s’il a moins de 15 ans)&nbsp;;
    * ne collecter que les données nécessaires et les informer de l’usage qui en est fait&nbsp;;
    * protéger ces données contre les fuites (accès sécurisé, pas de diffusion publique)&nbsp;;
    * permettre à chacun d’y accéder, de les corriger ou de les faire supprimer.

    Sans ces précautions, les numéros de téléphone ou adresses pourraient être utilisés à mauvais escient (harcèlement, démarchage, usurpation d’identité).
    ////

</div>
