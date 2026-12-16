---
hide:
  - navigation
---

[:lucide-arrow-left: Retour aux sujets](../index.md#sujets-2026){ .retour }

# Sujet 2026 Métropole Jour 2

/// html | div.pdf-links
[:lucide-file-down: Sujet complet](../pdfs/26-NSIJ2ME1.pdf){ download="26-NSIJ2ME1.pdf" }
[:lucide-file-down: Exercice 1](../pdfs/26-NSIJ2ME1-1.pdf){ download="26-NSIJ2ME1-1.pdf" }
[:lucide-file-down: Exercice 2](../pdfs/26-NSIJ2ME1-2.pdf){ download="26-NSIJ2ME1-2.pdf" }
[:lucide-file-down: Exercice 3](../pdfs/26-NSIJ2ME1-3.pdf){ download="26-NSIJ2ME1-3.pdf" }
///


## Exercice 1 – Réseau d’entreprise multisite

*Cet exercice porte sur les réseaux et la programmation orientée objet.*

Une entreprise dispose d’une infrastructure réseau répartie sur plusieurs sites interconnectés à l’aide de routeurs. La figure ci-dessous représente le schéma de ce réseau, où les routeurs sont notés de R1 à R5.

![](assets/26-NSIJ2ME1-1.1.svg){ .center-img }
/// caption
Schéma du réseau de l’entreprise.
///

Afin d’assurer la communication entre les différents postes et sous-réseaux, des protocoles de routage tels que RIP ou OSPF sont utilisés.

* Le protocole RIP minimise le nombre de sauts entre deux routeurs&nbsp;; un «&nbsp;saut&nbsp;» correspond au transfert des données d’un routeur à un autre.
* Le protocole OSPF (*Open Shortest Path First*) minimise la somme des coûts des liaisons entre les routeurs empruntées par le paquet&nbsp;; le coût entre deux routeurs voisins dépend du débit de la liaison entre ces routeurs selon la formule $\text{Coût} = \dfrac{10^8}{\text{Débit}}$ où le débit est exprimé en bit/s et le coût est sans unité.

Le bon fonctionnement de ce réseau repose sur une configuration correcte des adresses IP, des masques de sous-réseau, des routes, ainsi qu’une gestion rigoureuse des ressources (comme la mémoire et les tables de routage).

Le réseau utilise des adresses IPv4, c’est-à-dire des adresses de la forme `IP/S` où&nbsp;:

* `IP` est une suite de 4 entiers entre 0 et 255 séparés par un point&nbsp;;
* `S` est un entier entre 1 et 32.

L’adresse IP est codée en machine sur 4 octets, soit 32 bits. L’entier `S` indique que les `S` premiers bits de `IP` correspondent à la partie fixe de l’adresse et les suivants à la partie propre à la machine.

Deux adresses IP sont réservées&nbsp;:

* l’adresse du réseau local qui est constituée de la partie fixe de l’adresse complétée par des bits égaux à 0&nbsp;;
* l’adresse de diffusion (*broadcast*) qui est constituée de la partie fixe de l’adresse complétée par des bits égaux à 1.

On considère le poste PC C01 du site C ayant pour adresse IPv4&nbsp;: `172.16.2.1/16`.

<div class="sl-steps" markdown>

1. Déterminer l’adresse IP du réseau local dédié au site C.

    //// html | div.reponse
    Avec `/16`, la partie fixe est formée des deux premiers octets `172.16`. On complète par des 0&nbsp;: l’adresse du réseau est `172.16.0.0`.
    ////

2. Déterminer l’adresse IP de diffusion du réseau local dédié au site C.

    //// html | div.reponse
    On complète la partie fixe par des 1&nbsp;: l’adresse de diffusion est `172.16.255.255`.
    ////

3. Donner le nombre maximal de machines que l’on peut connecter sur le réseau local dédié au site C, y compris les machines déjà présentes.

    //// html | div.reponse
    Il reste $32 - 16 = 16$ bits pour la partie machine, soit $2^{16} = 65\,536$ adresses. Les deux adresses réservées étant retirées, on peut connecter au plus $2^{16} - 2 = 65\,534$ machines.
    ////

4. Recopier et compléter la table de routage du routeur R1 obtenue avec le protocole RIP.

    /// html | div.center-table
    | Destination | Passe par | Nombre de sauts |
    |:---:|:---:|:---:|
    | R2 | | |
    | R3 | | |
    | R4 | | |
    | R5 | | |
    ///

    //// html | div.reponse
    /// html | div.center-table
    | Destination | Passe par | Nombre de sauts |
    |:---:|:---:|:---:|
    | R2 | R3 | 2 |
    | R3 | R3 (direct) | 1 |
    | R4 | R4 (direct) | 1 |
    | R5 | R4 | 2 |
    ///
    ////

5. Déterminer le chemin que suit un paquet envoyé depuis PC A01 (site A, relié à R1) vers PC B01 (site B, relié à R2) en supposant qu’on utilise le protocole RIP.

    //// html | div.reponse
    PC A01 → Switch A → **R1 → R3 → R2** → Switch B → PC B01. Entre routeurs, c’est le chemin le plus court en nombre de sauts (2&nbsp;; par R4 et R5, il en faudrait 3).
    ////

6. Déterminer la nouvelle route qu’un paquet peut suivre de R1 à R2 si le routeur R3 tombe en panne, toujours en supposant qu’on utilise le protocole RIP.

    //// html | div.reponse
    Sans R3, la seule route est **R1 → R4 → R5 → R2** (3 sauts).
    ////

7. Recopier et compléter le tableau suivant donnant le coût pour le protocole OSPF des liaisons réseau selon leur type de connexion.

    /// html | div.center-table
    | Type de connexion | Débit (bit/s) | Coût |
    |:---:|:---:|:---:|
    | Ethernet | $10^7$ | |
    | Fast Ethernet | $10^8$ | |
    | Fibre | $10^9$ | |
    ///

    //// html | div.reponse
    /// html | div.center-table
    | Type de connexion | Débit (bit/s) | Coût |
    |:---:|:---:|:---:|
    | Ethernet | $10^7$ | $10^8 / 10^7 = 10$ |
    | Fast Ethernet | $10^8$ | $10^8 / 10^8 = 1$ |
    | Fibre | $10^9$ | $10^8 / 10^9 = 0{,}1$ |
    ///
    ////

</div>

Le tableau ci-dessous indique le type de connexion pour chaque liaison du réseau.

<div class="center-table" markdown>
| Liaison | Type de connexion |
|:---:|:---:|
| R1-R3 | Fibre |
| R1-R4 | Ethernet |
| R2-R3 | Ethernet |
| R5-R4 | Fast Ethernet |
| R3-R4 | Fast Ethernet |
| R5-R2 | Fast Ethernet |
</div>

<div class="sl-steps" start="8" markdown>

8. Déterminer, en justifiant, le chemin choisi par le protocole OSPF entre R1 et R4.

    //// html | div.reponse
    * Liaison directe R1 → R4 (Ethernet)&nbsp;: coût 10.
    * R1 → R3 → R4 (Fibre puis Fast Ethernet)&nbsp;: $0{,}1 + 1 = 1{,}1$.
    * R1 → R3 → R2 → R5 → R4&nbsp;: $0{,}1 + 10 + 1 + 1 = 12{,}1$.

    OSPF choisit le chemin de coût minimal&nbsp;: **R1 → R3 → R4**, de coût 1,1, bien que la liaison directe existe.
    ////

</div>

On décide pour la suite de représenter en Python chaque routeur par une chaîne de caractères, par exemple `#!py 'R1'`, et de représenter les routes par des listes de routeurs, par exemple `#!py ['R1', 'R3', 'R2']`.

Un code Python permettant de définir une liste de routes (chaque route étant une liste de routeurs) a été créé. Ce code est composé&nbsp;:

* d’une liste vide appelée `liste_routes` qui permettra de contenir les routes&nbsp;;
* d’une constante `MAX_ROUTES` indiquant le nombre maximum de routes que peut contenir la liste `liste_routes`&nbsp;;
* d’une fonction `ajouter_route` qui ajoute la route donnée en paramètre à la liste `liste_routes`.

```python linenums="1"
liste_routes = []
MAX_ROUTES = 5

def ajouter_route(route):
    liste_routes.append(route)
```

<div class="sl-steps" start="9" markdown>

9. Justifier que le code proposé ci-dessus ne permet pas de s’assurer que la contrainte d’un nombre maximal de routes contenues dans la liste est respectée.

    //// html | div.reponse
    La fonction `ajouter_route` ajoute la route sans jamais comparer `len(liste_routes)` à `MAX_ROUTES`&nbsp;: rien n’empêche d’ajouter une sixième route. De plus, `liste_routes` est une variable globale que n’importe quelle partie du programme peut modifier directement.
    ////

</div>

On souhaite créer une classe `Routage` qui contient&nbsp;:

* le constructeur `__init__` qui permet d’initialiser un objet avec une capacité maximale donnée&nbsp;;
* une méthode `ajouter` qui ajoute une route uniquement si la capacité maximale n’est pas atteinte&nbsp;; sinon, elle affiche un message d’erreur.

Un objet de type `Routage` doit contenir les attributs&nbsp;:

* `capacite`&nbsp;: un nombre entier initialisé à 5 par défaut&nbsp;;
* `routes`&nbsp;: une liste pour stocker les routes.

```python linenums="1"
class Routage:
    def __init__(self, capacite = 5):
        self.capacite = ...
        self.routes = []

    def ajouter(self, route):
        if ...
            ...
        else:
            ...
```

<div class="sl-steps" start="10" markdown>

10. Recopier et compléter les lignes 3, 7, 8 et 10 du code ci-dessus pour respecter les contraintes de la classe.

    //// html | div.reponse
    ```python linenums="1"
    class Routage:
        def __init__(self, capacite = 5):
            self.capacite = capacite
            self.routes = []

        def ajouter(self, route):
            if len(self.routes) < self.capacite:
                self.routes.append(route)
            else:
                print("Erreur : capacité maximale atteinte")
    ```
    ////

11. Écrire une méthode `afficher` de la classe `Routage` qui affiche toutes les routes présentes dans la liste `routes`. Par exemple si l’attribut `routes` de l’objet contient les routes `#!py ['R1', 'R3', 'R2']` et `#!py ['R1', 'R4', 'R5', 'R2']`, l’affichage sera&nbsp;:

    ```text
    R1
    R3
    R2
    ---
    R1
    R4
    R5
    R2
    ---
    ```

    //// html | div.reponse
    ```python
    def afficher(self):
        for route in self.routes:
            for routeur in route:
                print(routeur)
            print("---")
    ```
    ////

</div>

## Exercice 2 – Taquin 4×4&nbsp;: mélange et tests

*Cet exercice porte sur la mise au point de programme, la gestion des bugs et les graphes.*

Le taquin est un jeu qui se joue avec 15 tuiles numérotées dans une grille de 4 lignes et 4 colonnes pouvant en contenir 16. La tuile manquante permet de déplacer les tuiles adjacentes en les faisant glisser. Par exemple dans la grille de gauche de la figure 1, il est possible de déplacer les tuiles 12 et 15, et dans celle de droite, il est possible de déplacer les tuiles 14, 15 ou 3.

![](assets/26-NSIJ2ME1-2.1.svg){ .center-img }
/// caption
Figure 1. Une grille rangée, à gauche, et mélangée, à droite.
///

Le but du jeu, partant d’une grille mélangée, est de ranger la grille en procédant à des glissements successifs afin de remettre les tuiles comme sur la grille de gauche sur la figure 1. Une grille mélangée pour laquelle cela est possible est dite résoluble.

On souhaite dans cet exercice écrire des fonctions permettant de mélanger une grille de taquin tout en s’assurant que la grille mélangée est résoluble.

### Partie A&nbsp;: mélange aléatoire

Une grille de taquin est représentée en machine par une liste Python contenant quatre sous-listes de quatre entiers. Chacune des sous-listes contient des valeurs entières de façon à ce que chaque entier entre 1 et 16 apparaisse une unique fois. La valeur 16 représente la tuile vide. La grille rangée ci-dessus est ainsi représentée par&nbsp;:

```python
rangee = [[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12], [13, 14, 15, 16]]
```

On suppose que la liste `melangee` représente la grille mélangée de droite sur la figure 1.

<div class="sl-steps" markdown>

1. Donner la valeur de `melangee[2][1]`.

    //// html | div.reponse
    `melangee[2]` est la troisième ligne `#!py [2, 10, 9, 4]`, et son élément d’indice 1 est **10**.
    ////

</div>

On décide dans un premier temps d’obtenir une grille mélangée en utilisant la démarche suivante&nbsp;:

* on crée une liste `valeurs` contenant les entiers entre 1 et 16. Dans la suite du sujet, cette liste sera appelée liste aplatie&nbsp;;
* on mélange la liste aplatie en utilisant la fonction `random.shuffle` de Python&nbsp;;
* on convertit la liste aplatie ainsi mélangée en une liste de listes afin d’obtenir la grille.

Afin de créer la liste aplatie `valeurs` on saisit tout d’abord l’instruction `#!py valeurs = [k for k in range(16)]`. On constate que les valeurs ne sont pas celles attendues.

<div class="sl-steps" start="2" markdown>

2. Réécrire cette instruction en la corrigeant pour que la liste `valeurs` contienne bien les entiers de 1 à 16.

    //// html | div.reponse
    `range(16)` produit les entiers de 0 à 15. Il faut écrire&nbsp;:

    ```python
    valeurs = [k for k in range(1, 17)]
    ```
    ////

</div>

La liste aplatie `valeurs` étant désormais correctement créée, on la mélange à l’aide de la fonction `random.shuffle`. La documentation de Python indique que `random.shuffle(x)` mélange la séquence `x` sans créer de nouvelle instance («&nbsp;en place&nbsp;»).

On saisit donc&nbsp;:

```pycon
>>> from random import shuffle
>>> valeurs = shuffle(valeurs)
>>> print(valeurs)
None
```

On constate que la variable `valeurs` est désormais affectée à `#!py None`.

<div class="sl-steps" start="3" markdown>

3. Proposer une modification de la ligne `#!py valeurs = shuffle(valeurs)` afin de corriger cette erreur.

    //// html | div.reponse
    `shuffle` modifie la liste en place et ne renvoie rien (`#!py None`). Il suffit de l’appeler sans affecter son résultat&nbsp;:

    ```python
    shuffle(valeurs)
    ```
    ////

</div>

La fonction `en_grille` donnée ci-dessous prend en paramètres une liste d’entiers `valeurs` et un entier `n`. Cette fonction permet de transformer la liste `valeurs` (contenant $n \times n$ éléments) en une liste de `n` listes contenant chacune `n` entiers.

```python linenums="1"
def en_grille(valeurs, n):
    assert ...
    grille = [[0 for j in range(n)] for i in range(n)]
    for i in range(n):
        for j in range(n):
            grille[i][j] = valeurs[j * n + i]
    return grille
```

<div class="sl-steps" start="4" markdown>

4. Recopier et compléter la ligne 2 de cette fonction afin qu’elle vérifie que la liste passée en paramètre contient le bon nombre d’éléments.

    //// html | div.reponse
    ```python linenums="2"
        assert len(valeurs) == n * n
    ```
    ////

</div>

L’appel `en_grille([1, 2, 3, 4], 2)` renvoie `#!py [[1, 3], [2, 4]]` au lieu de `#!py [[1, 2], [3, 4]]`.

<div class="sl-steps" start="5" markdown>

5. Recopier et modifier la ligne 6 de la fonction `en_grille` afin de corriger cette erreur.

    //// html | div.reponse
    La case de la ligne `i` et de la colonne `j` se trouve à l’indice `i * n + j` de la liste aplatie (on saute `i` lignes complètes de `n` éléments)&nbsp;:

    ```python linenums="6"
                grille[i][j] = valeurs[i * n + j]
    ```
    ////

</div>

### Partie B&nbsp;: grille résoluble

Certaines grilles obtenues par la méthode précédente ne sont pas résolubles. Pour savoir si une grille est résoluble, on doit calculer&nbsp;:

* le nombre d’inversions présentes dans la liste aplatie&nbsp;;
* la distance, mesurée en nombre de déplacements, séparant la tuile vide de sa position finale en bas à droite de la grille.

Une inversion dans une liste aplatie `valeurs` est un couple d’indices `(i, j)` vérifiant `i < j` et `valeurs[i] > valeurs[j]`. Par exemple, la liste `#!py valeurs = [6, 9, 7, 8]` compte 2 inversions&nbsp;: les couples `(1, 2)` (car 9 > 7) et `(1, 3)` (car 9 > 8).

La distance séparant la tuile vide de sa position finale est égale à la somme du nombre de lignes et du nombre de colonnes séparant la tuile vide et le coin inférieur droit de la grille. Dans la grille de droite de la figure 1 cette distance vaut 5. En effet, la tuile vide est séparée de 3 lignes et de 2 colonnes de sa position finale.

On admet que la grille est résoluble si et seulement si la somme du nombre d’inversions et de la distance est un nombre pair.

<div class="sl-steps" start="6" markdown>

6. Indiquer si la grille représentée en machine par la liste suivante est résoluble. Justifier.

    ```python
    [[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12], [13, 16, 15, 14]]
    ```

    //// html | div.reponse
    * Inversions&nbsp;: les 12 premières valeurs et 13 sont bien rangées&nbsp;; il reste `16, 15, 14` qui donnent 3 inversions (16 > 15, 16 > 14, 15 > 14).
    * Distance&nbsp;: la tuile vide est sur la dernière ligne, deuxième colonne, à 0 ligne et 2 colonnes du coin&nbsp;: distance 2.

    $3 + 2 = 5$ est impair&nbsp;: la grille **n’est pas résoluble**.
    ////

</div>

On propose ci-dessous la fonction `compte_inversions` qui permet de compter les inversions dans une liste aplatie passée en paramètre.

```python linenums="1"
def compte_inversions(valeurs):
    total = 0
    for i in range(len(valeurs)):
        for j in range(len(valeurs)):
            if valeurs[i] > valeurs[j]:
                total = total + 1
    return total
```

On remarque que la grille non mélangée de 2 lignes et 2 colonnes compte 0 inversion, ainsi on peut tester cette fonction, en exécutant le test suivant&nbsp;:

```python
assert compte_inversions([1, 2, 3, 4]) == 0
```

<div class="sl-steps" start="7" markdown>

7. Proposer un test faisant intervenir une liste aplatie de quatre éléments et comptant deux inversions permettant de vérifier que la fonction `compte_inversions` renvoie le résultat attendu.

    //// html | div.reponse
    La liste `#!py [1, 3, 4, 2]` compte 2 inversions (3 > 2 et 4 > 2)&nbsp;:

    ```python
    assert compte_inversions([1, 3, 4, 2]) == 2
    ```
    ////

8. La fonction proposée ne passe pas les tests. Proposer une correction de la fonction `compte_inversions`.

    //// html | div.reponse
    La boucle sur `j` parcourt tous les indices, y compris ceux avant `i`&nbsp;: elle compte toutes les paires de valeurs différentes (6 pour `#!py [1, 2, 3, 4]`). Il faut ne considérer que `j > i`&nbsp;:

    ```python linenums="1"
    def compte_inversions(valeurs):
        total = 0
        for i in range(len(valeurs)):
            for j in range(i + 1, len(valeurs)):
                if valeurs[i] > valeurs[j]:
                    total = total + 1
        return total
    ```
    ////

</div>

On propose désormais la fonction `distance_tuile_vide` qui prend en paramètre une liste de listes et un entier `n`, où la liste représente une grille de taquin de `n` lignes et `n` colonnes, et qui renvoie la distance séparant la tuile vide de sa position finale.

```python linenums="1"
def distance_tuile_vide(grille, n):
    num_tuile_vide = n * n
    for i in range(n):
        for j in range(n):
            if grille[...][...] == ...:
                return ...
```

<div class="sl-steps" start="9" markdown>

9. Recopier et compléter les lignes 5 et 6 de cette fonction afin qu’elle renvoie la distance attendue.

    //// html | div.reponse
    La position finale est la case `(n - 1, n - 1)`&nbsp;:

    ```python linenums="5"
                if grille[i][j] == num_tuile_vide:
                    return (n - 1 - i) + (n - 1 - j)
    ```
    ////

</div>

La fonction `est_resoluble` prend en paramètre la liste aplatie `valeurs` et un entier `n`, où la liste `valeurs` a $n \times n$ éléments, et renvoie le booléen indiquant si la grille de taquin qu’elle représente est résoluble ou non.

```python linenums="1"
def est_resoluble(valeurs, n):
    grille = en_grille(valeurs, n)
    inv = ...(...)
    dis = ...(...)
    return (... + ...) ... == ...
```

<div class="sl-steps" start="10" markdown>

10. Recopier et compléter cette fonction afin qu’elle renvoie la valeur attendue. On rappelle que `7 % 2` est égal à 1 alors que `8 % 2` est égal à 0.

    //// html | div.reponse
    ```python linenums="1"
    def est_resoluble(valeurs, n):
        grille = en_grille(valeurs, n)
        inv = compte_inversions(valeurs)
        dis = distance_tuile_vide(grille, n)
        return (inv + dis) % 2 == 0
    ```
    ////

</div>

### Partie C&nbsp;: mélange réaliste

On souhaite désormais utiliser une méthode de mélange garantissant que la grille obtenue est résoluble. Pour ce faire, on va effectuer des déplacements réalistes en échangeant, à plusieurs reprises, la tuile vide avec une de ses tuiles voisines. On effectue ces échanges directement sur la liste de valeurs aplatie.

Pour représenter les déplacements réalisables, on définit un graphe dans lequel les sommets sont les indices des cases dans la liste aplatie. Deux sommets `i` et `j` sont reliés par une arête s’il est possible, lorsque la tuile vide est sur l’indice `i`, de l’échanger avec la tuile d’indice `j`. On représente ce graphe en machine par une liste d’adjacence `graphe` sous la forme d’une liste Python dans laquelle la valeur à l’indice `i` contient la liste des indices des cases avec lesquelles on peut échanger la tuile d’indice `i`.

On fournit ci-dessous, **à titre d’exemple**, le graphe des déplacements réalisables pour une grille de taquin de 3 lignes et 3 colonnes (soit 9 tuiles au total).

![](assets/26-NSIJ2ME1-2.2.svg){ .center-img }
/// caption
Figure 2. Le graphe des déplacements pour un taquin à 3 lignes et 3 colonnes.
///

On suppose que `graphe_3_3` représente ce graphe par sa liste d’adjacence. Ainsi `graphe_3_3[8]` vaut `#!py [5, 7]` ou `#!py [7, 5]`.

<div class="sl-steps" start="11" markdown>

11. Donner une valeur possible de `graphe_4_4[9]` en supposant que `graphe_4_4` est la liste d’adjacence représentant le graphe associé à une grille à 4 lignes et 4 colonnes.

    //// html | div.reponse
    L’indice 9 correspond à la ligne $9 // 4 = 2$ et à la colonne $9 \% 4 = 1$. Ses voisins sont au-dessus (indice 5), en dessous (13), à gauche (8) et à droite (10)&nbsp;: `#!py [5, 8, 10, 13]`.
    ////

</div>

La fonction `melange_graphe` prend en paramètre un nombre entier `nb_dep`, un entier `n` et une liste d’adjacence `graphe` représentant un graphe de déplacements sur un taquin à `n` lignes et `n` colonnes et effectue `nb_dep` déplacements successifs de la tuile vide. Ces déplacements sont choisis aléatoirement parmi ceux enregistrés dans le graphe grâce à la fonction `random.choice` qui renvoie un élément pioché aléatoirement dans la liste passée en paramètre.

```python linenums="1"
from random import choice

def melange_graphe(nb_dep, n, graphe):
    valeurs = [i for i in range (n*n)]#liste aplatie rangée
    num_tuile_vide = n * n
    actuelle = num_tuile_vide - 1#position de la tuile vide
    for k in range(...):
        prochaine = choice(...)
        valeurs[actuelle] = valeurs[...]
        valeurs[prochaine] = ...
        actuelle = prochaine
    return en_grille(valeurs, n)
```

<div class="sl-steps" start="12" markdown>

12. Recopier et compléter les lignes 7 à 10 de la fonction `melange_graphe`.

    //// html | div.reponse
    ```python linenums="7"
        for k in range(nb_dep):
            prochaine = choice(graphe[actuelle])
            valeurs[actuelle] = valeurs[prochaine]
            valeurs[prochaine] = num_tuile_vide
    ```

    La tuile voisine glisse à la place de la tuile vide, et la tuile vide prend sa place. Remarque&nbsp;: la ligne 4 reproduit l’erreur de la question 2&nbsp;; pour que la tuile vide vaille bien `n * n`, il faudrait écrire `#!py valeurs = [i for i in range(1, n*n + 1)]`.
    ////

</div>

## Exercice 3 – Covoiturage entre sites

*Cet exercice porte sur les bases de données ainsi que les structures de file et de graphe.*

### Partie A

Dans cette partie, on pourra utiliser les clauses du langage SQL pour&nbsp;:

* construire des requêtes d’interrogation à l’aide de `#!sql SELECT`, `#!sql FROM`, `#!sql WHERE` (avec les opérateurs logiques `#!sql AND` et `#!sql OR`), `#!sql JOIN ... ON`&nbsp;;
* construire des requêtes d’insertion et de mise à jour à l’aide de `#!sql UPDATE`, `#!sql INSERT` et `#!sql DELETE`&nbsp;;
* affiner les recherches à l’aide de `#!sql DISTINCT` et `#!sql ORDER BY`.

Dans une entreprise qui possède plusieurs sites de production, on met en place une application de covoiturage pour aider les salariés à limiter leurs déplacements en voiture individuelle, et ainsi, diminuer l’empreinte carbone de l’entreprise. Avec cette application, chaque membre du personnel peut proposer un trajet ou s’inscrire sur un trajet proposé.

L’application repose sur une base de données avec trois tables, que l’on décrit par le schéma suivant où les attributs qui servent de clé primaire sont soulignés et les attributs qui servent de clé étrangère sont précédés du caractère #.

![](assets/26-NSIJ2ME1-3.1.svg){ .center-img }
/// caption
Figure 1. Schéma de la base de données.
///

<div class="sl-steps" markdown>

1. Expliquer pourquoi les attributs `nom` et `prenom` n’ont pas été retenus comme clé primaire de la table `#!sql utilisateur`.

    //// html | div.reponse
    Une clé primaire doit identifier chaque utilisateur de façon unique. Or deux salariés peuvent porter les mêmes nom et prénom (homonymes)&nbsp;: le couple `(nom, prenom)` ne garantit pas l’unicité.
    ////

</div>

Les attributs `id_utilisateur` et `id_trajet` sont des nombres entiers.

<div class="sl-steps" start="2" markdown>

2. Justifier que les attributs de la relation `#!sql inscription` sont aussi des nombres entiers.

    //// html | div.reponse
    Ce sont des clés étrangères&nbsp;: `trajet` référence `id_trajet` de la table `#!sql trajet` et `passager` référence `id_utilisateur` de la table `#!sql utilisateur`. Une clé étrangère prend ses valeurs dans le même domaine que l’attribut qu’elle référence&nbsp;: ce sont donc des entiers.
    ////

</div>

La requête&nbsp;:

```sql
SELECT *
FROM trajet
WHERE heure > '2026-06-19 00:00:00'
      AND heure < '2026-06-20 00:00:00';
```

renvoie le tableau suivant&nbsp;:

<div class="center-table" markdown>
| id_trajet | depart | arrivee | heure | nb_places | conducteur |
|:---:|:---:|:---:|:---:|:---:|:---:|
| 1291 | Liverdun | Toul | 2026-06-19 07:30:00 | 3 | 25 |
| 1292 | Allain | Nancy | 2026-06-19 07:45:00 | 2 | 30 |
| 1293 | Messein | Nancy | 2026-06-19 08:00:00 | 2 | 10 |
| 1294 | Nancy | Messein | 2026-06-19 18:20:00 | 2 | 10 |
| 1295 | Nancy | Allain | 2026-06-19 17:45:00 | 3 | 25 |
| 1296 | Toul | Liverdun | 2026-06-19 18:00:00 | 2 | 30 |
</div>
/// caption
Table `trajet`
///

Avec des requêtes adaptées, on peut obtenir les informations suivantes concernant les inscriptions et les utilisateurs concernés par ces trajets&nbsp;:

<div class="center-table" markdown>
| trajet | passager |
|:---:|:---:|
| 1291 | 4 |
| 1291 | 15 |
| 1291 | 38 |
| 1292 | 18 |
| 1295 | 4 |
| 1295 | 15 |
| 1295 | 38 |
| 1296 | 18 |
</div>
/// caption
Table `inscription`
///

<div class="center-table" markdown>
| id_utilisateur | nom | prenom |
|:---:|:---:|:---:|
| 4 | Mizab | Yasmine |
| 10 | Di Maria | Alexis |
| 15 | Rey | Maxime |
| 18 | Nguema | Basil |
| 25 | Daniel | Valérie |
| 30 | Sanches | Nathalie |
| 38 | Fabre | Clément |
</div>
/// caption
Table `utilisateur`
///

<div class="sl-steps" start="3" markdown>

3. Recopier et compléter la requête suivante afin de connaître le nombre de passagers inscrits sur le trajet n°&nbsp;1291.

    ```sql
    SELECT COUNT(*)
    FROM ...
    WHERE ...;
    ```

    //// html | div.reponse
    ```sql
    SELECT COUNT(*)
    FROM inscription
    WHERE trajet = 1291;
    ```

    Sur l’extrait donné, cette requête renvoie 3.
    ////

4. Écrire une requête permettant d’obtenir la liste des trajets qui arrivent à Nancy le 19 juin 2026 dans l’ordre croissant de l’heure de départ.

    //// html | div.reponse
    ```sql
    SELECT *
    FROM trajet
    WHERE arrivee = 'Nancy'
      AND heure > '2026-06-19 00:00:00'
      AND heure < '2026-06-20 00:00:00'
    ORDER BY heure;
    ```
    ////

</div>

On suppose que le trajet n°&nbsp;1295 a été ajouté dans la base de données lors de sa création par une simple requête et qu’il n’a pas été modifié depuis.

<div class="sl-steps" start="5" markdown>

5. Écrire une requête qui aurait permis d’ajouter le trajet n°&nbsp;1295 dans la base de données lors de sa création.

    //// html | div.reponse
    ```sql
    INSERT INTO trajet
    VALUES (1295, 'Nancy', 'Allain', '2026-06-19 17:45:00', 3, 25);
    ```
    ////

6. Écrire une requête permettant de modifier l’heure de départ à 18h40 pour le trajet n°&nbsp;1294. On pourra utiliser les valeurs présentes dans les tableaux extraits de la base de données.

    //// html | div.reponse
    ```sql
    UPDATE trajet
    SET heure = '2026-06-19 18:40:00'
    WHERE id_trajet = 1294;
    ```
    ////

</div>

Pour supprimer le trajet de 18h00 entre Toul et Liverdun, on essaye la requête suivante&nbsp;:

```sql
DELETE FROM trajet
WHERE id_trajet=1296;
```

Le gestionnaire de base de données donne alors l’erreur suivante&nbsp;:

```text
ERROR 1451 (23000) at line 95 in file: 'covoit.sql': Cannot
delete or update a parent row: a foreign key constraint fails
```

<div class="sl-steps" start="7" markdown>

7. Expliquer en détail les raisons de cette erreur.

    //// html | div.reponse
    La table `#!sql inscription` contient la ligne `(1296, 18)`&nbsp;: Basil Nguema est inscrit sur ce trajet. Son attribut `trajet` est une clé étrangère qui référence `trajet.id_trajet`. Supprimer le trajet 1296 laisserait une inscription pointant vers un trajet inexistant&nbsp;: la **contrainte d’intégrité référentielle** serait violée, le SGBD refuse donc la suppression. Il faut d’abord supprimer les inscriptions à ce trajet&nbsp;:

    ```sql
    DELETE FROM inscription WHERE trajet = 1296;
    ```
    ////

8. Écrire une requête permettant d’obtenir la liste des noms et prénoms des passagers transportés au moins une fois par l’utilisatrice dont l’identifiant est 25.

    //// html | div.reponse
    ```sql
    SELECT DISTINCT utilisateur.nom, utilisateur.prenom
    FROM utilisateur
    JOIN inscription ON inscription.passager = utilisateur.id_utilisateur
    JOIN trajet ON trajet.id_trajet = inscription.trajet
    WHERE trajet.conducteur = 25;
    ```

    `#!sql DISTINCT` évite qu’un passager transporté plusieurs fois apparaisse plusieurs fois. Sur l’extrait, on obtient Mizab Yasmine, Rey Maxime et Fabre Clément.
    ////

</div>

### Partie B

Alice, Maxime, Valérie et Clément doivent choisir un point de rendez-vous pour leur trajet de covoiturage. Ils ont identifié trois points de rendez-vous possibles. Dans le graphe suivant&nbsp;:

* les sommets A, M, C, et V représentent les domiciles des quatre covoitureurs&nbsp;;
* les sommets P1, P2, et P3 représentent les points de rendez-vous possibles&nbsp;;
* les arêtes représentent des trajets entre ces lieux qui possèdent tous approximativement les mêmes conditions de parcours (distance et durée).

![](assets/26-NSIJ2ME1-3.2.svg){ .center-img }
/// caption
Figure 2. Graphe des domiciles et points de rendez-vous.
///

<div class="sl-steps" start="9" markdown>

9. Écrire un dictionnaire Python représentant le graphe de la figure 2. Ce dictionnaire doit associer à chaque sommet la liste de ses sommets voisins.

    //// html | div.reponse
    ```python
    graphe = {
        "A": ["P1", "P2", "P3"],
        "C": ["P1", "P2"],
        "M": ["P2", "P3", "V"],
        "V": ["M"],
        "P1": ["C", "A"],
        "P2": ["C", "A", "M"],
        "P3": ["A", "M"],
    }
    ```
    ////

</div>

On utilise la fonction `dico_distance` donnée ci-après pour déterminer toutes les distances en nombre d’arêtes entre un point de rendez-vous et les autres sommets du graphe.

```python linenums="1"
def dico_distance(graphe, depart):
    """ graphe : dictionnaire
        {sommet : liste de sommets adjacents }
        depart : un sommet du graphe
        renvoie un dictionnaire
        {sommet atteignable depuis depart :
        distance entre depart et ce sommet }"""

    # initialisation d'une file
    file = File()
    file.inserer(depart)

    # initialisation du dictionnaire de sortie
    dico = {depart : 0}

    while not file.est_vide():
        # extraire le prochain sommet à explorer
        sommet = file.extraire()
        # pour chaque voisin encore non atteint
        for voisin in graphe[sommet]:
            if voisin not in dico:
                # attribuer la distance à ce voisin
                dico[voisin] = dico[sommet] + 1
                # placer ce voisin dans la file
                # pour une exploration future
                file.inserer(voisin)
    return dico
```

La fonction `dico_distance` utilise une file pour gérer l’ordre d’exploration des sommets du graphe. Cette file est implémentée avec une classe `File`. En tapant la commande `help(File)` dans la console de Python on obtient&nbsp;:

```text
class File(builtins.object)
 | Methods defined here:
 |
 | __init__(self)
 |      initialise une file vide
 |
 | consulter(self)
 |      renvoie le premier élément disponible
 |         sans le retirer de la file
 |      lève une exception IndexError si la file est vide
 |
 | est_vide(self)
 |      renvoie True si la file est vide, False sinon
 |
 | extraire(self)
 |      renvoie le premier élément disponible et
 |         le retire de la file
 |      lève une exception IndexError si la file est vide
 |
 | inserer(self, element)
 |      ajoute l'élément donné dans la file
```

<div class="sl-steps" start="10" markdown>

10. Rappeler le principe de fonctionnement d’une file.

    //// html | div.reponse
    Une file fonctionne selon le principe **FIFO** (*First In, First Out*, premier entré, premier sorti)&nbsp;: les éléments sont extraits dans l’ordre où ils ont été insérés, comme dans une file d’attente.
    ////

11. Donner un ordre possible d’insertion des sommets dans la file lorsqu’on applique la fonction `dico_distance` sur le graphe de la figure 2 avec le sommet P1 pour sommet de départ.

    //// html | div.reponse
    Avec le dictionnaire de la question 9&nbsp;: **P1, C, A, P2, P3, M, V**.

    P1 est inséré au départ. On extrait P1&nbsp;: on insère C et A (distance 1). On extrait C&nbsp;: on insère P2 (distance 2). On extrait A&nbsp;: P2 est déjà atteint, on insère P3 (distance 2). On extrait P2&nbsp;: on insère M (distance 3). On extrait P3, puis M&nbsp;: on insère V (distance 4).
    ////

12. Donner le nom du type de parcours de graphe utilisé dans la fonction `dico_distance`.

    //// html | div.reponse
    C’est un **parcours en largeur** (l’utilisation d’une file en est caractéristique).
    ////

</div>

On définit l’excentricité d’un sommet dans un graphe comme la plus grande distance parmi les distances entre ce sommet et un autre sommet quelconque du graphe.

<div class="sl-steps" start="13" markdown>

13. Recopier et compléter la fonction `excentricite` suivante qui calcule l’excentricité d’un sommet dans un graphe. L’utilisation de la fonction `max`, disponible sans importation, n’est pas autorisée.

    ```python linenums="1"
    def excentricite(graphe, sommet):
        """ graphe : dictionnaire
            {sommet : liste de sommets adjacents }
            renvoie l'excentricité de sommet
            dans le graphe (int) """
        dico = dico_distance(graphe, sommet)
        ...
        ...
        ...
        ...
        ...
    ```

    //// html | div.reponse
    ```python linenums="1"
    def excentricite(graphe, sommet):
        """ graphe : dictionnaire
            {sommet : liste de sommets adjacents }
            renvoie l'excentricité de sommet
            dans le graphe (int) """
        dico = dico_distance(graphe, sommet)
        ecc = 0
        for s in dico:
            if dico[s] > ecc:
                ecc = dico[s]
        return ecc
    ```
    ////

14. Donner, en le justifiant avec un indicateur, le meilleur point de rendez-vous pour ces quatre personnes (Alice, Maxime, Valérie et Clément).

    //// html | div.reponse
    Distances (en nombre d’arêtes) des domiciles aux points de rendez-vous&nbsp;:

    /// html | div.center-table
    | | A | C | M | V | Excentricité | Total |
    |:---:|:---:|:---:|:---:|:---:|:---:|:---:|
    | P1 | 1 | 1 | 3 | 4 | 4 | 9 |
    | P2 | 1 | 1 | 1 | 2 | 2 | 5 |
    | P3 | 1 | 3 | 1 | 2 | 3 | 7 |
    ///

    Le meilleur point de rendez-vous est **P2**&nbsp;: c’est le sommet d’excentricité minimale (personne n’a plus de 2 trajets à faire), et la somme des distances parcourues y est aussi la plus faible.
    ////

</div>
