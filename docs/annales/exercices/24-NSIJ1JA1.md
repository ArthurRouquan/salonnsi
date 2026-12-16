---
hide:
  - navigation
---

[:lucide-arrow-left: Retour aux sujets](../index.md#sujets-2024){ .retour }

# Sujet 2024 Asie Jour 1

/// html | div.pdf-links
[:lucide-file-down: Sujet complet](../pdfs/24-NSIJ1JA1.pdf){ download="24-NSIJ1JA1.pdf" }
[:lucide-file-down: Exercice 1](../pdfs/24-NSIJ1JA1-1.pdf){ download="24-NSIJ1JA1-1.pdf" }
[:lucide-file-down: Exercice 2](../pdfs/24-NSIJ1JA1-2.pdf){ download="24-NSIJ1JA1-2.pdf" }
[:lucide-file-down: Exercice 3](../pdfs/24-NSIJ1JA1-3.pdf){ download="24-NSIJ1JA1-3.pdf" }
///


## Exercice 1 – Antennes relais

*Cet exercice porte sur la programmation Python, la programmation orientée objet et l’algorithmique.*

Une entreprise doit placer des antennes relais le long d’une rue rectiligne. Une antenne relais de portée (ou *rayon*) $p$ couvre toutes les maisons qui sont à une distance inférieure ou égale à $p$ de l’antenne.

Connaissant les positions des maisons dans la rue, l’objectif est de placer les antennes le long de la rue, pour que toutes les maisons soient couvertes, tout en minimisant le nombre d’antennes utilisées.

La rue est représentée par un axe, et les maisons sont représentées par des points sur cet axe&nbsp;:

![](assets/24-NSIJ1JA1-1.1.svg){ .center-img }
/// caption
Figure 1. Deux maisons sur une rue, repérées par leur abscisse&nbsp;: 1 et 3,5
///

Les entités manipulées sont modélisées en utilisant la programmation orientée objet.

```python
class Maison:
    def __init__(self, position):
        self._position = position

    def get_pos_maison(self):
        return self._position

class Antenne:
    def __init__(self, position, rayon):
        self._position = position
        self._rayon = rayon

    def get_pos_antenne(self):
        return self._position

    def get_rayon(self):
        return self._rayon
```

<div class="sl-steps" markdown>

1. Donner le code qui crée et initialise deux variables `m1` et `m2` avec des instances de la classe `Maison` situées aux abscisses 1 et 3,5 (figure 1).

    //// html | div.reponse
    ```python
    m1 = Maison(1)
    m2 = Maison(3.5)
    ```
    ////

</div>

On ajoute à présent une antenne ayant un rayon d’action de 1 à la position 2,5&nbsp;:

![](assets/24-NSIJ1JA1-1.2.svg){ .center-img }
/// caption
Figure 2. L’antenne placée en 2,5 et de rayon d’action 1 couvre la maison en 3,5 mais pas celle en 1
///

<div class="sl-steps" start="2" markdown>

1. Donner le code qui crée la variable `a` correspondant à l’antenne à la position 2,5 avec le rayon d’action 1.

    //// html | div.reponse
    ```python
    a = Antenne(2.5, 1)
    ```
    ////

</div>

On souhaite modéliser une rue par une liste d’objets de type `Maison`. Cette liste sera construite à partir d’une autre liste contenant des nombres correspondant aux positions des maisons. La fonction `creation_rue` réalise ce travail. Elle prend en paramètre une liste de positions et renvoie une liste d’objets de type `Maison`.

<div class="sl-steps" start="3" markdown>

1. Recopier le schéma ci-dessous et le compléter pour donner une représentation graphique de la situation créée par&nbsp;: `creation_rue([0, 2, 3, 4, 5, 7, 9, 10.5, 11.5])`

    ![](assets/24-NSIJ1JA1-1.3.svg){ .center-img }
    /// caption
    Figure 3. Axe pour représenter le problème avec 9 maisons
    ///

    //// html | div.reponse
    Une maison à chacune des abscisses 0, 2, 3, 4, 5, 7, 9, 10,5 et 11,5&nbsp;:

    ![](assets/24-NSIJ1JA1-1.3C.svg){ .center-img }
    ////

1. Compléter le code donné ci-dessous de la fonction `creation_rue`.

    ```python linenums="1"
    def creation_rue(pos):
        pos.sort()
        maisons = []
        for p in pos:
            m = Maison(p)
            maisons.append(...)
        return ...
    ```

    Pour rappel&nbsp;: la commande `tab.sort()` trie la liste `tab`.

    //// html | div.reponse
    ```python linenums="1"
    def creation_rue(pos):
        pos.sort()
        maisons = []
        for p in pos:
            m = Maison(p)
            maisons.append(m)
        return maisons
    ```
    ////

</div>

La méthode `couvre` de la classe `Antenne` prend en paramètre un objet de type `Maison` et indique par un booléen si l’antenne couvre la maison en question ou non. La méthode peut être utilisée ainsi (en supposant que les objets précédents `m1`, `m2` et `a` existent).

```pycon
>>> a.couvre(m1)
False
>>> a.couvre(m2)
True
```

<div class="sl-steps" start="5" markdown>

1. Compléter la fonction `couvre`, ci-dessous, en veillant à ne pas accéder directement aux attributs d’une maison depuis la classe `Antenne` (on pourra utiliser les méthodes `get_pos_maison`, `get_pos_antenne` et `get_rayon`). Pour rappel&nbsp;: la fonction valeur absolue se nomme `abs()` en Python.

    ```python linenums="1"
    # Méthode à ajouter dans la classe Antenne
    def couvre(self, maison):
        # Code à compléter (éventuellement plusieurs lignes)
        ...
    ```

    //// html | div.reponse
    ```python linenums="1"
    # Méthode à ajouter dans la classe Antenne
    def couvre(self, maison):
        distance = abs(maison.get_pos_maison() - self.get_pos_antenne())
        return distance <= self.get_rayon()
    ```
    ////

</div>

La fonction `strategie_1` est donnée ci-dessous. L’objectif est de placer des antennes dans une rue. Elle est fournie à la société qui place les antennes. La fonction prend en paramètre une liste d’objets de type `Maison` (qu’on supposera triée par abscisse croissante) et le rayon d’action des antennes (`float`). Cette fonction renvoie une liste d’objets de type `Antenne` ayant ce rayon d’action et couvrant toutes les maisons de la rue.

```python linenums="1"
def strategie_1(maisons, rayon):
    ''' Prend en paramètre une liste de maisons et le rayon
        d'action des antennes et renvoie une liste d'antennes
    '''
    antennes = [Antenne(maisons[0].get_pos_maison(), rayon)]
    for m in maisons[1:]:
        if not antennes[-1].couvre(m):
            antennes.append(Antenne(m.get_pos_maison(), rayon))
    return antennes
```

Pour rappel&nbsp;:

* `tab[1:]` correspond aux éléments de `tab` à partir de l’indice 1 jusqu’à la fin de la liste&nbsp;;
* `tab[-1]` correspond au dernier élément de la liste `tab`.

<div class="sl-steps" start="6" markdown>

1. Indiquer ce que renvoie cette suite d’instructions après exécution.

    ```pycon
    >>> maisons = creation_rue([0, 2, 3, 4, 5, 7, 9, 10.5, 11.5])
    >>> antennes = strategie_1(maisons, 2)
    >>> print([a.get_pos_antenne() for a in antennes])
    ```

    //// html | div.reponse
    Chaque nouvelle antenne est placée sur la première maison non couverte&nbsp;:

    * antenne en 0&nbsp;: couvre 0 et 2, pas 3&nbsp;;
    * antenne en 3&nbsp;: couvre 3, 4 et 5, pas 7&nbsp;;
    * antenne en 7&nbsp;: couvre 7 et 9, pas 10,5&nbsp;;
    * antenne en 10,5&nbsp;: couvre 10,5 et 11,5.

    ```pycon
    [0, 3, 7, 10.5]
    ```
    ////

</div>

Une amélioration est possible et la société qui pose les antennes souhaite implémenter l’algorithme suivant&nbsp;:

* considérer les maisons dans l’ordre des abscisses croissantes&nbsp;;
* dès qu’une maison n’est pas couverte, placer une antenne à la plus grande abscisse telle qu’elle couvre cette maison. Par exemple, si la maison d’abscisse 5 est la première maison non couverte, alors, on placera l’antenne en $5 + r$ si $r$ est le rayon d’action de l’antenne.

<div class="sl-steps" start="7" markdown>

1. On considère la rue composée des maisons situées aux abscisses `[0, 2, 3, 4, 5, 7, 9, 10.5, 11.5]`. Recopier et compléter le schéma ci-dessous en indiquant l’emplacement des antennes selon cette nouvelle stratégie. On suppose que le rayon d’action est toujours 2.

    ![](assets/24-NSIJ1JA1-1.3.svg){ .center-img }
    /// caption
    Figure 4. Axe pour représenter le résultat de la nouvelle stratégie
    ///

    //// html | div.reponse
    * La maison 0 n’est pas couverte&nbsp;: antenne en 0 + 2 = **2**, qui couvre [0&nbsp;; 4], donc les maisons 0, 2, 3 et 4&nbsp;;
    * la maison 5 n’est pas couverte&nbsp;: antenne en **7**, qui couvre [5&nbsp;; 9], donc les maisons 5, 7 et 9&nbsp;;
    * la maison 10,5 n’est pas couverte&nbsp;: antenne en **12,5**, qui couvre [10,5&nbsp;; 14,5], donc les maisons 10,5 et 11,5.

    ![](assets/24-NSIJ1JA1-1.4C.svg){ .center-img }

    Trois antennes suffisent, contre quatre avec la première stratégie.
    ////

1. Cet algorithme étant *a priori* plus économe en antennes, proposer une fonction `strategie_2`, sur le modèle de `strategie_1` qui implémente cette nouvelle stratégie.

    //// html | div.reponse
    Il suffit de décaler chaque nouvelle antenne de `rayon` vers la droite&nbsp;:

    ```python linenums="1"
    def strategie_2(maisons, rayon):
        antennes = [Antenne(maisons[0].get_pos_maison() + rayon, rayon)]
        for m in maisons[1:]:
            if not antennes[-1].couvre(m):
                antennes.append(Antenne(m.get_pos_maison() + rayon, rayon))
        return antennes
    ```
    ////

1. Comparer le coût en nombre d’opérations des deux stratégies en fonction du nombre `n` de maisons dans la rue. On admet que le coût de la fonction `append` est constant.

    //// html | div.reponse
    Les deux fonctions ont la même structure&nbsp;: une boucle qui parcourt les `n - 1` maisons restantes une seule fois, et à chaque tour un nombre constant d’opérations (un appel à `couvre`, éventuellement une création d’antenne et un `append`). Les deux stratégies ont donc un coût **linéaire**, en $O(n)$. La seconde n’est pas plus coûteuse, mais elle place moins d’antennes (on peut montrer qu’elle en place le nombre minimal).

    (Si la liste des positions n’est pas triée, il faut ajouter le coût du tri dans `creation_rue`, en $O(n \log n)$, le même pour les deux stratégies.)
    ////

</div>


## Exercice 2 – Recette du pain

*Cet exercice porte sur les graphes, la programmation, la structure de pile et l’algorithmique des graphes.*

On s’intéresse à la fabrication de pain. La recette est fournie sous la forme de tâches à réaliser. Cette recette est réalisée par une personne seule.

* (a) Préparer 500g de farine.
* (b) Préparer 1/3 de litre d’eau (33cl).
* (c) Préparer 1 c. à café de sel.
* (d) Préparer 20g de levure de boulanger.
* (e) Faire tiédir l’eau dans une casserole.
* (f) Délayer la levure dans l’eau tiède.
* (g) Laisser reposer la levure 5 minutes.
* (h) Préparer un grand saladier.
* (i) Verser la farine dans le saladier.
* (j) Verser le sel dans le saladier.
* (k) Mélanger la farine et le sel puis creuser un puits.
* (l) Verser l’eau mélangée à la levure dans le puits.
* (m) Pétrir jusqu’à obtenir une pâte homogène.
* (n) Couvrir à l’aide d’un linge humide et laisser fermenter au moins 1h30.
* (o) Disposer dans le fond du four un petit récipient contenant de l’eau.
* (p) Préchauffer un four à 200 degrés Celsius.
* (q) Fariner un plan de travail.
* (r) Verser la pâte à pain sur le plan de travail.
* (s) Pétrir rapidement la pâte à pain.
* (t) Disposer la pâte dans un moule à cake.
* (u) Mettre au four pour 15 à 20 minutes, arrêter le four et sortir le pain.

La figure 1 représente les différentes tâches et les dépendances entre ces tâches sous la forme d’un graphe. Chaque sommet du graphe représente une tâche à réaliser. Les dépendances entre les tâches sont représentées par les arcs entre les sommets.

Par exemple, il y a une flèche sur l’arc qui part du sommet d’étiquette (l) et qui atteint le sommet d’étiquette (m) car il faut avoir réalisé la tâche «&nbsp;Verser l’eau mélangée à la levure dans le puits.&nbsp;» (l) avant de pouvoir réaliser la tâche «&nbsp;Pétrir jusqu’à obtenir une pâte homogène.&nbsp;» (m).

![](assets/24-NSIJ1JA1-2.1.svg){ .center-img }
/// caption
Figure 1. Recette du pain&nbsp;: tâches à effectuer avec leurs dépendances
///

<div class="sl-steps" markdown>

1. Dire, sans justifier, s’il s’agit d’un graphe orienté ou non orienté.

    //// html | div.reponse
    C’est un graphe **orienté**.
    ////

1. D’après le graphe, dire s’il est possible d’effectuer les réalisations dans chacun des ordres suivants&nbsp;:
    * réaliser la tâche (f) puis la tâche (g)
    * réaliser la tâche (g) puis la tâche (f)
    * réaliser la tâche (i) puis la tâche (j)
    * réaliser la tâche (j) puis la tâche (i)

    //// html | div.reponse
    * (f) puis (g)&nbsp;: **possible** (et même obligatoire, il y a un arc de f vers g)&nbsp;;
    * (g) puis (f)&nbsp;: **impossible**, (f) doit être réalisée avant (g)&nbsp;;
    * (i) puis (j)&nbsp;: **possible**&nbsp;;
    * (j) puis (i)&nbsp;: **possible**, il n’y a aucun chemin entre (i) et (j), donc aucune contrainte d’ordre entre elles.
    ////

1. Donner toutes les tâches qu’il faut nécessairement avoir réalisées depuis le début pour pouvoir réaliser la tâche (k). Ne donner que les tâches nécessaires.

    //// html | div.reponse
    Ce sont les sommets depuis lesquels on peut atteindre (k)&nbsp;: (i) et (j), puis leurs prédécesseurs (a), (h) et (c).

    Tâches nécessaires&nbsp;: **(a), (c), (h), (i), (j)**.
    ////

1. Indiquer, sans justifier, si le graphe de la figure 1 contient un cycle.

    //// html | div.reponse
    **Non**, le graphe ne contient pas de cycle.
    ////

</div>

**Graphe de tâches**

On s’intéresse désormais de manière plus générale à un graphe de tâches avec des dépendances.

Les sommets sont nommés par des indices. Comme précédemment, un arc orienté d’un sommet d’indice `i` à un sommet d’indice `j` signifie que la tâche représentée par le sommet d’indice `i` doit être réalisée avant la tâche représentée par le sommet d’indice `j`.

![](assets/24-NSIJ1JA1-2.2.svg){ .center-img }
/// caption
Figure 2. Exemple de graphe de dépendances entre 6 tâches
///

<div class="sl-steps" start="5" markdown>

1. Déterminer un ordre permettant de réaliser toutes les tâches représentées dans le graphe de la figure 2 en respectant les dépendances entre les tâches.

    //// html | div.reponse
    Par exemple&nbsp;: **0, 2, 1, 3, 5, 4**.

    Il faut seulement que 0 et 2 précèdent 1, que 3 précède 5, et que 3 et 5 précèdent 4. D’autres ordres conviennent (par exemple 3, 5, 4, 2, 0, 1).
    ////

</div>

Voici une matrice d’adjacence d’un graphe écrite en langage Python et telle que si `M[i][j] = 1` alors il existe un arc qui va du sommet d’indice `i` au sommet d’indice `j`. Par exemple, `M[0][1] = 1` alors il existe un arc qui va du sommet d’indice `0` au sommet d’indice `1`.

```python
M = [ [0, 1, 0, 0, 0],
      [0, 0, 1, 0, 0],
      [0, 0, 0, 1, 0],
      [0, 1, 0, 0, 1],
      [0, 0, 0, 0, 0] ]
```

<div class="sl-steps" start="6" markdown>

1. Représenter le graphe associé à cette matrice d’adjacence. Les noms des sommets seront leurs indices.

    //// html | div.reponse
    Arcs&nbsp;: 0 → 1, 1 → 2, 2 → 3, 3 → 1 et 3 → 4.

    ![](assets/24-NSIJ1JA1-2.3C.svg){ .center-img }
    ////

1. Déterminer s’il est possible de trouver un ordre permettant de réaliser les tâches représentées par le graphe de la question 6 en respectant leurs dépendances. Si oui, donner l’ordre. Si non, expliquer pourquoi.

    //// html | div.reponse
    **Non.** Le graphe contient le cycle 1 → 2 → 3 → 1&nbsp;: la tâche 1 doit être faite avant 2, 2 avant 3 et 3 avant 1. Aucune de ces trois tâches ne peut donc être réalisée en premier.
    ////

</div>

Voici le code Python d’une fonction `mystere`.

```python linenums="1"
def mystere(graphe, s, n, ouverts, fermes, resultat):
  """ Paramètres :
      graphe    un graphe représenté par une matrice d'adjacence
      s         l'indice d'un sommet du graphe
      n         le nombre de sommets du graphe
      ouverts   une liste de booléens permettant de savoir
                si le traitement d'un sommet a été commencé
      fermes    une liste de booléens permettant de savoir
                si le traitement d'un sommet a été terminé
      Retour : False s'il y a eu un "problème", True sinon.
      Le paramètre resultat sera modifié ultérieurement.
  """
  if ouverts[s]:
      return False
  if not fermes[s]:
      ouverts[s] = True
      for i in range(n):
          if graphe[s][i] == 1:
            val = mystere(graphe, i, n, ouverts, fermes, resultat)
            if not val:
                return False
      ouverts[s] = False
      fermes[s] = True
      # ...
  return True
```

<div class="sl-steps" start="8" markdown>

1. En utilisant la matrice `M` donnée précédemment, déterminer si la variable `ok` vaut `True` ou `False` à l’issue des instructions suivantes&nbsp;:

    ```python linenums="1"
    n = len(M)
    ouverts = [ False for i in range(n) ]
    fermes = [ False for i in range(n) ]
    ok = mystere(M, 1, n, ouverts, fermes, None)
    ```

    Décrire précisément les appels effectués à la fonction `mystere` et les valeurs des tableaux `ouverts` et `fermes` lors de chaque appel. On pourra recopier et compléter le tableau ci-dessous.

    /// html | div.center-table
    | Appel `mystere`                                  | variable `ouverts` | variable `fermes` |
    |:-------------------------------------------------|:------------------:|:-----------------:|
    | Avant l’appel `mystere`                          | `[F,F,F,F,F]`      | `[F,F,F,F,F]`     |
    | `mystere(M,1,5,[F,F,F,F,F],[F,F,F,F,F],None)`    | `[F,T,F,F,F]`      | `[F,F,F,F,F]`     |
    | `mystere(M,2,5,[F,T,F,F,F],[F,F,F,F,F],None)`    | `[F,T,T,F,F]`      | `[F,F,F,F,F]`     |
    | …                                                |                    |                   |
    ///

    //// html | div.reponse
    /// html | div.center-table
    | Appel `mystere`                                  | variable `ouverts` | variable `fermes` |
    |:-------------------------------------------------|:------------------:|:-----------------:|
    | Avant l’appel `mystere`                          | `[F,F,F,F,F]`      | `[F,F,F,F,F]`     |
    | `mystere(M,1,5,[F,F,F,F,F],[F,F,F,F,F],None)`    | `[F,T,F,F,F]`      | `[F,F,F,F,F]`     |
    | `mystere(M,2,5,[F,T,F,F,F],[F,F,F,F,F],None)`    | `[F,T,T,F,F]`      | `[F,F,F,F,F]`     |
    | `mystere(M,3,5,[F,T,T,F,F],[F,F,F,F,F],None)`    | `[F,T,T,T,F]`      | `[F,F,F,F,F]`     |
    | `mystere(M,1,5,[F,T,T,T,F],[F,F,F,F,F],None)`    | `[F,T,T,T,F]`      | `[F,F,F,F,F]`     |
    ///

    * L’appel sur 1 ouvre 1 et appelle `mystere` sur son seul successeur 2&nbsp;;
    * l’appel sur 2 ouvre 2 et appelle `mystere` sur 3&nbsp;;
    * l’appel sur 3 ouvre 3 et appelle `mystere` sur son premier successeur, 1&nbsp;;
    * dans ce dernier appel, `ouverts[1]` vaut `True`&nbsp;: il renvoie `False` immédiatement (ligne 14).

    Ce `False` remonte ensuite de l’appel sur 3 à celui sur 2, puis à celui sur 1 (lignes 20-21), sans fermer aucun sommet. Le successeur 4 de 3 n’est jamais visité. **`ok` vaut `False`.**
    ////

1. De manière générale, expliquer dans quel cas cette fonction `mystere` renvoie `False`.

    //// html | div.reponse
    `mystere` fait un parcours en profondeur depuis `s`. Un sommet est «&nbsp;ouvert&nbsp;» tant que son traitement (l’exploration de ses descendants) n’est pas terminé&nbsp;: les sommets ouverts sont ceux du chemin en cours d’exploration. Retomber sur un sommet ouvert signifie qu’on a trouvé un arc vers un ancêtre du chemin courant, donc un **cycle**.

    La fonction renvoie `False` lorsqu’un cycle est accessible depuis le sommet `s`. Il n’existe alors pas d’ordre de réalisation des tâches.
    ////

</div>

L’objectif est d’utiliser la fonction `mystere` pour écrire une fonction `ordre_realisation` qui, lorsque c’est possible, détermine l’ordre de réalisation des tâches d’un graphe donné par sa matrice d’adjacence en respectant les dépendances entre les tâches.

Une structure de données de pile est représentée par une classe `Pile` qui possède les méthodes suivantes&nbsp;:

* la méthode `estVide` qui renvoie `True` si la pile représentée par l’objet est vide, `False` sinon&nbsp;;
* la méthode `empiler` qui prend en paramètre un élément et l’ajoute au sommet de la pile&nbsp;;
* la méthode `depiler` qui renvoie la valeur du sommet de la pile et enlève cet élément.

<div class="sl-steps" start="10" markdown>

1. Déterminer la valeur associée à la variable `elt` après l’exécution des instructions suivantes&nbsp;:

    ```pycon
    >>> essai = Pile()
    >>> essai.empiler(3)
    >>> essai.empiler(2)
    >>> essai.empiler(10)
    >>> elt = essai.depiler()
    >>> elt = essai.depiler()
    ```

    //// html | div.reponse
    Le premier `depiler` renvoie 10 (le dernier empilé), le second renvoie 2&nbsp;: **`elt` vaut 2**.
    ////

</div>

Lorsqu’il en existe un, un ordre de réalisation des tâches sera représenté par un objet de classe `Pile` contenant tous les sommets du graphe de manière à ce que les tâches qu’il faut réaliser en premier se retrouvent au sommet de la pile.

La fonction `ordre_realisation` est écrite de la manière suivante&nbsp;:

```python linenums="1"
def ordre_realisation(graphe):
    n = len(graphe)
    ouverts = [ False for i in range(n) ]
    fermes = [ False for i in range(n) ]
    ordre = Pile()
    ok = True
    s = 0
    while (ok and s < n):
       ok = mystere(graphe, s, n, ouverts, fermes, ordre)
       s = s + 1
    if ok :
        return ordre
    return None
```

<div class="sl-steps" start="11" markdown>

1. Sachant que dans la fonction `mystere`, la ligne 24 peut être remplacée par une ou plusieurs instructions, donner ce qu’il faut écrire pour que, lorsque c’est possible, `ordre_realisation` renvoie effectivement un ordre de réalisation des tâches du graphe.

    //// html | div.reponse
    ```python linenums="24"
          resultat.empiler(s)
    ```

    Un sommet est fermé, donc empilé, seulement **après** tous les sommets qui dépendent de lui (ses successeurs ont tous été fermés et empilés avant). Il se retrouve donc au-dessus d’eux dans la pile&nbsp;: en dépilant, on obtient les tâches dans un ordre qui respecte les dépendances (c’est un **tri topologique**).
    ////

</div>


## Exercice 3 – Sites d’une entreprise

*Cet exercice porte sur la programmation Python, la programmation orientée objet, les bases de données relationnelles et les requêtes SQL.*

### Partie A

Une entreprise, présente sur différents sites en France, attribue à chacun de ses employés un numéro de badge unique.

Dans le tableau ci-dessous, on donne le numéro de badge, le nom, le prénom et les années de naissance et d’entrée dans l’entreprise de quelques salariés.

<div class="center-table" markdown>

| numéro badge | nom     | prénom   | année de naissance | année d’entrée |
|:------------:|:-------:|:--------:|:------------------:|:--------------:|
| 112          | LESIEUR | Isabelle | 1982               | 2005           |
| 2122         | VASSEUR | Adrien   | 1962               | 1980           |
| 135          | HADJI   | Hakim    | 1992               | 2015           |

</div>

Pour chaque personne, on souhaite stocker les informations dans un objet de la classe `Personne` définie ci-dessous&nbsp;:

```python linenums="1"
class Personne():
    def __init__(self, num, n , p , a_naiss, a_entree):
        self.num_badge = num
        self.nom = n
        self.prenom = p
        self.annee_naissance = a_naiss
        self.annee_entree = a_entree
```

<div class="sl-steps" markdown>

1. Écrire, à l’aide du tableau précédent, l’instruction permettant de créer l’objet `personneA` de la première personne du tableau&nbsp;: LESIEUR Isabelle.

    //// html | div.reponse
    ```python
    personneA = Personne(112, 'LESIEUR', 'Isabelle', 1982, 2005)
    ```
    ////

1. Donner l’instruction permettant d’obtenir le numéro de badge de l’objet `personneA` instancié à la question précédente.

    //// html | div.reponse
    ```python
    personneA.num_badge
    ```
    ////

</div>

On souhaite ajouter une méthode `annee_anciennete` à la classe `Personne` qui donne le nombre d’années d’ancienneté d’une personne au sein de l’entreprise. Par exemple&nbsp;: Madame LESIEUR Isabelle a une ancienneté dans l’entreprise de 19 ans en considérant que nous sommes en 2024.

<div class="sl-steps" start="3" markdown>

1. Recopier et compléter le code suivant de la méthode `annee_anciennete`&nbsp;:

    ```python linenums="1"
        def annee_anciennete(self):
            return ...
    ```

    //// html | div.reponse
    ```python linenums="1"
        def annee_anciennete(self):
            return 2024 - self.annee_entree
    ```
    ////

</div>

On considère la classe `Personnel` qui modélise la liste du personnel d’une entreprise et dont le début de l’implémentation est la suivante&nbsp;:

```python linenums="1"
class Personnel:
    def __init__(self):
        self.liste = []
```

<div class="sl-steps" start="4" markdown>

1. Écrire la méthode `ajouter` permettant d’ajouter un objet de type `Personne` à la liste du personnel de l’entreprise de la classe `Personnel`.

    //// html | div.reponse
    ```python
        def ajouter(self, personne):
            self.liste.append(personne)
    ```
    ////

1. Écrire la méthode `effectif` de la classe `Personnel`. Cette méthode devra renvoyer le nombre de personnes présentes dans l’entreprise.

    //// html | div.reponse
    ```python
        def effectif(self):
            return len(self.liste)
    ```
    ////

1. Recopier et compléter la méthode `donne_nom` de la classe `Personnel`. Cette méthode prend en paramètre le numéro de badge d’une personne et renvoie le nom de la personne correspondant à ce badge si elle existe, ou `None` sinon.

    ```python linenums="1"
        def donne_nom(..., num):
            for elt in self.liste:
                if ... == num:
                    return ...
            return ...
    ```

    //// html | div.reponse
    ```python linenums="1"
        def donne_nom(self, num):
            for elt in self.liste:
                if elt.num_badge == num:
                    return elt.nom
            return None
    ```
    ////

1. Lors de la célèbre cérémonie des vœux, l’entreprise souhaite mettre à l’honneur les personnes ayant exactement 10 ans d’ancienneté dans l’entreprise. Écrire une méthode de la classe `Personnel` `nb_personne_honneur` qui prend en paramètre l’année de la cérémonie et qui retourne le nombre de personne(s) à mettre à l’honneur.

    //// html | div.reponse
    On ne peut pas utiliser `annee_anciennete`, qui calcule l’ancienneté en 2024&nbsp;: on recalcule l’ancienneté pour l’année de la cérémonie.

    ```python linenums="1"
        def nb_personne_honneur(self, annee):
            nb = 0
            for elt in self.liste:
                if annee - elt.annee_entree == 10:
                    nb = nb + 1
            return nb
    ```
    ////

1. Écrire une méthode `plus_anciens` de la classe `Personnel` qui retourne la liste des numéros de badge des personnes ayant la plus grande ancienneté dans l’entreprise.

    //// html | div.reponse
    Les plus anciens sont ceux dont l’année d’entrée est la plus petite. On la cherche d’abord, puis on récupère tous les badges correspondants (il peut y en avoir plusieurs).

    ```python linenums="1"
        def plus_anciens(self):
            if len(self.liste) == 0:
                return []
            annee_min = self.liste[0].annee_entree
            for elt in self.liste:
                if elt.annee_entree < annee_min:
                    annee_min = elt.annee_entree
            badges = []
            for elt in self.liste:
                if elt.annee_entree == annee_min:
                    badges.append(elt.num_badge)
            return badges
    ```
    ////

</div>

### Partie B

On utilise maintenant une base de données relationnelle. La table `Personnel`, dont un extrait est donné ci-dessous, contient toutes les données importantes sur le personnel de l’entreprise. L’attribut `num_centre` désigne le numéro du centre dans lequel travaille une personne.

<div class="center-table" markdown>

| num_badge | nom     | prenom   | num_centre | annee_naiss | annee_debut |
|:---------:|:-------:|:--------:|:----------:|:-----------:|:-----------:|
| 112       | LESIEUR | Isabelle | 1          | 1982        | 2005        |
| 2122      | VASSEUR | Adrien   | 2          | 1962        | 1980        |
| 135       | HADJI   | Hakim    | 1          | 1992        | 2015        |

</div>
/// caption
Personnel
///

L’attribut `num_badge` est la clé primaire pour la table `Personnel`.

<div class="sl-steps" start="9" markdown>

1. Décrire par une phrase en français le résultat de la requête SQL suivante&nbsp;:

    ```sql
    SELECT nom, prenom
    FROM Personnel
    WHERE num_centre = 2;
    ```

    //// html | div.reponse
    La requête donne le nom et le prénom de toutes les personnes qui travaillent dans le centre numéro 2 (sur l’extrait&nbsp;: VASSEUR Adrien).
    ////

1. Monsieur HADJI Hakim vient d’obtenir une mutation pour le centre numéro 3. Donner la requête permettant de modifier son numéro de centre sachant que son numéro de badge est 135.

    //// html | div.reponse
    ```sql
    UPDATE Personnel
    SET num_centre = 3
    WHERE num_badge = 135;
    ```
    ////

</div>

On souhaite proposer plus d’informations sur les différents centres de l’entreprise. Pour cela, on crée une deuxième table `Centre` avec les attributs suivants&nbsp;:

* `num` de type `INT`&nbsp;;
* `nom` de type `TEXT`&nbsp;;
* `num_tel` de type `TEXT`&nbsp;;
* `ville` de type `TEXT`.

<div class="center-table" markdown>

| num | nom       | num_tel    | ville     |
|:---:|:---------:|:----------:|:---------:|
| 1   | Normandie | 0450646859 | Caen      |
| 2   | PACA      | 0450646859 | Marseille |

</div>
/// caption
Table Centre
///

<div class="sl-steps" start="11" markdown>

1. Expliquer l’intérêt d’utiliser deux tables (`Personnel` et `Centre`) au lieu de regrouper toutes les informations dans une seule table.

    //// html | div.reponse
    Avec une seule table, les informations d’un centre (nom, téléphone, ville) seraient répétées sur la ligne de chacun de ses salariés. Séparer les tables évite cette **redondance**&nbsp;: on gagne de la place et on évite les **incohérences** (si le téléphone d’un centre change, une seule ligne est à modifier, et il ne peut pas y avoir deux téléphones différents pour le même centre). On peut aussi enregistrer un centre qui n’a pas encore de salarié.
    ////

1. Expliquer comment les tables `Centre` et `Personnel` sont mises en relation.

    //// html | div.reponse
    L’attribut `num_centre` de la table `Personnel` est une **clé étrangère** qui fait référence à l’attribut `num`, clé primaire de la table `Centre`. Une jointure sur `Personnel.num_centre = Centre.num` permet de retrouver le centre de chaque personne.
    ////

1. Écrire une requête permettant d’avoir les noms des personnes travaillant dans le centre de Lille et ayant été embauchées entre 2015 (inclus) et 2020 (inclus).

    //// html | div.reponse
    ```sql
    SELECT Personnel.nom
    FROM Personnel
    JOIN Centre ON Personnel.num_centre = Centre.num
    WHERE Centre.ville = 'Lille'
      AND Personnel.annee_debut >= 2015
      AND Personnel.annee_debut <= 2020;
    ```
    ////

</div>

Le centre de Normandie vient d’être fermé, mais les personnes de ce centre n’ont pas encore été affectées dans leur nouveau centre. On souhaite mettre à jour la table `Centre` en premier à l’aide de la requête suivante.

```sql
DELETE *
FROM Centre
WHERE nom = 'Normandie';
```

<div class="sl-steps" start="14" markdown>

1. Expliquer pourquoi cette requête a renvoyé une erreur.

    //// html | div.reponse
    Des personnes de la table `Personnel` (LESIEUR, HADJI, …) ont encore `num_centre = 1`, qui fait référence au centre de Normandie. Supprimer ce centre violerait la **contrainte de référence** (clé étrangère)&nbsp;: ces lignes feraient référence à un centre qui n’existe plus. Le SGBD refuse donc la suppression. Il faut d’abord affecter ces personnes à un autre centre.

    De plus, la syntaxe `DELETE *` est incorrecte en SQL&nbsp;: on écrit `DELETE FROM Centre WHERE nom = 'Normandie';`.
    ////

</div>
