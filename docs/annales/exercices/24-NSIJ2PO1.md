---
hide:
  - navigation
---

[:lucide-arrow-left: Retour aux sujets](../index.md#sujets-2024){ .retour }

# Sujet 2024 Polynésie Jour 2

/// html | div.pdf-links
[:lucide-file-down: Sujet complet](../pdfs/24-NSIJ2PO1.pdf){ download="24-NSIJ2PO1.pdf" }
[:lucide-file-down: Exercice 1](../pdfs/24-NSIJ2PO1-1.pdf){ download="24-NSIJ2PO1-1.pdf" }
[:lucide-file-down: Exercice 2](../pdfs/24-NSIJ2PO1-2.pdf){ download="24-NSIJ2PO1-2.pdf" }
[:lucide-file-down: Exercice 3](../pdfs/24-NSIJ2PO1-3.pdf){ download="24-NSIJ2PO1-3.pdf" }
///


## Exercice 1 – Excursions

*Cet exercice porte sur les structures de données FILE et PILE, les graphes et les algorithmes de parcours.*

### Partie A

Une agence de voyages organise différentes excursions dans une région de France et propose la visite de certaines villes. Ces excursions peuvent être visualisées sur le graphe ci-dessous&nbsp;: les sommets désignent les villes, les arêtes représentent les routes pouvant être empruntées pour relier deux villes et les poids des arêtes représentent des distances, exprimées en kilomètre.

![](assets/24-NSIJ2PO1-1.1.svg){ .center-img }
/// caption
Figure 1. Graphe pondéré
///

<div class="sl-steps" markdown>

1. Déterminer le plus court chemin allant du sommet Mp au sommet Nc et préciser la longueur, en kilomètres, de ce chemin. Aucune justification n’est attendue.

    //// html | div.reponse
    **Mp → Ar → Ax → Nc**, de longueur 80 + 76 + 176 = **332 km**.

    (Par exemple, Mp → Ar → Mr → Ax → Nc mesure 80 + 95 + 33 + 176 = 384 km et Mp → Ar → Mr → Nc mesure 378 km.)
    ////

</div>

On souhaite toujours se rendre du sommet Mp au sommet Nc mais en visitant le minimum de villes.

<div class="sl-steps" start="2" markdown>

1. Déterminer les deux chemins possibles.

    //// html | div.reponse
    Nc n’est voisin ni de Mp ni des voisins de Mp (Ar et Ni). Il faut donc au moins trois arêtes, et deux chemins y parviennent&nbsp;:

    * **Mp → Ar → Ax → Nc**&nbsp;;
    * **Mp → Ar → Mr → Nc**.
    ////

</div>

### Partie B

L’agence souhaite proposer un itinéraire permettant de visiter toutes les villes. On appelle G le graphe non pondéré ci-dessous.

![](assets/24-NSIJ2PO1-1.2.svg){ .center-img }
/// caption
Figure 2. Graphe non pondéré
///

On choisit d’implémenter un graphe par listes d’adjacence, à l’aide d’un dictionnaire, en langage Python, dont&nbsp;:

* les clés sont les sommets du graphe&nbsp;;
* la valeur associée à une clé est la liste des voisins de ce sommet clé.

Les sommets sont de type `str`.

<div class="sl-steps" start="3" markdown>

1. Donner l’implémentation, en langage Python, du graphe de la figure 2. Le dictionnaire obtenu sera stocké dans une variable nommée `G`. Afin de faciliter la notation manuscrite ainsi que la lisibilité, écrire chaque couple clé/valeur sur une nouvelle ligne.

    //// html | div.reponse
    Les voisins sont rangés ici dans l’ordre alphabétique (les résultats des questions suivantes dépendent de cet ordre)&nbsp;:

    ```python
    G = {'Ar': ['Ax', 'Mp', 'Mr', 'Ni'],
         'Av': ['Ax', 'Mr', 'Ni'],
         'Ax': ['Ar', 'Av', 'Di', 'Mr', 'Nc', 'To'],
         'Di': ['Ax', 'Nc'],
         'Mp': ['Ar', 'Ni'],
         'Mr': ['Ar', 'Av', 'Ax', 'Nc', 'To'],
         'Nc': ['Ax', 'Di', 'Mr', 'To'],
         'Ni': ['Ar', 'Av', 'Mp'],
         'To': ['Ax', 'Mr', 'Nc']}
    ```
    ////

</div>

On considère une file.

<div class="sl-steps" start="4" markdown>

1. Indiquer la signification des lettres dans les acronymes LIFO et FIFO.

    //// html | div.reponse
    * LIFO&nbsp;: *Last In, First Out* (dernier entré, premier sorti)&nbsp;;
    * FIFO&nbsp;: *First In, First Out* (premier entré, premier sorti).
    ////

1. Indiquer l’acronyme utilisé pour désigner la structure de file.

    //// html | div.reponse
    **FIFO** (la pile est une structure LIFO).
    ////

</div>

Voici, en langage Python, les opérations pouvant être effectuées sur une telle file&nbsp;:

* `creerFile()`&nbsp;: renvoie une file vide&nbsp;;
* `estVide(F)`&nbsp;: renvoie `True` si la file `F` est vide et `False` sinon&nbsp;;
* `enfiler(F, e)`&nbsp;: ajoute l’élément `e` dans la file `F`&nbsp;;
* `defiler(F)`&nbsp;: renvoie l’élément à la tête de la file `F` en le retirant de la file `F`.

On donne la fonction `parcours` ci-dessous. Cette fonction prend en paramètres un dictionnaire `graphe` représentant un graphe sous la forme de listes d’adjacence, et une chaîne de caractères `sommet` représentant un sommet du graphe.

```python linenums="1"
def parcours(graphe, sommet):
    f = creerFile()
    enfiler(f, sommet)
    visite = [sommet]
    while not estVide(f):
        s = defiler(f)
        for v in graphe[s]:
            if not (v in visite):
                visite.append(v)
                enfiler(f, v)
    return visite
```

<div class="sl-steps" start="6" markdown>

1. Donner le résultat renvoyé par l’appel `parcours(G, 'Av')`.

    //// html | div.reponse
    Avec le dictionnaire de la question 3&nbsp;:

    ```python
    ['Av', 'Ax', 'Mr', 'Ni', 'Ar', 'Di', 'Nc', 'To', 'Mp']
    ```

    On visite d’abord les voisins de Av (Ax, Mr, Ni), puis les voisins non visités de Ax (Ar, Di, Nc, To), et enfin Mp, voisin de Ni.
    ////

1. Recopier, parmi les deux propositions ci-dessous, celle qui correspond au type de parcours de graphe réalisé par la fonction `parcours`&nbsp;:
    * proposition A&nbsp;: parcours en largeur&nbsp;;
    * proposition B&nbsp;: parcours en profondeur.

    //// html | div.reponse
    **Proposition A&nbsp;: parcours en largeur** (il utilise une file).
    ////

</div>

Dans la suite de l’exercice, la distance entre deux sommets désignera le nombre d’arêtes séparant ces deux sommets. Ainsi définie, la distance entre les sommets Mp et Nc du graphe de la figure 2 est 3.

<div class="sl-steps" start="8" markdown>

1. En modifiant la fonction `parcours`, écrire une fonction `distance` ayant pour paramètres `graphe`, un dictionnaire représentant un graphe sous la forme de listes d’adjacence, et une chaîne de caractères `sommet` représentant un sommet du graphe. Cette fonction renvoie un dictionnaire tel que&nbsp;:
    * les clés sont les sommets du graphe&nbsp;;
    * la valeur associée à une clé est la distance entre ce sommet clé et le sommet d’origine `sommet`.

    //// html | div.reponse
    Dans un parcours en largeur, un sommet découvert depuis `s` est à distance `dist[s] + 1` de l’origine. Le dictionnaire remplace la liste `visite`&nbsp;:

    ```python linenums="1"
    def distance(graphe, sommet):
        f = creerFile()
        enfiler(f, sommet)
        dist = {sommet: 0}
        while not estVide(f):
            s = defiler(f)
            for v in graphe[s]:
                if not (v in dist):
                    dist[v] = dist[s] + 1
                    enfiler(f, v)
        return dist
    ```
    ////

1. Donner le résultat renvoyé par l’appel `distance(G, 'Av')`.

    //// html | div.reponse
    ```python
    {'Av': 0, 'Ax': 1, 'Mr': 1, 'Ni': 1, 'Ar': 2, 'Di': 2, 'Nc': 2, 'To': 2, 'Mp': 2}
    ```
    ////

</div>

On considère une pile. Voici, en langage Python, les opérations pouvant être effectuées sur une telle pile&nbsp;:

* `creerPile()`&nbsp;: renvoie une pile vide&nbsp;;
* `estVide(P)`&nbsp;: renvoie `True` si la pile `P` est vide et `False` sinon&nbsp;;
* `empiler(P, e)`&nbsp;: ajoute l’élément `e` au sommet de la pile `P`&nbsp;;
* `depiler(P)`&nbsp;: renvoie le sommet de la pile `P` en le retirant de la pile `P`.

On donne, ci-dessous, le pseudo-code d’un algorithme de parcours d’un graphe G à partir d’un sommet s&nbsp;:

```text linenums="1"
créer une pile p
empiler s dans p
créer une liste visite contenant s
tant que p n'est pas vide
     x = depiler p
     si x n’est pas dans la liste visite
         ajouter x à la liste visite
         pour chaque voisin v de x
              empiler v dans p
         fin pour
     fin si
fin tant que
renvoyer visite
```

<div class="sl-steps" start="10" markdown>

1. Traduire, dans le corps d’une fonction Python nommée `parcours2`, l’algorithme en pseudo-code donné précédemment. Cette fonction prendra pour paramètres `G`, un dictionnaire représentant un graphe sous la forme de listes d’adjacence, et une chaîne de caractères `s` représentant un sommet du graphe.

    //// html | div.reponse
    ```python linenums="1"
    def parcours2(G, s):
        p = creerPile()
        empiler(p, s)
        visite = [s]
        while not estVide(p):
            x = depiler(p)
            if not (x in visite):
                visite.append(x)
                for v in G[x]:
                    empiler(p, v)
        return visite
    ```
    ////

1. Donner un résultat possible renvoyé par l’appel `parcours2(G, 'Av')`.

    //// html | div.reponse
    **Attention**&nbsp;: tel qu’il est écrit, l’algorithme place `s` dans `visite` dès le départ (ligne 3). Quand on dépile `'Av'`, il est déjà visité&nbsp;: ses voisins ne sont jamais empilés, la pile est vide et la fonction renvoie seulement `['Av']`.

    L’algorithme voulu (parcours en profondeur) part d’une liste `visite` **vide** (`visite = []` à la ligne 4). Avec le dictionnaire de la question 3, on obtient alors&nbsp;:

    ```python
    ['Av', 'Ni', 'Mp', 'Ar', 'Mr', 'To', 'Nc', 'Di', 'Ax']
    ```

    Les voisins sont empilés dans l’ordre alphabétique, donc c’est le dernier, Ni, qui est dépilé en premier.
    ////

</div>


## Exercice 2 – Arbres binaires de recherche

*Cet exercice porte sur les arbres binaires de recherche, la POO et la récursivité.*

Nous disposons d’une classe `ABR` pour les arbres binaires de recherche dont les clés sont des entiers&nbsp;:

```python linenums="1"
class ABR():
    def __init__(self) :
        # Initialise une instance d'ABR vide.

    def cle(self):
        # Renvoie la clé de la racine de l'instance d'ABR.

    def sad(self):
        # Renvoie le sous-arbre droit de l'instance d'ABR.

    def sag(self):
        # Renvoie le sous-arbre gauche de l'instance d'ABR.

    def est_vide(self):
        # Renvoie True si l'instance d'ABR est vide et False sinon.

    def inserer(self, cle_a_inserer):
        # Insère cle_a_inserer à sa place dans l'instance d'ABR.
```

Considérons ci-dessous trois arbres binaires de recherche&nbsp;:

![](assets/24-NSIJ2PO1-2.1.svg){ .center-img }

Dans tout l’exercice, nous ferons référence à ces trois arbres binaires de recherche et utiliserons la classe `ABR` et ses méthodes.

### Partie A

<div class="sl-steps" markdown>

1. Un arbre est une structure de données hiérarchique dont chaque élément est un nœud.
Recopier et compléter le texte ci-dessous en choisissant des expressions parmi *au maximum*, *au minimum*, *exactement*, *feuille*, *racine*, *sous-arbre gauche* et *sous-arbre droit*&nbsp;:
    * Le nœud initial est appelé ... .
    * Un nœud qui n’a pas de fils est appelé ... .
    * Un arbre binaire est un arbre dans lequel chaque nœud a ... deux fils.
    * Un arbre binaire de recherche est un arbre binaire dans lequel tout nœud est associé à une clé qui est&nbsp;:
        * supérieure à chaque clé de tous les nœuds de son ...
        * inférieure à chaque clé de tous les nœuds de son ... .

    //// html | div.reponse
    * Le nœud initial est appelé **racine**.
    * Un nœud qui n’a pas de fils est appelé **feuille**.
    * Un arbre binaire est un arbre dans lequel chaque nœud a **au maximum** deux fils.
    * Un arbre binaire de recherche est un arbre binaire dans lequel tout nœud est associé à une clé qui est&nbsp;:
        * supérieure à chaque clé de tous les nœuds de son **sous-arbre gauche**&nbsp;;
        * inférieure à chaque clé de tous les nœuds de son **sous-arbre droit**.
    ////

1. Donner dans l’ordre les clés obtenues lors du parcours préfixe de l’arbre n^o^&nbsp;1.

    //// html | div.reponse
    1, 0, 2, 3, 4, 5, 6
    ////

1. Donner dans l’ordre les clés obtenues lors du parcours suffixe, également appelé postfixe, de l’arbre n^o^&nbsp;2.

    //// html | div.reponse
    0, 1, 2, 6, 5, 4, 3
    ////

1. Donner dans l’ordre les clés obtenues lors du parcours infixe de l’arbre n^o^&nbsp;3.

    //// html | div.reponse
    0, 1, 2, 3, 4, 5, 6 (le parcours infixe d’un ABR donne toujours les clés dans l’ordre croissant).
    ////

1. Recopier et compléter les instructions ci-dessous afin de définir puis de construire, en y insérant les clés dans un ordre correct (il y a plusieurs possibilités, on en demande une), les trois instances de la classe `ABR` qui correspondent aux trois arbres binaires de recherche représentés plus haut.

    ```python linenums="1"
    arbre_no1 = ...
    arbre_no2 = ...
    arbre_no3 = ...
    for cle_a_inserer in [..., ..., ..., ..., ..., ..., ...]:
        arbre_no1....
    for cle_a_inserer in [..., ..., ..., ..., ..., ..., ...]:
        arbre_no2....
    for cle_a_inserer in [..., ..., ..., ..., ..., ..., ...]:
        arbre_no3....
    ```

    //// html | div.reponse
    Il suffit d’insérer chaque nœud après son père, par exemple dans l’ordre d’un parcours préfixe&nbsp;:

    ```python linenums="1"
    arbre_no1 = ABR()
    arbre_no2 = ABR()
    arbre_no3 = ABR()
    for cle_a_inserer in [1, 0, 2, 3, 4, 5, 6]:
        arbre_no1.inserer(cle_a_inserer)
    for cle_a_inserer in [3, 2, 1, 0, 4, 5, 6]:
        arbre_no2.inserer(cle_a_inserer)
    for cle_a_inserer in [3, 1, 0, 2, 5, 4, 6]:
        arbre_no3.inserer(cle_a_inserer)
    ```
    ////

1. Voici le code de la méthode `hauteur` de la classe `ABR` qui renvoie la hauteur d’une instance d’ABR&nbsp;:

    ```python linenums="1"
    def hauteur(self):
        if self.est_vide() :
            return -1
        else :
            return 1 + max(self.sag().hauteur(),
                           self.sad().hauteur())
    ```

    Donner, en utilisant cette méthode, la hauteur des trois instances `arbre_no1`, `arbre_no2` et `arbre_no3` de la classe `ABR` définies plus haut et qui correspondent aux trois arbres représentés plus haut.

    //// html | div.reponse
    Avec cette convention (arbre vide&nbsp;: −1, arbre réduit à une feuille&nbsp;: 0), la hauteur est le nombre d’arêtes de la plus longue branche&nbsp;:

    * `arbre_no1`&nbsp;: **5** (branche 1 – 2 – 3 – 4 – 5 – 6)&nbsp;;
    * `arbre_no2`&nbsp;: **3** (branches 3 – 2 – 1 – 0 et 3 – 4 – 5 – 6)&nbsp;;
    * `arbre_no3`&nbsp;: **2**.
    ////

1. Recopier et compléter le code de la méthode `est_present` ci-dessous qui renvoie `True` si la clé `cle_a_rechercher` est présente dans l’instance d’ABR et `False` sinon&nbsp;:

    ```python linenums="1"
    def est_present(self, cle_a_rechercher):
        if self.est_vide() :
            return ...
        elif cle_a_rechercher == self.cle() :
            return ...
        elif cle_a_rechercher < self.cle() :
            return ...
        else :
            return ...
    ```

    //// html | div.reponse
    ```python linenums="1"
    def est_present(self, cle_a_rechercher):
        if self.est_vide() :
            return False
        elif cle_a_rechercher == self.cle() :
            return True
        elif cle_a_rechercher < self.cle() :
            return self.sag().est_present(cle_a_rechercher)
        else :
            return self.sad().est_present(cle_a_rechercher)
    ```

    (L’énoncé nomme la méthode tantôt `est_present`, tantôt `est_presente`.)
    ////

1. Expliquer quelle instruction, parmi les trois ci-dessous, nécessitera le moins d’appels récursifs avant de renvoyer son résultat&nbsp;:
    * `arbre_no1.est_presente(7)`
    * `arbre_no2.est_presente(7)`
    * `arbre_no3.est_presente(7)`

    //// html | div.reponse
    7 est plus grand que toutes les clés&nbsp;: la recherche descend toujours à droite jusqu’à un sous-arbre vide.

    * `arbre_no1`&nbsp;: 1 → 2 → 3 → 4 → 5 → 6 → vide, soit 6 appels récursifs&nbsp;;
    * `arbre_no2`&nbsp;: 3 → 4 → 5 → 6 → vide, soit 4 appels récursifs&nbsp;;
    * `arbre_no3`&nbsp;: 3 → 5 → 6 → vide, soit 3 appels récursifs.

    C’est **`arbre_no3.est_presente(7)`** qui en nécessite le moins&nbsp;: l’arbre n^o^&nbsp;3 est le moins haut, et le nombre d’appels est au plus égal à sa hauteur plus 1.
    ////

</div>

### Partie B

<div class="sl-steps" start="9" markdown>

1. On rappelle que la fonction `abs(x)` renvoie la valeur absolue de `x`. Par exemple&nbsp;:

    ```pycon
    >>> abs(3)
    3
    >>> abs(-2)
    2
    ```

    On donne la méthode `est_partiellement_equilibre(self)` de la classe `ABR`. Cette méthode renvoie `True` si l’instance de la classe `ABR` est l’implémentation d’un arbre partiellement équilibré et `False` sinon&nbsp;:

    ```python linenums="1"
    def est_partiellement_equilibre(self) :
        if self.est_vide() :
            return True
        return abs(self.sag().hauteur() - self.sad().hauteur() ) <= 1)
    ```

    Expliquer ce qu’on appelle ici un arbre partiellement équilibré.

    //// html | div.reponse
    Un arbre est partiellement équilibré s’il est vide, ou si les hauteurs de ses sous-arbres gauche et droit (ceux de la **racine** seulement) diffèrent d’au plus 1.

    (La ligne 4 de l’énoncé contient une parenthèse fermante en trop.)
    ////

</div>

Un arbre binaire est équilibré s’il est partiellement équilibré et si ses deux sous-arbres, droit et gauche, sont eux-mêmes équilibrés. Un arbre vide est considéré comme équilibré.

<div class="sl-steps" start="10" markdown>

1. Justifier que, parmi les trois arbres définis plus haut, deux sont partiellement équilibrés.

    //// html | div.reponse
    * Arbre n^o^&nbsp;1&nbsp;: sous-arbre gauche de hauteur 0 (le nœud 0), sous-arbre droit de hauteur 4 (2 – 3 – 4 – 5 – 6)&nbsp;: écart de 4, **non**.
    * Arbre n^o^&nbsp;2&nbsp;: hauteurs 2 (2 – 1 – 0) et 2 (4 – 5 – 6)&nbsp;: écart de 0, **oui**.
    * Arbre n^o^&nbsp;3&nbsp;: hauteurs 1 et 1&nbsp;: écart de 0, **oui**.

    Les arbres n^o^&nbsp;2 et n^o^&nbsp;3 sont partiellement équilibrés.
    ////

1. Justifier que, parmi les trois arbres définis plus haut, un seul est équilibré.

    //// html | div.reponse
    * L’arbre n^o^&nbsp;1 n’est pas partiellement équilibré, donc pas équilibré.
    * Dans l’arbre n^o^&nbsp;2, le sous-arbre de racine 2 a un sous-arbre gauche de hauteur 1 (1 – 0) et un sous-arbre droit vide (hauteur −1)&nbsp;: l’écart vaut 2. Ce sous-arbre n’est pas équilibré, donc l’arbre n^o^&nbsp;2 non plus.
    * Dans l’arbre n^o^&nbsp;3, la racine et les nœuds 1 et 5 ont des sous-arbres de même hauteur, et les feuilles sont équilibrées (deux sous-arbres vides)&nbsp;: il est équilibré.

    Seul l’arbre n^o^&nbsp;3 est équilibré.
    ////

1. Définir et coder la méthode récursive `est_equilibre` de la classe `ABR` qui renvoie `True` si l’instance de la classe `ABR` est l’implémentation d’un arbre équilibré et `False` sinon.

    //// html | div.reponse
    On traduit directement la définition&nbsp;:

    ```python linenums="1"
    def est_equilibre(self):
        if self.est_vide():
            return True
        return (self.est_partiellement_equilibre()
                and self.sag().est_equilibre()
                and self.sad().est_equilibre())
    ```
    ////

</div>


## Exercice 3 – Réseau d’un hôpital

*Cet exercice porte sur les protocoles réseau, les bases de données relationnelles et les requêtes SQL, l’algorithmique et la programmation en Python.*

*Cet exercice est composé de 3 parties indépendantes. Il est noté sur 8 points, ou sur 6 points en enlevant la partie A.*

### Partie A&nbsp;: Le réseau informatique d’un hôpital

Dans un hôpital, le service informatique a créé le réseau ci-dessous&nbsp;:

![](assets/24-NSIJ2PO1-3.1.svg){ .center-img }
/// caption
Figure 1. Réseau informatique de l’hôpital
///

Dans un premier temps, on s’intéresse au protocole RIP, qui minimise le nombre de sauts entre routeurs.

<div class="sl-steps" markdown>

1. Donner les chemins possibles d’un paquet de données partant du service de neurologie à destination du service d’imagerie en utilisant le protocole RIP.

    //// html | div.reponse
    Le service de neurologie est relié à R4 et celui d’imagerie à R2. R4 n’est relié qu’à R8, et R2 n’est relié qu’à R1 et R7, qui sont tous deux voisins de R8. Les chemins les plus courts (3 sauts) sont donc&nbsp;:

    * **R4 → R8 → R1 → R2**&nbsp;;
    * **R4 → R8 → R7 → R2**.
    ////

1. Recopier et compléter la table des coûts du nœud R2 selon le protocole RIP.

    /// html | div.center-table
    | Destination | Coût |
    |:-----------:|:----:|
    | R1          | 1    |
    | …           | …    |
    ///

    //// html | div.reponse
    /// html | div.center-table
    | Destination | Coût | (par)     |
    |:-----------:|:----:|:---------:|
    | R1          | 1    |           |
    | R7          | 1    |           |
    | R5          | 2    | R1        |
    | R8          | 2    | R1 ou R7  |
    | R9          | 2    | R1        |
    | R3          | 3    | R1 ou R7  |
    | R4          | 3    | R1 ou R7  |
    | R6          | 3    | R1 ou R7  |
    ///

    (La dernière colonne n’est pas demandée&nbsp;; elle indique par quel voisin passe la route.)
    ////

</div>

On s’intéresse maintenant au protocole de routage OSPF. Ce dernier cherche à minimiser la somme des coûts des liaisons entre les routeurs empruntés par un paquet.

Le coût $c$ d’une liaison est donné par&nbsp;:

$$
c = \frac{10^8}{d}
$$

où $d$ est la bande passante en bit/s de la liaison.

La bande passante des liaisons FTTH (fibre optique&nbsp;: *Fiber To The Home*) est de 10 Gbit/s et celle des liaisons FastEthernet de 100 Mbit/s.

<div class="sl-steps" start="3" markdown>

1. Calculer le coût d’une liaison de communication par la technologie FTTH.

    //// html | div.reponse
    10 Gbit/s = 10^10^ bit/s, donc $c = 10^8 / 10^{10} = $ **0,01**.

    (Pour une liaison FastEthernet, $c = 10^8 / 10^8 = 1$.)
    ////

</div>

Sur la figure 1, les liaisons sont représentées par un style de trait différent en fonction de leur débit. La légende y est indiquée en bas à gauche.

<div class="sl-steps" start="4" markdown>

1. Avec le protocole OSPF, donner le chemin pris par un paquet partant du service de neurologie à destination du service d’imagerie.

    //// html | div.reponse
    Le paquet part obligatoirement par R4 → R8 (coût 0,1). Depuis R8&nbsp;:

    * R8 → R1 → R2&nbsp;: 1 + 0,01 = 1,01&nbsp;;
    * R8 → R7 → R2&nbsp;: 1 + 0,1 = 1,1&nbsp;;
    * R8 → R9 → R1 → R2&nbsp;: 0,1 + 0,01 + 0,01 = 0,12.

    Le chemin choisi est **R4 → R8 → R9 → R1 → R2**, de coût total 0,1 + 0,12 = **0,22**.
    ////

</div>

### Partie B&nbsp;: le dossier médical d’un patient

Lorsqu’un patient se présente dans un hôpital, on lui demande sa carte de sécurité sociale (carte vitale) ainsi qu’une pièce d’identité. En effet, les secrétaires des différents services doivent mettre à jour les données du dossier médical du patient. Ainsi le dossier permet aux médecins de l’hôpital d’avoir accès aux fichiers contenant les divers examens effectués par le patient (les clichés des IRM ou radios, les résultats de ses prises de sang, …).

Pour gérer et partager toutes ces données, le service informatique de l’hôpital a créé une base de données dont le modèle relationnel est donné par le schéma présenté sur la figure 2. Sur ce schéma, un attribut souligné indique qu’il s’agit d’une clé primaire et un dièse # avant un attribut indique qu’il s’agit d’une clé étrangère.

![](assets/24-NSIJ2PO1-3.2.svg){ .center-img }
/// caption
Figure 2. Base de données de l’hôpital
///

Toutes les clés primaires de cette base de données sont de type `INT` (sauf `num_SS` qui est de type `TEXT`), les dates sont de type `DATE` (`JJ/MM/AAAA`) et tous les autres attributs sont de type `TEXT`.

L’énoncé de cet exercice utilise tout ou une partie des mots clefs du langage SQL suivants&nbsp;: `SELECT`, `DISTINCT`, `FROM`, `WHERE`, `JOIN … ON`, `UPDATE … SET`, `DELETE`, `INSERT INTO … VALUES`, `LIKE`.

La commande `LIKE 'a%'` permet de rechercher toutes les chaînes de caractères qui commencent par un «&nbsp;a&nbsp;» et `LIKE '%a'` celles qui se terminent par un «&nbsp;a&nbsp;».

<div class="center-table" markdown>

| num_SS                | Nom      | prenom  | date_naissance | lieu_naissance |
|:---------------------:|:--------:|:-------:|:--------------:|:--------------:|
| 2 95 07 75 156 189 55 | Baujean  | Emma    | 03/07/1995     | Paris          |
| 1 01 12 69 267 326 21 | Tardus   | Kylian  | 16/12/2001     | Lyon           |
| 2 12 10 33 014 673 82 | Delpuis  | Sarah   | 23/10/2012     | Bordeaux       |
| 1 90 03 37 549 312 43 | Montpart | Vincent | 30/03/1990     | Tours          |

</div>
/// caption
Patient
///

<div class="sl-steps" start="5" markdown>

1. Décrire simplement le résultat obtenu avec la requête SQL ci-dessous&nbsp;:

    ```sql
    SELECT nom,prenom FROM patient WHERE num_SS LIKE '1%';
    ```

    //// html | div.reponse
    La requête affiche le nom et le prénom des patients dont le numéro de sécurité sociale commence par 1, c’est-à-dire les patients de sexe masculin. Sur l’extrait&nbsp;: Tardus Kylian et Montpart Vincent.
    ////

1. Écrire une requête SQL permettant d’afficher le numéro de Sécurité Sociale des patients hospitalisés dans le service intitulé `orthopédique` durant l’année 2023.

    //// html | div.reponse
    Les dates étant au format `JJ/MM/AAAA`, celles de 2023 se terminent par `2023`&nbsp;:

    ```sql
    SELECT DISTINCT num_SS
    FROM hospitalisation
    WHERE service = 'orthopédique' AND date LIKE '%2023';
    ```
    ////

1. Écrire une requête SQL permettant d’afficher le type et la date de chaque examen de la patiente Mme Baujean Emma.

    //// html | div.reponse
    ```sql
    SELECT examen.type, examen.date
    FROM examen
    JOIN patient ON examen.num_SS = patient.num_SS
    WHERE patient.nom = 'Baujean' AND patient.prenom = 'Emma';
    ```
    ////

1. Écrire une requête SQL permettant d’afficher le nom et le prénom de tous les patients du médecin M. ARNOS Pierre.

    //// html | div.reponse
    Les patients d’un médecin sont ceux qui ont eu une consultation avec lui&nbsp;:

    ```sql
    SELECT DISTINCT patient.nom, patient.prenom
    FROM patient
    JOIN consultation ON consultation.num_SS = patient.num_SS
    JOIN medecin ON medecin.id_medecin = consultation.id_medecin
    WHERE medecin.nom = 'ARNOS' AND medecin.prenom = 'Pierre';
    ```
    ////

</div>

### Partie C&nbsp;: la sécurité des mots de passe d’un médecin

Pour utiliser les ordinateurs de cet hôpital, tout le personnel doit saisir son identifiant puis son mot de passe. Pour davantage de sécurité, ce dernier doit être fort et changé régulièrement.

On appelle «&nbsp;mot de passe fort&nbsp;» une chaîne de caractères composée&nbsp;:

* d’au minimum 12 caractères&nbsp;;
* d’au moins 2 majuscules&nbsp;;
* d’au moins 2 chiffres&nbsp;;
* d’au moins 2 symboles parmi `#@!?%<>=€$+-*/&`.

Par exemple, un médecin utilise le mot de passe fort&nbsp;: `@20!HôPiTaL&24#`.

On dispose des méthodes&nbsp;:

* `isalpha` qui permet de tester si un caractère est une lettre&nbsp;;
* `isupper` qui permet de tester si un caractère est une majuscule&nbsp;;
* `isdigit` qui permet de tester si un caractère est un chiffre.

```pycon
>>> 'A'.isalpha()
True
>>> 'a'.isupper()
False
>>> '5'.isdigit()
True
```

De plus, on affecte tous les symboles dans une variable globale `liste_symboles` de type `str`&nbsp;:

```python
liste_symboles = '#@!?%<>=€$+-*/&'
```

<div class="sl-steps" start="9" markdown>

1. On considère une fonction `mdp_fort` qui prend en paramètre une chaîne de caractères `mdp` et qui renvoie `True` si `mdp` est un mot de passe fort et `False` sinon.
Compléter le script de cette fonction `mdp_fort` en recopiant les lignes 2, 10, 12 et 14 sur votre copie&nbsp;:

    ```python linenums="1"
    def mdp_fort(mdp):
        if ... :
            return False
        majuscules = 0
        chiffres = 0
        symboles = 0
        for caractere in mdp :
            if caractere.isupper():
                majuscules+=1
            if ... :
                chiffres+=1
            if ... :
                symboles+=1
        if ... :
            return False
        return True
    ```

    //// html | div.reponse
    ```python linenums="2"
        if len(mdp) < 12 :
    ```

    ```python linenums="10"
            if caractere.isdigit() :
    ```

    ```python linenums="12"
            if caractere in liste_symboles :
    ```

    ```python linenums="14"
        if majuscules < 2 or chiffres < 2 or symboles < 2 :
    ```
    ////

</div>

Pour aider le personnel, le service informatique a mis en place une fonction `creation_mdp` permettant de générer aléatoirement un mot de passe. Elle prend en paramètres quatre entiers de type `int`&nbsp;:

* la longueur `n` du mot de passe&nbsp;;
* le nombre `nbr_m` de majuscules qu’il doit contenir au minimum&nbsp;;
* le nombre `nbr_c` de chiffres qu’il doit contenir au minimum&nbsp;;
* le nombre `nbr_s` de symboles qu’il doit contenir au minimum.

Cette fonction renvoie une chaîne de caractères respectant les conditions précédentes.

<div class="sl-steps" start="10" markdown>

1. Compléter le script de cette fonction `creation_mdp` en recopiant les lignes 9 et de 13 à 19 sur votre copie.

    ```python linenums="1"
    def creation_mdp(n, nbr_m, nbr_c, nbr_s):
        mdp = ''
        caracteres='abcdefghijklmnopqrstuvwxyz' + \
                     'ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789' + \
                     '#@!?%<>=€$+-*/&'
        majuscules = 0
        chiffres = 0
        symboles = 0
        while ... :
            # la variable 'c' contient un caractère
            # choisi aléatoirement dans la variable 'caracteres'
            c = choice(caracteres)
            if ... :
                ...
            if ... :
                ...
            if ... :
                ...
            mdp = ...
        return mdp
    ```

    //// html | div.reponse
    On continue à tirer des caractères tant que le mot de passe est trop court **ou** qu’un des minimums n’est pas atteint&nbsp;:

    ```python linenums="9"
        while len(mdp) < n or majuscules < nbr_m or chiffres < nbr_c or symboles < nbr_s :
    ```

    ```python linenums="13"
            if c.isupper() :
                majuscules = majuscules + 1
            if c.isdigit() :
                chiffres = chiffres + 1
            if c in liste_symboles :
                symboles = symboles + 1
            mdp = mdp + c
    ```

    Le mot de passe obtenu peut ainsi dépasser `n` caractères, si les minimums ne sont pas encore atteints au bout de `n` tirages.
    ////

</div>

Si un personnel n’utilise pas le générateur de mot de passe, il a tendance à y insérer des mots de la langue française. Par exemple, le mot de passe `@20!HôPiTaL&24#` est fort mais on y trouve le mot «&nbsp;hôpital&nbsp;».

Si un mot de passe ne contient pas de mots de 4 lettres ou plus de la langue française ou étrangère, on dit que c’est un «&nbsp;mot de passe extra fort&nbsp;».

On dispose de la variable `dicoFR` (de type `list`) qui contient tous les mots de la langue française.

On dispose également de la fonction `transforme` qui prend en paramètre une chaîne de caractères et qui renvoie une nouvelle chaîne de caractères en transformant toutes les lettres majuscules en minuscules. Par exemple&nbsp;:

```pycon
>>> transforme('@20!HôPiTaL&24#')
'@20!hôpital&24#'
```

Pour simplifier, on suppose que les mots présents dans un mot de passe sont entiers (pas d’abréviation) et sont séparés par des chiffres ou des symboles.

On considère une fonction `recherche_mot` qui prend en paramètre un mot de passe `mdp` (de type `str`) et qui renvoie des mots présents (de type `str`) dans `mdp`. Exemple&nbsp;:

```pycon
>>> recherche_mot('@20!NeUrO&24#')
['neuro']
>>> recherche_mot('Chef!14NeuroA@85!')
['Chef','Neuro']
```

<div class="sl-steps" start="11" markdown>

1. Compléter le script de cette fonction `recherche_mot` en recopiant les lignes 5, 6, 15, 16, 18 sur votre copie.

    ```python linenums="1"
    def recherche_mot(mdp):
        mot = transforme(mdp)
        trouve = []
        i = 0
        while ... :
            if ... : # si le caractère est un chiffre
                i = i+1
            elif mot[i] in liste_symboles:
                i = i+1
            else:
               # si le caractère est une lettre, on prend les
               # lettres qui la suivent jusqu'au moment où
               # on trouve un chiffre ou un symbole
                chaine = ''
                while ... :
                    chaine = ...
                    i = i+1
                ...
        return trouve
    ```

    //// html | div.reponse
    ```python linenums="5"
        while i < len(mot) :
            if mot[i].isdigit() : # si le caractère est un chiffre
    ```

    ```python linenums="15"
                while i < len(mot) and not mot[i].isdigit() and not (mot[i] in liste_symboles) :
                    chaine = chaine + mot[i]
    ```

    ```python linenums="18"
                trouve.append(chaine)
    ```

    Remarque&nbsp;: comme la fonction travaille sur `transforme(mdp)`, le second exemple de l’énoncé renverrait en réalité `['chef', 'neuroa']` (en minuscules, et avec le `A` collé à `Neuro`).
    ////

1. Écrire une fonction `mdp_extra_fort` qui prend en paramètre une chaîne de caractères `mdp` et qui renvoie `True` si `mdp` est un mot de passe extra fort et `False` sinon.

    //// html | div.reponse
    On vérifie que le mot de passe est fort, puis qu’aucun des mots trouvés, de 4 lettres ou plus, n’est dans le dictionnaire&nbsp;:

    ```python linenums="1"
    def mdp_extra_fort(mdp):
        if not mdp_fort(mdp):
            return False
        for m in recherche_mot(mdp):
            if len(m) >= 4 and m in dicoFR:
                return False
        return True
    ```

    (Avec la seule liste `dicoFR`, on ne peut tester que les mots français. Il faudrait d’autres dictionnaires pour les langues étrangères.)
    ////

</div>
