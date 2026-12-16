---
hide:
  - navigation
---

[:lucide-arrow-left: Retour aux sujets](../index.md#sujets-2025){ .retour }

# Sujet 2025 Amérique du Sud Jour 1

/// html | div.pdf-links
[:lucide-file-down: Sujet complet](../pdfs/25-NSIJ1AS1.pdf){ download="25-NSIJ1AS1.pdf" }
[:lucide-file-down: Exercice 1](../pdfs/25-NSIJ1AS1-1.pdf){ download="25-NSIJ1AS1-1.pdf" }
[:lucide-file-down: Exercice 2](../pdfs/25-NSIJ1AS1-2.pdf){ download="25-NSIJ1AS1-2.pdf" }
[:lucide-file-down: Exercice 3](../pdfs/25-NSIJ1AS1-3.pdf){ download="25-NSIJ1AS1-3.pdf" }
///


## Exercice 1 – Catalogue d’exoplanètes

*Cet exercice porte sur les bases de données et les requêtes SQL, les arbres binaires et les algorithmes sur les arbres binaires.*

### Partie A

Dans cet exercice, on pourra utiliser les clauses du langage SQL pour&nbsp;:

* construire des requêtes d’interrogation à l’aide de `SELECT`, `FROM`, `WHERE` (avec les opérateurs logiques `AND`, `OR`), `JOIN ... ON`&nbsp;;
* construire des requêtes d’insertion et de mise à jour à l’aide de `UPDATE`, `INSERT`, `DELETE`.

Une exoplanète est une planète située hors du système solaire. La plupart des exoplanètes découvertes à ce jour orbitent autour d’une unique étoile.

Une étoile est repérée précisément dans le ciel par son ascension droite et sa déclinaison (voir Figure 1). La direction de coordonnées `(0, 0)` est une direction fixe du ciel servant d’origine de ce système de coordonnées.

![](assets/25-NSIJ1AS1-1.1.svg){ .center-img }
/// caption
Figure 1. Coordonnées d’une étoile (adaptée depuis *https://commons.wikimedia.org/wiki/File:Coordonnees_equatoriales.svg*).
///

On considère dans cet exercice deux relations décrivant des étoiles et les exoplanètes orbitant autour d’elles&nbsp;:

* la relation `Etoiles` contient les informations décrivant des étoiles&nbsp;:
    * `id_etoile`&nbsp;: l’identifiant unique de l’étoile (nombre entier)&nbsp;;
    * `nom`&nbsp;: le nom de l’étoile (chaîne de caractères)&nbsp;;
    * `ascension`&nbsp;: l’ascension droite de l’étoile en degré (nombre réel)&nbsp;;
    * `declinaison`&nbsp;: la déclinaison de l’étoile en degré (nombre réel).
* la relation `Exoplanetes` contient les informations décrivant des exoplanètes&nbsp;:
    * `id_exoplanete`&nbsp;: l’identifiant unique de l’exoplanète (nombre entier)&nbsp;;
    * `masse`&nbsp;: la masse de l’exoplanète, exprimée sous la forme d’une fraction de la masse de la planète Jupiter (nombre réel)&nbsp;;
    * `rayon`&nbsp;: le rayon de l’exoplanète, exprimé sous la forme d’une fraction du rayon de la planète Jupiter (nombre réel)&nbsp;;
    * `id_etoile`&nbsp;: l’identifiant de l’étoile autour de laquelle orbite l’exoplanète (nombre entier).

Une exoplanète dont l’attribut `masse` est égal à `6.84` a une masse 6,84 fois plus grande que celle de la planète Jupiter.

On fournit ci-dessous des extraits de ces deux tables&nbsp;:

<div class="center-table" markdown>

| id_etoile | nom | ascension | declinaison |
|:-:|:-:|:-:|:-:|
| 1 | 109 Psc | 26.23 | 20.08 |
| 2 | beta Pic | 86.82 | -51.07 |
| 3 | K2-21 | 340.30 | -14.49 |
| 4 | Kepler-11 | 297.12 | 41.91 |

</div>
/// caption
Etoiles
///

<div class="center-table" markdown>

| id_exoplanete | masse | rayon | id_etoile |
|:-:|:-:|:-:|:-:|
| 1 | 6.84 | 1.15 | 1 |
| 2 | 11.90 | 1.65 | 2 |
| 3 | 8.89 | 1.20 | 2 |
| 4 | 0.01 | 0.16 | 3 |
| 5 | 0.02 | 0.22 | 3 |
| 6 | 0.01 | 0.16 | 4 |
| 7 | 0.01 | 0.26 | 4 |

</div>
/// caption
Exoplanetes
///

L’attribut `id_exoplanete` est la clé primaire de la relation `Exoplanetes`. L’attribut `id_etoile` est la clé primaire de la relation `Etoiles`.

<div class="sl-steps" markdown>

1. Expliquer pourquoi l’attribut `masse` de la relation `Exoplanetes` ne peut pas servir de clé primaire de cette relation.

    //// html | div.reponse
    Une clé primaire doit être unique pour chaque enregistrement. Or plusieurs exoplanètes ont la même masse&nbsp;: `0.01` apparaît pour les exoplanètes 4, 6 et 7.
    ////

1. Donner le nom de l’attribut pouvant être utilisé comme clé étrangère dans la relation `Exoplanetes`. Expliquer son rôle.

    //// html | div.reponse
    L’attribut `id_etoile`&nbsp;: il fait référence à la clé primaire `id_etoile` de la relation `Etoiles`. Il relie chaque exoplanète à l’étoile autour de laquelle elle orbite et garantit que cette étoile existe bien dans la table `Etoiles` (intégrité référentielle).
    ////

1. Donner le résultat de la requête SQL suivante&nbsp;:

    ```sql
    SELECT masse, rayon
    FROM Exoplanetes
    WHERE id_exoplanete = 4;
    ```

    //// html | div.reponse
    /// html | div.center-table

    | masse | rayon |
    |:-:|:-:|
    | 0.01 | 0.16 |

    ///
    ////

1. Écrire une requête SQL permettant d’obtenir l’identifiant et le nom des étoiles dont l’ascension droite est supérieure ou égale à 100 degrés.

    //// html | div.reponse
    ```sql
    SELECT id_etoile, nom
    FROM Etoiles
    WHERE ascension >= 100;
    ```
    ////

</div>

On souhaite insérer une nouvelle exoplanète de rayon égal à 0,37 fois celui de Jupiter et pesant 0,03 fois la masse de Jupiter. Cette exoplanète orbite autour de l’étoile Kepler-11 dont l’identifiant est 4. On pourra attribuer à cette nouvelle exoplanète l’identifiant 9 qui n’apparaît pas dans la relation `Exoplanetes`.

<div class="sl-steps" start="5" markdown>

1. Écrire une requête SQL permettant d’insérer cette nouvelle exoplanète dans la base de données.

    //// html | div.reponse
    ```sql
    INSERT INTO Exoplanetes
    VALUES (9, 0.03, 0.37, 4);
    ```
    ////

1. Écrire une requête SQL permettant d’obtenir les rayons des exoplanètes orbitant autour de l’étoile nommée Kepler-11, dont l’identifiant est supposé non connu.

    //// html | div.reponse
    ```sql
    SELECT Exoplanetes.rayon
    FROM Exoplanetes
    JOIN Etoiles ON Exoplanetes.id_etoile = Etoiles.id_etoile
    WHERE Etoiles.nom = 'Kepler-11';
    ```
    ////

</div>

### Partie B

On souhaite désormais écrire une application Python permettant de classer et de retrouver efficacement les étoiles selon leur position dans le ciel.

On rappelle qu’une étoile est repérée par son ascension droite et sa déclinaison. Par souci de simplicité, on considère désormais que deux étoiles ont toujours des coordonnées entières et distinctes. On représente en Python les coordonnées d’une étoile par un tuple d’entiers `(ascension, declinaison)`.

Dans la suite, on considère les étoiles dont les coordonnées sont contenues dans la liste de tuples `etoiles` définie par `#!py etoiles = [(29, 21), (17, 14), (10, 30), (35, 13), (30, 63), (15, 20)]`.

On cherche à construire un arbre binaire de recherche à partir des coordonnées présentes dans la liste `etoiles` afin d’accélérer les opérations de traitement sur celles-ci. Pour cela&nbsp;:

* on commence par trier la liste `etoiles` par ordre croissant, afin que l’arbre résultant soit de hauteur minimale&nbsp;;
* pour construire l’arbre binaire de recherche à partir des éléments de la liste `etoiles` compris entre les indices `debut` (inclus) et `fin` (exclu)&nbsp;:
    * la racine de l’arbre est l’élément d’indice `milieu` défini par `milieu = (debut + fin)//2`&nbsp;;
    * on construit récursivement le sous arbre gauche à l’aide des éléments de la liste `etoiles` compris entre les indices `debut` (inclus) et `milieu` (exclu)&nbsp;;
    * on construit récursivement le sous arbre droit à l’aide des éléments de la liste `etoiles` compris entre les indices `milieu + 1` (inclus) et `fin` (exclu).

Pour implémenter cet algorithme, on représente en Python les arbres binaires non vides à l’aide de tuples de trois éléments `(sag, position, sad)` dans lesquels&nbsp;:

* `position` est la valeur de la racine. Cette valeur est le couple de coordonnées permettant de repérer l’étoile&nbsp;;
* `sag` et `sad` sont respectivement les sous-arbres gauche et droit de l’arbre.

L’arbre vide est quant à lui représenté par `None`.

On rappelle que l’on peut comparer des tuples en Python à l’aide de l’opérateur `<`&nbsp;: on compare tout d’abord les valeurs à l’indice `0` de chaque couple puis, en cas d’égalité, celles à l’indice `1`.

Ainsi, les expressions `(1, 4) < (2, 3)` et `(1, 4) < (1, 6)` s’évaluent toutes les deux à `True`.

La fonction `sorted` de Python prend en argument une liste et renvoie une nouvelle liste contenant les mêmes valeurs triées dans l’ordre croissant à l’aide de l’opérateur `<`.

<div class="sl-steps" start="7" markdown>

1. Donner la liste renvoyée par l’instruction `sorted(etoiles)`.

    //// html | div.reponse
    ```python
    [(10, 30), (15, 20), (17, 14), (29, 21), (30, 63), (35, 13)]
    ```
    ////

1. Dessiner l’arbre binaire représenté par le tuple `#!py (((None, (1, 34), None), (2, 35), None), (11, 36), (None, (17, 30), None))`.

    //// html | div.reponse
    ![](assets/25-NSIJ1AS1-1.2C.svg){ .center-img }
    ////

</div>

L’arbre construit à partir de la liste `etoiles` a donc pour représentation Python&nbsp;:

```python
(((None, (10, 30), None), (15, 20), (None, (17, 14), None)),
(29, 21), ((None, (30, 63), None), (35, 13), None))
```

Il est représenté sur la Figure 2 ci-après.

![](assets/25-NSIJ1AS1-1.2.svg){ .center-img }
/// caption
Figure 2. Arbre associé à la liste `etoiles`.
///

<div class="sl-steps" start="9" markdown>

1. Dessiner l’arbre binaire de recherche obtenu à partir de la liste&nbsp;:

    `[(1, 33), (2, 30), (2, 33), (4, 30), (8, 39)]`

    //// html | div.reponse
    La liste est déjà triée. La racine est l’élément d’indice (0 + 5) // 2 = 2, soit `(2, 33)`&nbsp;; à gauche on construit l’arbre de `[(1, 33), (2, 30)]` (racine `(2, 30)`), à droite celui de `[(4, 30), (8, 39)]` (racine `(8, 39)`).

    ![](assets/25-NSIJ1AS1-1.3C.svg){ .center-img }
    ////

1. Recopier et compléter les lignes 3, 7, 8, 9 et 11 du code de la fonction `construction` qui prend en paramètres une liste `etoiles` supposée triée par ordre croissant, ainsi que deux entiers `debut` et `fin`. Cette fonction renverra l’arbre binaire de recherche associé aux coordonnées présentes entre les indices `debut` (inclus) et `fin` (exclu) de la liste `etoiles`.

    Par exemple, l’appel initial permettant de construire l’arbre associé à la liste `etoiles` est `construction(etoiles, 0, 6)`.

    L’indice du milieu est 3, le sous-arbre gauche est renvoyé par l’appel `construction(etoiles, 0, 3)` et le sous-arbre droit par `construction(etoiles, 4, 6)`.

    ```python linenums="1"
    def construction(etoiles, debut, fin):
        if debut == fin:
            return ...

        milieu = (debut + fin) // 2

        sag = construction(...)
        racine = ...
        sad = ...

        return ...
    ```

    //// html | div.reponse
    ```python linenums="1" hl_lines="3 7 8 9 11"
    def construction(etoiles, debut, fin):
        if debut == fin:
            return None

        milieu = (debut + fin) // 2

        sag = construction(etoiles, debut, milieu)
        racine = etoiles[milieu]
        sad = construction(etoiles, milieu + 1, fin)

        return (sag, racine, sad)
    ```
    ////

1. Écrire le code de la fonction `en_arbre` qui prend en paramètre une liste `etoiles` de couples de coordonnées non triés et renvoie l’arbre construit selon la démarche décrite plus haut. On pourra utiliser la fonction `construction` de la question précédente.

    //// html | div.reponse
    ```python
    def en_arbre(etoiles):
        triee = sorted(etoiles)
        return construction(triee, 0, len(triee))
    ```
    ////

</div>

On souhaite désormais écrire une fonction `contient` qui prend en paramètres un arbre binaire de recherche `arbre` tel que renvoyé par la fonction `construction` ainsi qu’un tuple d’entiers `position` représentant les coordonnées d’une étoile. Cette fonction renvoie `True` si l’arbre contient cette étoile, `False` dans le cas contraire.

<div class="sl-steps" start="12" markdown>

1. Recopier et compléter les lignes 3, 8, 9, 10 et 12 du code de la fonction `contient`.

    ```python linenums="1"
    def contient(arbre, position):
        if arbre is None:
            return ...

        sag, valeur, sad = arbre

        if position < valeur:
            return contient(..., ...)
        elif ...:
            return ...
        else:
            return ...
    ```

    //// html | div.reponse
    ```python linenums="1" hl_lines="3 8 9 10 12"
    def contient(arbre, position):
        if arbre is None:
            return False

        sag, valeur, sad = arbre

        if position < valeur:
            return contient(sag, position)
        elif position > valeur:
            return contient(sad, position)
        else:
            return True
    ```
    ////

</div>


## Exercice 2 – Ordonnancement par priorité

*Cet exercice porte sur les systèmes d’exploitation, les processus, les structures de données linéaires, la programmation en Python et en particulier la programmation orientée objet.*

### Partie A

> *«&nbsp;Le système d’exploitation est chargé d’allouer les ressources (mémoires, temps processeur, entrées/sorties) nécessaires aux processus et d’assurer que le fonctionnement d’un processus n’interfère pas avec celui des autres.&nbsp;»*
>
> Source&nbsp;: Wikipédia, extrait de l’article consacré aux processus.

<div class="sl-steps" markdown>

1. Expliquer succinctement, dans ce contexte, ce qu’est un processus.

    //// html | div.reponse
    Un processus est un programme en cours d’exécution&nbsp;: c’est une instance d’un programme, avec ses instructions, ses données en mémoire, l’état de ses registres et les ressources qui lui sont allouées par le système d’exploitation.
    ////

</div>

On rappelle qu’un processus peut-être soit élu, soit bloqué, soit prêt.

<div class="sl-steps" start="2" markdown>

1. Recopier et compléter le schéma ci-dessous avec les termes suivants&nbsp;: *élu*, *bloqué*, *prêt*, *élection*, *blocage*, *déblocage*.

    ![](assets/25-NSIJ1AS1-2.1.svg){ .center-img }
    /// caption
    Figure 1. Schéma processus.
    ///

    //// html | div.reponse
    ![](assets/25-NSIJ1AS1-2.1C.svg){ .center-img }
    ////

</div>

On considère qu’un monoprocesseur est utilisé. Le système d’exploitation tel un chef d’orchestre, gère l’accès au processeur selon la règle du «&nbsp;premier arrivé, premier servi&nbsp;». À chaque processus, on associe un instant d’arrivée (instant où le processus demande l’accès au processeur pour la première fois) et une durée d’exécution (durée d’accès au processeur nécessaire pour que le processus s’exécute entièrement).

<div class="sl-steps" start="3" markdown>

1. Donner la structure de données la plus adaptée pour gérer l’accès des processus au processeur selon la règle du «&nbsp;premier arrivé, premier servi&nbsp;».

    //// html | div.reponse
    Une **file** (structure FIFO&nbsp;: premier entré, premier sorti).
    ////

</div>

Le tableau ci-dessous présente les instants d’arrivées et les durées d’exécution de quatre processus&nbsp;:

<div class="center-table" markdown>

| Processus | instant d’arrivée | durée d’exécution |
|:-:|:-:|:-:|
| P1 | 0 | 4 |
| P2 | 2 | 2 |
| P3 | 3 | 4 |
| P4 | 4 | 2 |

</div>
/// caption
4 processus
///

<div class="sl-steps" start="4" markdown>

1. Recopier et compléter, à l’aide du tableau, le schéma ci-dessous avec les processus P1 à P4 en utilisant la règle du «&nbsp;premier arrivé premier servi&nbsp;».

    ![](assets/25-NSIJ1AS1-2.2.svg){ .center-img }
    /// caption
    Figure 2. Utilisation du processeur.
    ///

    //// html | div.reponse
    P1 s’exécute de 0 à 4, puis P2 (arrivé en 2) de 4 à 6, P3 de 6 à 10 et P4 de 10 à 12.

    ![](assets/25-NSIJ1AS1-2.2C.svg){ .center-img }
    ////

1. Déterminer le temps qu’a dû attendre le processus P4 avant de pouvoir accéder au processeur.

    //// html | div.reponse
    P4 est arrivé à l’instant 4 et a accédé au processeur à l’instant 10&nbsp;: il a attendu **6 unités de temps**.
    ////

</div>

### Partie B

<div class="sl-steps" start="6" markdown>

1. Expliquer en quoi consiste la notion d’interblocage.

    //// html | div.reponse
    Un interblocage se produit lorsque plusieurs processus s’attendent mutuellement&nbsp;: par exemple, P1 détient une ressource R1 et attend la ressource R2, tandis que P2 détient R2 et attend R1. Aucun ne peut progresser&nbsp;: ils restent bloqués indéfiniment.
    ////

</div>

Afin d’éviter une situation d’interblocage, une solution consiste à attribuer à chaque processus un numéro de priorité.

On souhaite modéliser ce mode de fonctionnement mettant en jeu des numéros de priorité&nbsp;:

* en utilisant une liste de tuples, tuple constitué d’un entier représentant le numéro de priorité ainsi que d’une chaîne de caractères représentant le nom du processus&nbsp;;
* le processus prioritaire est celui dont le numéro de priorité est le plus petit.

Il est donc important que la liste soit et reste triée dans l’ordre décroissant des numéros de priorités.

Exemple&nbsp;:

```pycon
>>> exemple = [(10, 'Edge'), (8, 'Firefox'), (5, 'Chrome'), (1, 'Vivaldi')]
>>> # La liste est triée, le processus le plus prioritaire est 'Vivaldi'
```

On considère la classe `Priority_Queue` dont l’attribut `liste_priorite` est une liste de tuples, constitués d’un numéro de priorité et d’un nom de processus comme dans l’exemple ci-avant.

```python linenums="1"
class Priority_Queue:
    def __init__(self):
        self.liste_priorite = []

    def est_vide(self):
        """Renvoie Vrai si la liste_priorite
            est vide, Faux sinon
        """
        return self.liste_priorite == []

    def sortir(self):
        """Retire et renvoie le dernier élément de
            liste_priorite"""
        assert ...
        ...

    def index_insertion_element(self, element):
        """Renvoie la position/index d'insertion
            d'element dans liste_priorite triée
            par ordre décroissant
            de numéro priorité
        """
        if self.est_vide():
             ...
        else:
             debut = 0
             fin = len(self.liste_priorite) - 1
             milieu = (debut + fin) // 2
             while ... <= fin:
                 if self.liste_priorite[milieu][0] > ...:
                     debut = ...
                 elif self.liste_priorite[milieu][0] < ...:
                     fin = ...
                 else:
                     # cas d'égalité de priorité
                     ... milieu
                 milieu = ...
             return milieu + 1

    def inserer(self, element):
        """Modifie liste_priorite en insérant
            element à la position adéquate
            dans l'ordre décroissant de
            numéro de priorité"""
```

<div class="sl-steps" start="7" markdown>

1. Écrire l’instruction permettant d’instancier `navigateurs` un objet de la classe `Priority_Queue`.

    //// html | div.reponse
    ```python
    navigateurs = Priority_Queue()
    ```
    ////

</div>

On rappelle que la méthode `pop()`, appelée sans argument, supprime et renvoie le dernier élément d’une liste.

```pycon
>>> fruits = ['pomme', 'pomme', 'raisin', 'orange', 'poire']
>>> fruits.pop()
'poire'
>>> fruits
['pomme', 'pomme', 'raisin', 'orange']
```

<div class="sl-steps" start="8" markdown>

1. Recopier et compléter les lignes 14 et 15 du code de la méthode `sortir` qui après avoir vérifié, sous la forme d’une précondition, que l’objet n’est pas vide, retire et renvoie le dernier élément de `liste_priorite`.

    //// html | div.reponse
    ```python linenums="14"
            assert not self.est_vide(), "file de priorité vide"
            return self.liste_priorite.pop()
    ```
    ////

</div>

Pour maintenir la liste de priorités triée dans l’ordre décroissant des numéros de priorités, il est indispensable de savoir à quelle position on doit insérer un nouvel élément en fonction de sa priorité.

Cette question ne porte que sur la détermination de la position à laquelle devrait être inséré un élément et cela sans effectuer d’insertion.

On considère, par exemple, que `navigateurs.liste_priorite` contient `[(10, 'Edge'), (8, 'Firefox'), (5, 'Chrome'), (1, 'Vivaldi')]`.

Si on souhaite insérer&nbsp;:

* l’élément `(12, 'Opera')` on devrait l’insérer au tout début, à la position 0 de `navigateurs.liste_priorite`&nbsp;;
* l’élément `(6, 'Brave')` on devrait l’insérer à la position 2 juste avant `(5, 'Chrome')`&nbsp;;
* l’élément `(0, 'Safari')` on devrait l’insérer à la position 4 c’est-à-dire l’ajouter à la fin de la liste.

Pour déterminer la position d’insertion d’un nouvel élément on adapte la méthode dite de recherche dichotomique dans une liste triée dans l’ordre décroissant des numéros de priorités (voir la méthode `index_insertion_element`).

On compare la priorité du tuple `element` à la priorité du tuple se situant au milieu de la `liste_priorite`.

* si elle est strictement supérieure on recommence dans la moitié gauche de `liste_priorite`&nbsp;;
* si elle est strictement inférieure on recommence dans la moitié droite de `liste_priorite`&nbsp;;
* si elle est égale la position devra être le milieu.

<div class="sl-steps" start="9" markdown>

1. Donner le coût en temps de la recherche dichotomique.

    //// html | div.reponse
    La taille de la zone de recherche est divisée par deux à chaque étape&nbsp;: le coût est **logarithmique**, en $O(\log_2 n)$ où $n$ est la longueur de la liste.
    ////

1. Recopier et compléter les huit lignes 24, 29, 30, 31, 32, 33, 36, et 37 du code de la méthode `index_insertion_element` qui prend en paramètre un élément `element` et qui renvoie la position d’insertion de l’élément `element` en utilisant une méthode dichotomique.

    //// html | div.reponse
    ```python linenums="23" hl_lines="2 7 8 9 10 11 14 15"
            if self.est_vide():
                 return 0
            else:
                 debut = 0
                 fin = len(self.liste_priorite) - 1
                 milieu = (debut + fin) // 2
                 while debut <= fin:
                     if self.liste_priorite[milieu][0] > element[0]:
                         debut = milieu + 1
                     elif self.liste_priorite[milieu][0] < element[0]:
                         fin = milieu - 1
                     else:
                         # cas d'égalité de priorité
                         return milieu
                     milieu = (debut + fin) // 2
                 return milieu + 1
    ```

    Par exemple, pour `(6, 'Brave')`&nbsp;: milieu 1 (priorité 8 > 6) donc `debut = 2`&nbsp;; milieu 2 (5 < 6) donc `fin = 1`&nbsp;; milieu devient 1, la boucle s’arrête et on renvoie 2.
    ////

1. Écrire, sans utiliser la méthode `insert` des listes Python, une méthode `inserer` qui prend en paramètre un élément `element`, et modifie `liste_priorite` en insérant l’élément `element` à la position adéquate de la liste triée par ordre décroissant des numéros de priorités.

    Exemples&nbsp;:

    ```pycon
    >>> navigateurs.liste_priorite
    [(10, 'Edge'), (8, 'Firefox'), (5, 'Chrome'), (1, 'Vivaldi')]
    >>> navigateurs.inserer((16, 'Brave'))
    >>> navigateurs.liste_priorite
    [(16, 'Brave'), (10, 'Edge'), (8, 'Firefox'), (5, 'Chrome'), (1, 'Vivaldi')]
    >>> navigateurs.inserer((6, 'Safari'))
    >>> navigateurs.liste_priorite
    [(16, 'Brave'), (10, 'Edge'), (8, 'Firefox'),(6, 'Safari'), (5, 'Chrome'), (1, 'Vivaldi')]
    >>> navigateurs.inserer((0, 'Lynx'))
    >>> navigateurs.liste_priorite
    [(16, 'Brave'), (10, 'Edge'), (8, 'Firefox'),(6, 'Safari'), (5, 'Chrome'), (1, 'Vivaldi'), (0, 'Lynx')]
    ```

    //// html | div.reponse
    On agrandit la liste d’une case, on décale d’un cran vers la droite les éléments situés après la position d’insertion, puis on place l’élément&nbsp;:

    ```python
        def inserer(self, element):
            pos = self.index_insertion_element(element)
            self.liste_priorite.append(element)
            for i in range(len(self.liste_priorite) - 1, pos, -1):
                self.liste_priorite[i] = self.liste_priorite[i - 1]
            self.liste_priorite[pos] = element
    ```
    ////

</div>


## Exercice 3 – Réseau d’échange de plantes

*Cet exercice porte principalement sur les systèmes d’exploitation, les réseaux et la programmation de base en Python.*

Une association de jardinage anime un réseau d’échange de plantes.

### Partie A

Les échanges de plantes sont traités à travers un système de gestion de fichiers dans un espace de stockage partagé.

Le répertoire `association` est positionné à la racine du système de fichiers.

Un répertoire `annonces` contient des fichiers au format HTML décrivant l’échange souhaité. Le fichier contient notamment le nom de la personne qui soumet l’annonce et décrit la plante proposée ainsi que le type de plante souhaitée en échange. Chaque adhérent dispose d’un répertoire à son nom à l’intérieur du répertoire `adherents`.

La figure ci-dessous donne un extrait de l’arborescence&nbsp;:

```text
|---+ association
    |---+ adherents
    |   |---+ abi
    |   |   |--tulipe_chen.html
    |   |   |--muguet_abi.html
    |   |
    |   |---+ bachir
    |   |   |--reseda_dana.html
    |   |
    |   | [...]
    |
    |---+ annonces
    |   |--rosier_abi.html
    |   |--pivoine_bachir.html
```

L’utilisateur manipule le système de fichiers à travers un terminal (en ligne de commande). Il travaille sur un système de type Unix.

<div class="sl-steps" markdown>

1. Décrire le résultat de la commande `ls /association` saisie dans un terminal.

    //// html | div.reponse
    Elle affiche le contenu du répertoire `/association`, c’est-à-dire les deux répertoires `adherents` et `annonces`.
    ////

1. Le répertoire courant dans le terminal est `/association`. Parmi les commandes systèmes suivantes, identifier celle qui permet de définir `annonces` comme répertoire courant.

    * `cd /annonces`
    * `cd ../annonces`
    * `cd annonces`
    * `cd association/annonces`

    //// html | div.reponse
    `cd annonces` (chemin relatif depuis `/association`). Les autres désignent `/annonces` ou `/association/association/annonces`, qui n’existent pas.
    ////

</div>

Les quatre premières lignes de la documentation obtenue avec la commande `cp --help` sont les suivantes&nbsp;:

```text
Utilisation : cp [OPTION]... [-T] SOURCE DEST
         ou : cp [OPTION]... SOURCE... RÉPERTOIRE
         ou : cp [OPTION]... -t RÉPERTOIRE SOURCE...
Copier la SOURCE vers DEST ou plusieurs SOURCEs vers
RÉPERTOIRE.
```

Les quatre premières lignes du résultat de `mv --help` sont&nbsp;:

```text
Utilisation : mv [OPTION]... [-T] SOURCE DEST
         ou : mv [OPTION]... SOURCE... RÉPERTOIRE
         ou : mv [OPTION]... -t RÉPERTOIRE SOURCE...
Renommer SOURCE en DEST, ou déplacer le ou les SOURCEs vers
RÉPERTOIRE.
```

<div class="sl-steps" start="3" markdown>

1. Expliquer la différence entre les commandes suivantes en précisant le nombre d’exemplaires du fichier `rosier_abi.html` à l’issue de chacune d’elles.

    * `cp rosier_abi.html ../adherents/abi/`
    * `mv rosier_abi.html ../adherents/abi/`

    //// html | div.reponse
    (Le répertoire courant est `/association/annonces`.)

    * `cp` **copie** le fichier dans le répertoire `abi`&nbsp;: l’original reste dans `annonces`, il y a donc **2 exemplaires**&nbsp;;
    * `mv` **déplace** le fichier vers le répertoire `abi`&nbsp;: il disparaît de `annonces`, il n’y a qu’**1 exemplaire**.
    ////

</div>

Abi propose une annonce à laquelle Bachir voudra répondre. L’annonce d’Abi figure dans la page `rosier_abi.html` qui s’affiche ainsi dans un navigateur&nbsp;:

![](assets/25-NSIJ1AS1-3.1.svg){ .center-img }
/// caption
Figure 1. `rosier_abi.html`.
///

Bachir devra répondre à l’annonce dans le code `HTML` de la page `rosier_abi.html` ci-dessous.

```html
<html><body>
<h1>Échange un rosier bicolore "Léo Ferré"</h1>

<h2>Proposition de troc</h2>
<table>
    <tr><td>Nom :</td> <td>Abi</td></tr>
    <tr><td>Plante :</td><td>Rosier Léo Ferré</td></tr>
    <tr><td>Lien : </td><td><a href="monsiteperso.fr/abi/photo_rosier.jpg">Photo du rosier</a></td></tr>
</table>

<h2>En échange de</h2>
<table>
    <tr><td>Nom :</td><td></td></tr>
    <tr><td>Plante :</td><td>Orchidée</td></tr>
    <tr><td>Lien : </td><td></td></tr>
</table>
</body></html>
```

Pour répondre à l’annonce Bachir doit écrire au bon endroit dans le code source de la page HTML les informations suivantes&nbsp;:

* Nom&nbsp;: Bachir
* Plante&nbsp;: Orchidée noire Cymbidium
* Lien&nbsp;: `monsiteperso.fr/bachir/orchidee.jpg`

<div class="sl-steps" start="4" markdown>

1. Recopier et compléter la section de code que Bachir doit modifier pour répondre à l’annonce.

    //// html | div.reponse
    ```html
    <h2>En échange de</h2>
    <table>
        <tr><td>Nom :</td><td>Bachir</td></tr>
        <tr><td>Plante :</td><td>Orchidée noire Cymbidium</td></tr>
        <tr><td>Lien : </td><td><a href="monsiteperso.fr/bachir/orchidee.jpg">Photo de l'orchidée</a></td></tr>
    </table>
    ```
    ////

</div>

Lorsqu’une personne veut répondre à l’annonce, elle procède selon l’algorithme suivant&nbsp;:

* Étape 1&nbsp;: elle ouvre la page HTML dans un éditeur&nbsp;;
* Étape 2&nbsp;: elle ajoute les informations nécessaires à l’échange&nbsp;;
* Étape 3&nbsp;: elle enregistre les modifications&nbsp;;
* Étape 4&nbsp;: elle fait une copie de l’annonce complétée vers son répertoire personnel&nbsp;;
* Étape 5&nbsp;: l’exemplaire original modifié est déplacé vers le répertoire personnel de la personne qui a proposé l’annonce.

À l’issue de cet algorithme, l’annonce a disparu du répertoire `annonces`.

<div class="sl-steps" start="5" markdown>

1. Bachir et Chen veulent tous les deux répondre à l’annonce. Ils exécutent chacun l’algorithme sensiblement à la même heure. En détaillant étape par étape un exemple, expliquer pourquoi cet algorithme se comporte mal avec la mise en concurrence des deux propositions d’échange.

    //// html | div.reponse
    Un déroulement possible&nbsp;:

    1. Bachir ouvre `rosier_abi.html` (étape 1), puis Chen ouvre le même fichier (étape 1)&nbsp;: tous deux voient l’annonce vierge&nbsp;;
    2. Bachir complète et enregistre (étapes 2 et 3)&nbsp;;
    3. Chen complète et enregistre à son tour (étapes 2 et 3)&nbsp;: son enregistrement **écrase** la réponse de Bachir&nbsp;;
    4. Bachir copie l’annonce dans son répertoire (étape 4)&nbsp;: il récupère en fait la version de Chen, puis la déplace chez Abi (étape 5)&nbsp;;
    5. Chen veut copier puis déplacer le fichier (étapes 4 et 5), mais il n’existe plus dans `annonces`&nbsp;: les commandes échouent.

    Bachir croit avoir conclu l’échange alors que c’est la réponse de Chen qu’Abi reçoit&nbsp;: les données sont incohérentes, car les deux accès concurrents à la même ressource ne sont pas protégés.
    ////

1. Proposer un nouvel algorithme qui empêche le conflit précédent.

    //// html | div.reponse
    Il faut «&nbsp;réserver&nbsp;» l’annonce avant de la modifier, par une opération qui ne peut réussir qu’une seule fois&nbsp;:

    * Étape 1&nbsp;: déplacer (`mv`) l’annonce du répertoire `annonces` vers son répertoire personnel. Si le fichier n’existe plus, c’est que quelqu’un d’autre a déjà répondu&nbsp;: on s’arrête&nbsp;;
    * Étape 2&nbsp;: ouvrir la page dans un éditeur, ajouter ses informations et enregistrer&nbsp;;
    * Étape 3&nbsp;: copier l’annonce complétée vers le répertoire personnel de la personne qui a proposé l’annonce.

    Comme le déplacement retire immédiatement l’annonce du répertoire `annonces`, une seule personne peut l’obtenir (c’est le principe d’un verrou).
    ////

</div>

### Partie B

Les membres de l’association s’organisent en réseau afin de s’échanger les plantes de la main à la main.

Certains membres de l’association se rencontrent très régulièrement. Dans ce cas, on dira qu’ils sont amis. Quand un membre de l’association doit faire parvenir une plante, il la confie à un ami qui lui-même la confiera à quelqu’un d’autre, à l’image des routeurs au cœur d’Internet qui se transmettent les messages à router.

Pour acheminer au mieux les plantes, l’association s’inspire du protocole RIP. Ce protocole de routage s’adapte aux modifications du réseau.

On rappelle que le protocole RIP vise à minimiser le nombre de sauts sur les chemins de routage construits. Dans le contexte de l’exercice, il s’agira de minimiser le nombre d’échanges entre adhérents pour faire parvenir la plante à son destinataire.

Les membres sont donc amenés à servir d’intermédiaire. Dans ce cadre, chaque membre construit l’équivalent d’une table de routage.

La table de routage d’Abi est la suivante&nbsp;:

<div class="center-table" markdown>

| Destinataire | Intermédiaire | Distance |
|:-:|:-:|:-:|
| Bachir | Bachir | 1 |
| Chen | Bachir | 2 |
| Dana | Dana | 1 |
| Edie | Dana | 2 |

</div>
/// caption
Table de routage d’Abi
///

D’après cette table, Abi est amie avec Bachir. Si Abi doit faire parvenir une plante à Chen, elle doit la confier à Bachir car il est un ami de Chen. La distance correspond au nombre de rencontres nécessaires pour faire parvenir la plante.

Exemple&nbsp;: dans le tableau, on lit que la distance entre Abi et Chen vaut 2 car si Abi veut faire parvenir un rosier à Chen, il faut que Abi confie le rosier à Bachir puis que Bachir le donne à Chen. Edie n’est pas un ami d’Abi, son nom ne peut pas apparaitre dans la colonne «&nbsp;Intermédiaire&nbsp;».

<div class="sl-steps" start="7" markdown>

1. Reproduire le graphe ci-dessous puis ajouter une arête pour que le graphe devienne cohérent avec la table de routage d’Abi.

    ![](assets/25-NSIJ1AS1-3.2.svg){ .center-img }
    /// caption
    Figure 2. Relations entre les membres de l’association.
    ///

    //// html | div.reponse
    D’après la table, Edie est à distance 2 d’Abi en passant par Dana&nbsp;: Dana et Edie doivent être amies. On ajoute l’arête Dana – Edie.

    ![](assets/25-NSIJ1AS1-3.2C.svg){ .center-img }
    ////

</div>

Frida rejoint l’association. Elle est amie avec Abi. À son arrivée dans l’association, Frida ne connaît personne d’autre. Pour construire sa table de routage, Frida exploite les informations de la table de routage d’Abi.

<div class="sl-steps" start="8" markdown>

1. Reproduire et compléter la table de routage de Frida.

    /// html | div.center-table

    | Destinataire | Intermédiaire | Distance |
    |:-:|:-:|:-:|
    | Abi | Abi | 1 |
    | Bachir | | |
    | Chen | | |
    | Dana | | |
    | Edie | | |

    ///
    /// caption
    Table de routage de Frida
    ///

    //// html | div.reponse
    Tout passe par Abi, avec une distance augmentée de 1&nbsp;:

    /// html | div.center-table

    | Destinataire | Intermédiaire | Distance |
    |:-:|:-:|:-:|
    | Abi | Abi | 1 |
    | Bachir | Abi | 2 |
    | Chen | Abi | 3 |
    | Dana | Abi | 2 |
    | Edie | Abi | 3 |

    ///
    ////

</div>

Abi met également sa table de routage à jour pour y inclure Frida, puis elle va communiquer sa table de routage à tous ses autres amis (Bachir et Dana). Par la suite, Bachir et Dana, à leur tour, vont communiquer leur table de routage à leurs amis, et ainsi de suite.

<div class="sl-steps" start="9" markdown>

1. Décrire les modifications que doivent faire Abi, Bachir, Chen, Dana et Edie dans leur table de routage respective suite à l’arrivée de Frida.

    //// html | div.reponse
    Chacun ajoute une ligne pour la destinataire Frida&nbsp;:

    * Abi&nbsp;: Frida, intermédiaire Frida, distance 1&nbsp;;
    * Bachir&nbsp;: Frida, intermédiaire Abi, distance 2&nbsp;;
    * Dana&nbsp;: Frida, intermédiaire Abi, distance 2&nbsp;;
    * Chen&nbsp;: Frida, intermédiaire Bachir (ou Dana), distance 3&nbsp;;
    * Edie&nbsp;: Frida, intermédiaire Dana, distance 3.
    ////

</div>

Après quelques semaines les relations ont évolué, certains liens se sont rompus et un nouvel adhérent est arrivé. Abi et Frida échangent les informations de leur table de routage respective afin de les actualiser.

<div class="center-table" markdown>

| Destinataire | Intermédiaire | Distance |
|:-:|:-:|:-:|
| Bachir | Bachir | 1 |
| Chen | Bachir | 3 |
| Dana | Dana | 1 |
| Edie | Dana | 2 |
| Frida | Frida | 1 |
| Guy | Dana | 3 |
| Hakim | Hakim | 1 |

</div>
/// caption
Table de routage d’Abi
///

<div class="center-table" markdown>

| Destinataire | Intermédiaire | Distance |
|:-:|:-:|:-:|
| Abi | Abi | 1 |
| Bachir | Abi | 2 |
| Chen | Chen | 1 |
| Dana | Abi | 2 |
| Edie | Guy | 2 |
| Guy | Guy | 1 |

</div>
/// caption
Table de routage de Frida
///

<div class="sl-steps" start="10" markdown>

1. Décrire les modifications que chacune d’elles doit apporter à sa table de routage afin de maintenir les routes les plus courtes pour chaque destinataire.

    //// html | div.reponse
    * **Abi** (avec la table de Frida, distances + 1)&nbsp;: Chen est à 1 + 1 = 2 via Frida (au lieu de 3), Guy à 1 + 1 = 2 via Frida (au lieu de 3). Abi remplace donc ses lignes par Chen (Frida, 2) et Guy (Frida, 2). Pour Edie, 2 + 1 = 3 n’améliore pas la distance 2.
    * **Frida** (avec la table d’Abi, distances + 1)&nbsp;: Hakim n’est pas dans sa table, elle ajoute Hakim (Abi, 2). Les autres routes via Abi ne sont pas plus courtes.
    ////

</div>

### Partie C

Dans cette partie, les tables de routage sont structurées sous forme de dictionnaires. Les clés du dictionnaire sont les destinataires. La valeur associée à un destinataire est le tuple `(intermediaire, distance)`.

La table de routage d’Abi est la suivante&nbsp;:

```python linenums="1"
table_abi = {'Abi'    : ('Abi'    , 0),
             'Bachir' : ('Bachir' , 1),
             'Chen'   : ('Bachir' , 3),
             'Dana'   : ('Dana'   , 1),
             'Edie'   : ('Dana'   , 2),
             'Guy'    : ('Dana'   , 3),
             'Hakim'  : ('Hakim'  , 1)}
```

La table de routage d’Hakim est la suivante&nbsp;:

```python linenums="1"
table_hakim = {'Ines'  : ('Janus' , 2),
               'Janus' : ('Janus' , 1)}
```

<div class="sl-steps" start="11" markdown>

1. En vous appuyant sur la table de routage d’Hakim, répondre par vrai ou faux à chacune des affirmations suivantes&nbsp;:

    * Hakim et Janus sont amis&nbsp;;
    * Hakim et Ines sont amis&nbsp;;
    * Janus et Ines sont amis.

    //// html | div.reponse
    * Hakim et Janus sont amis&nbsp;: **vrai** (Janus est à distance 1, il est son propre intermédiaire)&nbsp;;
    * Hakim et Ines sont amis&nbsp;: **faux** (Ines est à distance 2)&nbsp;;
    * Janus et Ines sont amis&nbsp;: **vrai** (Hakim atteint Ines en 2 étapes en passant par Janus, donc Janus remet directement la plante à Ines).
    ////

</div>

La fonction `amis` prend en argument une table de routage d’une personne et elle renvoie la liste de ses amis, c’est-à-dire la liste des intermédiaires, sans doublon. La fonction a été correctement programmée, mais par erreur les lignes de codes ont été mélangées (elles ont été triées dans l’ordre alphanumérique croissant). Les espaces en début de ligne ont été conservés et ils sont donc corrects, seul l’ordre des lignes a été modifié.

```python linenums="1"
            liste.append(intermediaire)
        if intermediaire not in liste:
    """renvoie la liste des intermédiaires de la table de routage, sans doublon"""
    for (intermediaire, distante) in table.values():
    liste = []
    return liste
def amis(table):
```

<div class="sl-steps" start="12" markdown>

1. Remettre les lignes de codes dans le bon ordre.

    //// html | div.reponse
    Ordre des lignes&nbsp;: 7, 3, 5, 4, 2, 1, 6.

    ```python
    def amis(table):
        """renvoie la liste des intermédiaires de la table de routage, sans doublon"""
        liste = []
        for (intermediaire, distante) in table.values():
            if intermediaire not in liste:
                liste.append(intermediaire)
        return liste
    ```
    ////

</div>

Dans le but d’automatiser la mise à jour des tables de routages, il est proposé le programme suivant&nbsp;:

```python linenums="1"
def maj(ma_table, ami, table_ami):
    """mise à jour de ma_table (dict) avec les
    informations de table_ami (dict).
    ami est du type str."""

    if ami not in ma_table.keys():
        ma_table[ami] = ( ... , ... )

    for adh in table_ami.keys():
        (intermediaire, distance) = table_ami[adh]
        if adh not in ma_table.keys():
            ma_table[adh] = (intermediaire, distance + 1)
        if ma_table[adh][...] > distance + 1:
            ma_table[adh] = (ami, ...)

    for adh in ma_table.keys():
        (intermediaire, distance) = ma_table[adh]
        if adh not in table_ami.keys() and adh != ami and intermediaire == ami:
            ma_table[adh] = (None, float('inf'))

    return ma_table
```

La fonction `maj` prend en paramètres&nbsp;:

* un dictionnaire `ma_table` représentant une table de routage&nbsp;;
* une chaîne de caractères `ami` désignant le nom de l’ami&nbsp;;
* un dictionnaire `table_ami` représentant la table de routage de l’ami. C’est de cette table de routage que sont extraites les informations utiles.

Cette fonction met à jour la table de routage `ma_table`.

<div class="sl-steps" start="13" markdown>

1. Expliquer le test de la ligne 6 du code de la fonction `maj`.

    //// html | div.reponse
    Si l’ami qui envoie sa table n’apparaît pas encore comme destinataire dans `ma_table` (nouvel ami), il faut l’y ajouter&nbsp;: c’est un voisin direct.
    ////

1. Recopier et compléter la ligne 7 du code de la fonction `maj`.

    //// html | div.reponse
    Un ami est atteint directement, en une rencontre&nbsp;:

    ```python linenums="7"
            ma_table[ami] = (ami, 1)
    ```
    ////

1. La boucle de la ligne 9 parcourt les clés de `table_ami` pour mettre à jour les informations de `ma_table`. Recopier et compléter les lignes 13 et 14 du code de la fonction `maj`.

    //// html | div.reponse
    Si passer par l’ami donne une route plus courte, on la retient&nbsp;:

    ```python linenums="13"
            if ma_table[adh][1] > distance + 1:
                ma_table[adh] = (ami, distance + 1)
    ```
    ////

</div>

La fonction `nettoie`, dont le code est donné ci-après, prend en paramètre un dictionnaire `table` représentant une table de routage. Elle a pour objectif de supprimer les entrées du dictionnaire des membres devenus injoignables (suite à la mise-à-jour de la table dans la fonction `maj` aux lignes 16 à 19).

```python linenums="1"
def nettoie(table):
    """Supprime toute les noms qui ne sont pas joignables"""
    for (adh, ligne) in table.items():
        if ligne[0] == None:
            del table[adh]
```

Il est impossible, avec le langage Python, de supprimer des entrées dans un dictionnaire à l’intérieur d’une boucle qui le parcourt. C’est la raison pour laquelle, à l’exécution de cette fonction avec une certaine table, on obtient l’erreur suivante&nbsp;:

```pycon
Traceback [...]line 1, in nettoie
    for (adh, ligne) in table.items():
RuntimeError: dictionary changed size during iteration
```

<div class="sl-steps" start="16" markdown>

1. Proposer une version corrigée de la fonction `nettoie` qui évite le déclenchement de l’erreur décrite.

    //// html | div.reponse
    On repère d’abord les entrées à supprimer, puis on les supprime dans une seconde boucle qui ne parcourt pas le dictionnaire&nbsp;:

    ```python
    def nettoie(table):
        """Supprime tous les noms qui ne sont pas joignables"""
        a_supprimer = []
        for (adh, ligne) in table.items():
            if ligne[0] == None:
                a_supprimer.append(adh)
        for adh in a_supprimer:
            del table[adh]
    ```
    ////

</div>
