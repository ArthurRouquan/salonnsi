---
hide:
  - navigation
---

[:lucide-arrow-left: Retour aux sujets](../index.md#sujets-2023){ .retour }

# Sujet 2023 Amérique du Sud Jour 2

/// html | div.pdf-links
[:lucide-file-down: Sujet complet](../pdfs/23-NSIJ2AS1.pdf){ download="23-NSIJ2AS1.pdf" }
[:lucide-file-down: Exercice 1](../pdfs/23-NSIJ2AS1-1.pdf){ download="23-NSIJ2AS1-1.pdf" }
[:lucide-file-down: Exercice 2](../pdfs/23-NSIJ2AS1-2.pdf){ download="23-NSIJ2AS1-2.pdf" }
[:lucide-file-down: Exercice 3](../pdfs/23-NSIJ2AS1-3.pdf){ download="23-NSIJ2AS1-3.pdf" }
///


## Exercice 1 – Évaluation d’expressions

On s’intéresse à l’évaluation d’expressions mathématiques, comportant uniquement des additions et des multiplications. On utilisera pour cela les structures de file et de pile, dont les interfaces sont données ci-dessous.

!!! note "Interface de la classe `Pile`"
    * `Pile()`&nbsp;: crée une pile vide
    * `empile(el)`&nbsp;: empile l’élément `el` au sommet de la pile
    * `depile()`&nbsp;: supprime et renvoie l’élément au sommet de la pile&nbsp;; déclenche une erreur si la pile est vide
    * `est_vide()`&nbsp;: renvoie `True` si la pile est vide, `False` sinon

!!! note "Interface de la classe `File`"
    * `File()`&nbsp;: crée une file vide
    * `enfile(el)`&nbsp;: ajoute l’élément `el` à la queue de la file
    * `defile()`&nbsp;: supprime et renvoie l’élément en tête de la file&nbsp;; déclenche une erreur si la file est vide
    * `est_vide()`&nbsp;: renvoie `True` si la file est vide, `False` sinon

Afin de tenir compte des priorités des opérations, on représente ces expressions par des arbres binaires. Ainsi, l’expression $1 + 5 \times (3 + 9)$ est représentée par l’arbre suivant.

![](assets/23-NSIJ2AS1-1.1.svg){ .center-img }
/// caption
Figure 1
///

<div class="sl-steps" markdown>

1. Donner l’expression représentée par l’arbre ci-dessous.

    ![](assets/23-NSIJ2AS1-1.2.svg){ .center-img }
    /// caption
    Figure 2
    ///

    //// html | div.reponse
    $(2 \times 3 + 4 \times 5) \times 2$, qui vaut $(6+20)\times2 = 52$.
    ////

1. On décide d’implémenter en Python un arbre binaire à l’aide de la classe `Noeud` ci-dessous&nbsp;:

    ```python
    class Noeud:
        def __init__(self, etiquette, gauche, droit):
            self.etiq = etiquette
            self.sag = gauche
            self.sad = droit
    ```

    Un sous-arbre vide sera représenté par `None`. Dessiner l’arbre `expression` qui est défini par le code suivant.

    ```python
    feuille2 = Noeud("2", None, None)
    feuille3 = Noeud("3", None, None)
    feuille4 = Noeud("4", None, None)
    feuille5 = Noeud("5", None, None)
    feuille6 = Noeud("6", None, None)
    noeud0 = Noeud("*", feuille2, feuille3)
    noeud1 = Noeud("+", feuille5, feuille6)
    noeud2 = Noeud("+", noeud0, feuille4)
    expression = Noeud("*", noeud2, noeud1)
    ```

    //// html | div.reponse
    ![](assets/23-NSIJ2AS1-1.2C.svg){ .center-img }

    Il représente l’expression $(2\times3+4)\times(5+6)$.
    ////

1. Le parcours suffixe (aussi appelé postfixe) d’un arbre représentant une expression mathématique permet d’en obtenir une représentation appelée notation polonaise inversée.

    **a.** Donner la liste des étiquettes de l’arbre de la question 1 (Figure 2) dans l’ordre du parcours suffixe de cet arbre.

    //// html | div.reponse
    2, 3, ×, 4, 5, ×, +, 2, ×
    ////

    **b.** On donne ci-après trois propositions de fonctions récursives dont le premier paramètre est un arbre représentant une expression mathématique et le deuxième est une file initialement vide. Laquelle de ces fonctions renvoie la file contenant les étiquettes de l’arbre dans l’ordre du parcours suffixe&nbsp;?

    **Proposition 1**

    ```python
    def suffixe(arbre, file):
        if arbre != None:
            file.enfile(arbre.etiq)
            parcours_g = suffixe(arbre.sag, file)
            parcours_d = suffixe(arbre.sad, file)
        return file
    ```

    **Proposition 2**

    ```python
    def suffixe(arbre, file):
        if arbre != None:
            parcours_g = suffixe(arbre.sag, file)
            file.enfile(arbre.etiq)
            parcours_d = suffixe(arbre.sad, file)
        return file
    ```

    **Proposition 3**

    ```python
    def suffixe(arbre, file):
        if arbre != None:
            parcours_g = suffixe(arbre.sag, file)
            parcours_d = suffixe(arbre.sad, file)
            file.enfile(arbre.etiq)
        return file
    ```

    //// html | div.reponse
    La **proposition 3**&nbsp;: l’étiquette de la racine est ajoutée après les parcours des deux sous-arbres. (La proposition 1 réalise un parcours préfixe, la 2 un parcours infixe.)
    ////

1. L’évaluation d’une expression mathématique consiste à effectuer les différentes opérations pour obtenir le résultat du calcul correspondant.

    On donne un algorithme qui permet d’évaluer une expression donnée sous la forme d’un arbre&nbsp;:

    * On effectue un parcours suffixe de cet arbre pour obtenir une file contenant ses étiquettes dans l’ordre de la notation polonaise inversée.
    * Pour chaque élément défilé,
        * si c’est un nombre, on l’empile&nbsp;;
        * si c’est un opérateur (`'+'` ou `'*'`), on dépile les deux éléments `d` et `g` au sommet de la pile, et on empile le résultat de l’opération appliquée à `g` et `d`.
    * Lorsque la file est vide, la pile contient un seul élément&nbsp;: le résultat de l’évaluation de l’expression.

    Par exemple, lors de l’évaluation de l’expression en notation polonaise inversée `3 10 + 5 ×`, voici les différents états de la pile, suite au défilement d’un élément&nbsp;:

    /// html | div.center-table
    | Élément défilé | 3 | 10       | + | 5       | × |
    |:--------------:|:-:|:--------:|:-:|:-------:|:-:|
    | Pile (sommet en haut) | 3 | 10 / 3 | 13 | 5 / 13 | 65 |
    ///

    La fonction `evalue(arbre)` implémente cet algorithme. Elle renvoie le résultat de l’évaluation d’une expression mathématique représentée par un arbre binaire `arbre` passé en paramètre. Sur votre copie, recopier et compléter cette fonction. On pourra utiliser la fonction `op` définie ci-dessous&nbsp;:

    ```python
    def op(symbole, x, y):
        if symbole == '+':
            return int(x) + int(y)
        else:
            return int(x) * int(y)
    ```

    ```python
    def evalue(arbre):
        f = suffixe(arbre, File())
        p = Pile()
        while ... :
            elt = f.defile()
            if elt == '+' or elt == '*':

                ... # plusieurs lignes

            else:
                ...
        return ...
    ```

    //// html | div.reponse
    ```python
    def evalue(arbre):
        f = suffixe(arbre, File())
        p = Pile()
        while not f.est_vide() :
            elt = f.defile()
            if elt == '+' or elt == '*':
                d = p.depile()
                g = p.depile()
                p.empile(op(elt, g, d))
            else:
                p.empile(elt)
        return p.depile()
    ```

    Le premier élément dépilé est l’opérande de droite `d`. Ici l’ordre importe peu (l’addition et la multiplication sont commutatives), mais il compterait pour une soustraction ou une division.
    ////

</div>


## Exercice 2 – Jeu de go en ligne

*Les deux parties de cet exercice sont indépendantes.*

Le jeu de go est un jeu de société originaire de Chine. Il oppose deux adversaires qui placent à tour de rôle des pierres, respectivement noires et blanches, sur un plateau.

### Partie A&nbsp;: Réseau

Baduk et Igo jouent une partie de go grâce à une application en ligne, hébergée sur un serveur. La portion de réseau au voisinage des ordinateurs de Baduk, d’Igo et du serveur de jeu est représentée ci-dessous.

![](assets/23-NSIJ2AS1-2.1.svg){ .center-img }

<div class="sl-steps" markdown>

1. Les tables de routage des routeurs sont les suivantes. La métrique permettant ici de décider du meilleur chemin vers un routeur distant est le nombre de sauts.

    /// html | div.center-table
    | Routeur | Destination | Passerelle | Métrique |
    |:-------:|:-----------:|:----------:|:--------:|
    | R1      | R2, R3, R5  | -          | 1        |
    | R1      | R4          | R2         | 2        |
    | R1      | R6          | R3         | 2        |
    | R2      | R1, R4      | -          | 1        |
    | R2      | R3, R5, R6  | R4         | 2        |
    | R3      | R1, R4, R5, R6 | -       | 1        |
    | R3      | R2          | R4         | 2        |
    | R4      | R2, R3, R5, R6 | -       | 1        |
    | R4      | R1          | R5         | 2        |
    | R5      | R1, R3, R4  | -          | 1        |
    | R5      | R2          | R1         | 2        |
    | R5      | R6          | R4         | 2        |
    | R6      | R3, R4      | -          | 1        |
    | R6      | R1, R5      | R3         | 2        |
    | R6      | R2          | R4         | 2        |
    ///

    /// caption
    Tables de routage des routeurs R1 à R6
    ///

    Igo effectue un coup grâce à son application puis Baduk joue à son tour. Les données partent de la machine d’Igo vers le serveur puis sont transmises à la machine de Baduk. Les données du coup de Baduk sont envoyées de sa machine vers le serveur puis transmises à la machine d’Igo.

    En utilisant les tables de routage fournies, indiquer un chemin emprunté par les données lors de ces échanges.

    //// html | div.reponse
    Le serveur est relié à R4, Baduk à R1 et Igo à R6.

    * Coup d’Igo&nbsp;: Igo → R6 → R4 → serveur (R4 est voisin de R6), puis serveur → R4 → R5 → R1 → Baduk (dans la table de R4, R1 est atteint par R5).
    * Coup de Baduk&nbsp;: Baduk → R1 → R2 → R4 → serveur (dans la table de R1, R4 est atteint par R2), puis serveur → R4 → R6 → Igo.
    ////

1. Recopier la table de routage du routeur R3 avec une mise à jour possible suite à la rupture de la liaison entre les routeurs R3 et R4.

    //// html | div.reponse
    R3 n’a plus que trois voisins (R1, R5, R6). R4 est maintenant à 2 sauts, par R5 ou par R6&nbsp;; R2 reste à 2 sauts par R1.

    /// html | div.center-table
    | Destination | Passerelle | Métrique |
    |:-----------:|:----------:|:--------:|
    | R1, R5, R6  | -          | 1        |
    | R2          | R1         | 2        |
    | R4          | R5         | 2        |
    ///

    (La passerelle R6 convient aussi pour R4.)
    ////

</div>

### Partie B&nbsp;: Base de données

Dans cette partie, on pourra utiliser les mots clés suivants du langage SQL.

`SELECT`, `INSERT INTO`, `DISTINCT`, `WHERE`, `UPDATE`, `JOIN`, `COUNT`, `MIN`, `MAX`, `ORDER BY`

La fonction d’agrégation `COUNT(*)` renvoie le nombre d’enregistrements de la requête. Les fonctions d’agrégation `MIN(propriete)` et `MAX(propriete)` renvoient respectivement la plus petite et la plus grande valeur de l’attribut `propriete` pour les enregistrements de la requête. La commande `ORDER BY propriété` permet de trier les résultats d’une requête selon l’attribut `propriété`.

Le responsable de la fédération internationale de jeu de go enregistre dans une base de données les résultats de parties historiques.

Il définit pour cela des relations `Joueur`, `Partie` et `Tournoi` qui suivent le schéma relationnel suivant (les clés primaires sont soulignées et les clés étrangères sont précédées du caractère #).

* `Joueur` (<u>`idjoueur`</u>&nbsp;: `INT`, `nom`&nbsp;: `TXT`, `naissance`&nbsp;: `INT`, `nation`&nbsp;: `TXT`)
* `Partie` (<u>`#idjnoir`</u>&nbsp;: `INT`, <u>`#idjblanc`</u>&nbsp;: `INT`, <u>`#tournoi`</u>&nbsp;: `INT`, `jour`&nbsp;: `DATE`, `score`&nbsp;: `FLOAT`)
* `Tournoi` (<u>`idtournoi`</u>&nbsp;: `INT`, `nom`&nbsp;: `TXT`, `pays`&nbsp;: `TXT`)

Ainsi l’attribut `idjnoir` de la relation `Partie` est une clé étrangère qui fait référence à l’attribut `idjoueur` de la relation `Joueur`. `idjnoir` et `idjblanc` identifient les joueurs ayant respectivement les pierres noires et les pierres blanches.

<div class="sl-steps" start="3" markdown>

1. On suppose que ce schéma relationnel a été implémenté dans un système de gestion de base de données. La base de données est vide et on souhaite enregistrer les résultats d’un premier tournoi à l’aide des commandes SQL suivantes.

    ```sql linenums="1"
    INSERT INTO Joueur (idjoueur, nom, naissance, nation)
    VALUES (1 ,'Dosaku', 1645, 'Japon'),
           (2, 'Genan Inseki', 1798, 'Japon'),
           (3, 'Shusaku', 1829, 'Japon');

    INSERT INTO Partie (idjnoir, idjblanc, tournoi, jour, score)
    VALUES (2, 3, 1, '1846-09-12', -2);

    INSERT INTO Tournoi (idtournoi, nom, pays)
    VALUES (1, 'Osaka', 'Japon');
    ```

    **a.** Quelle est la nature de l’erreur produite par l’exécution de cette succession de commandes&nbsp;? Justifier.

    //// html | div.reponse
    C’est une violation de la contrainte de **clé étrangère** (intégrité référentielle)&nbsp;: au moment d’insérer la partie (lignes 6-7), l’attribut `tournoi` vaut 1, alors qu’aucun tournoi d’identifiant 1 n’existe encore dans la table `Tournoi`.
    ////

    **b.** Comment corriger la succession des commandes SQL données pour que le traitement s’effectue sans erreur&nbsp;?

    //// html | div.reponse
    Il suffit d’insérer le tournoi avant la partie&nbsp;: exécuter les lignes 9-10 avant les lignes 6-7 (l’insertion des joueurs peut rester en premier).
    ////

</div>

On donne ci-dessous un extrait des enregistrements contenus dans la base de données.

<div class="center-table" markdown>

| idjoueur | nom           | naissance | nation |
|:--------:|:-------------:|:---------:|:------:|
| 1        | Dosaku        | 1645      | Japon  |
| 2        | Genan Inseki  | 1798      | Japon  |
| 3        | Shusaku       | 1829      | Japon  |
| 4        | Kitani Minuro | 1909      | Japon  |
| 5        | Go Seigen     | 1914      | Chine  |
| 6        | Sakata Eio    | 1920      | Japon  |
| 7        | Rin Kaiho     | 1942      | Taiwan |
| 8        | Cho Chikun    | 1953      | Corée  |
| 9        | Rui Naiwei    | 1963      | Chine  |
| 10       | Lee Changho   | 1975      | Corée  |

</div>

/// caption
Joueur
///

<div class="center-table" markdown>

| idjnoir | idjblanc | tournoi | jour       | score |
|:-------:|:--------:|:-------:|:----------:|:-----:|
| 2       | 3        | 1       | 1846-09-12 | -2    |
| 4       | 5        | 0       | 1933-11-12 | 0     |
| 5       | 4        | 2       | 1939-09-28 | 2     |
| 5       | 6        | 0       | 1953-11-19 | 999   |
| 5       | 4        | 3       | 1961-06-28 | 999   |
| 6       | 5        | 3       | 1962-08-05 | 0     |
| 7       | 6        | 3       | 1967-08-09 | 2     |
| 7       | 8        | 4       | 1983-05-16 | -999  |
| 10      | 8        | 6       | 1993-04-24 | 0.5   |
| 9       | 10       | 5       | 2000-01-04 | 999   |

</div>

/// caption
Partie
///

<div class="center-table" markdown>

| idtournoi | nom            | pays   |
|:---------:|:--------------:|:------:|
| 0         | Inconnu        | Autre  |
| 1         | Osaka          | Japon  |
| 2         | Kamakura games | Japon  |
| 3         | Meijin         | Japon  |
| 4         | Honinbo        | Japon  |
| 5         | Guksu          | Corée  |
| 6         | Ton Yang Cup   | Corée  |

</div>

/// caption
Tournoi
///

<div class="sl-steps" start="4" markdown>

1. On considère la requête SQL ci-dessous.

    ```sql
    SELECT COUNT(*) FROM Partie
    WHERE idjnoir = 4 OR idjblanc = 4;
    ```

    **a.** Quel serait l’affichage produit par cette requête, appliquée aux seuls extraits des enregistrements donnés dans les tableaux précédents&nbsp;?

    //// html | div.reponse
    3 (les parties du 12/11/1933, du 28/09/1939 et du 28/06/1961).
    ////

    **b.** Expliquer avec une phrase ce que renvoie cette requête.

    //// html | div.reponse
    Elle renvoie le nombre de parties jouées par le joueur d’identifiant 4 (Kitani Minuro), qu’il ait eu les pierres noires ou les pierres blanches.
    ////

1. Proposer une requête qui renvoie, dans l’ordre alphabétique, les noms des tournois ayant eu lieu au Japon.

    //// html | div.reponse
    ```sql
    SELECT nom
    FROM Tournoi
    WHERE pays = 'Japon'
    ORDER BY nom;
    ```

    Sur l’extrait&nbsp;: Honinbo, Kamakura games, Meijin, Osaka.
    ////

1. Proposer une requête qui renvoie le nom des joueurs qui ont joué avec les pierres noires le 15 mars 2016.

    //// html | div.reponse
    ```sql
    SELECT Joueur.nom
    FROM Joueur
    JOIN Partie ON Joueur.idjoueur = Partie.idjnoir
    WHERE Partie.jour = '2016-03-15';
    ```
    ////

1. Expliquer avec une phrase ce que renvoie la requête ci-dessous.

    ```sql
    SELECT DISTINCT nom
    FROM Joueur
    JOIN Partie
         ON (Joueur.idjoueur = Partie.idjnoir
             OR Joueur.idjoueur = Partie.idjblanc)
    WHERE Partie.tournoi = 3;
    ```

    //// html | div.reponse
    Elle renvoie, sans doublon, les noms des joueurs ayant disputé au moins une partie (avec les noires ou avec les blanches) lors du tournoi d’identifiant 3, le Meijin. Sur l’extrait&nbsp;: Go Seigen, Kitani Minuro, Sakata Eio et Rin Kaiho.
    ////

</div>


## Exercice 3 – Règle d’encerclement au go

Au jeu de go, les deux adversaires placent à tour de rôle des pierres, respectivement noires et blanches, sur les intersections d’un plateau quadrillé appelé goban. Une partie se joue généralement sur un goban de $19 \times 19$ intersections, mais des gobans de $13 \times 13$ et $9 \times 9$ peuvent être utilisés pour s’entraîner.

On a reproduit ci-dessous un début de partie sur un goban de $19 \times 19$.

![](assets/23-NSIJ2AS1-3.1.svg){ .center-img }

On s’intéresse dans cet exercice à l’une des règles du jeu de go, dite d’encerclement, pour laquelle on doit compter ce qui s’appelle les libertés d’une pierre ou d’une chaîne de pierres.

Les libertés d’une pierre sont les intersections libres autour d’elle selon les quatre directions cardinales (nord, sud, est et ouest). Dans chacun des exemples suivants, on donne le nombre de libertés de chacune des pierres noires.

![](assets/23-NSIJ2AS1-3.2.svg){ .center-img }

On appelle chaîne de pierres une suite de pierres liées entre elles selon les directions cardinales. Le nombre de libertés d’une chaîne de pierres s’obtient alors en comptant, sans répétition, les libertés de chacune des pierres qui la composent.

Les exemples ci-dessous mettent en lumière cette règle sur une chaîne de pierres.

![](assets/23-NSIJ2AS1-3.3.svg){ .center-img }

On se propose de représenter un état du jeu sur un goban $n \times n$ (où $n$ peut valoir uniquement 9, 13 ou 19) par une liste de $n$ listes toutes de longueur $n$. Chaque intersection sera définie par un numéro de ligne `i` et un numéro de colonne `j`.

L’intersection en haut à gauche (nord-ouest) est repérée par les indices `i = 0` et `j = 0` tandis que celle en bas à gauche (sud-ouest) est repérée par les indices `i = n - 1` et `j = 0`.

Pour chaque intersection,

* la présence d’une pierre noire est codée par le nombre 1,
* celle d’une pierre blanche par le nombre −1,
* l’absence de pierre par le nombre 0.

Par exemple, voici un goban de $9 \times 9$ et sa représentation par la liste `goban`.

![](assets/23-NSIJ2AS1-3.4.svg){ .center-img }

```python
goban = [[0, 0, 0, 0, 0, 0, 0, 0, 0],
         [0, 0, 0, 0, 0, 0, 0, 0, 0],
         [0, 0,-1, 0,-1, 1, 0, 0, 0],
         [0, 0, 0, 0,-1, 0, 1, 1, 0],
         [0, 0,-1, 0, 1, 0, 0, 0, 0],
         [0, 0, 0, 0, 0, 0,-1, 0, 0],
         [0, 0, 1, 1, 0, 0,-1, 0, 0],
         [0, 0, 0, 0, 1, 0, 0, 0, 0],
         [0, 0, 0, 0, 0, 0, 0, 0, 0]
        ]
```

<div class="sl-steps" markdown>

1. **a.** La valeur de `goban[2][5]` indique la présence d’une pierre&nbsp;: donner sa couleur sans justifier.

    //// html | div.reponse
    Noire (`goban[2][5]` vaut 1).
    ////

    **b.** Sur votre copie, recopier et compléter la fonction ci-dessous afin qu’elle renvoie la représentation d’un goban de $n \times n$ vide.

    ```python
    def creer_goban_vide(n):
        assert n==9 or n==13 or n==19, "valeur de n non permise"
        ...
    ```

    //// html | div.reponse
    ```python
    def creer_goban_vide(n):
        assert n==9 or n==13 or n==19, "valeur de n non permise"
        return [[0 for j in range(n)] for i in range(n)]
    ```

    On crée une nouvelle liste pour chaque ligne&nbsp;: `[[0] * n] * n` répéterait $n$ fois la même liste, et modifier une ligne les modifierait toutes.
    ////

    **c.** Que se passe-t-il lors de l’appel `creer_goban_vide(11)`&nbsp;? Expliquer.

    //// html | div.reponse
    La condition de l’`assert` est fausse (11 ne vaut ni 9, ni 13, ni 19)&nbsp;: le programme s’arrête avec une erreur `AssertionError: valeur de n non permise`, et aucun goban n’est créé.
    ////

</div>

Pour la suite de l’exercice, on aura besoin de la fonction `est_valide(i, j, n)` définie par le code suivant.

```python
def est_valide(i, j, n):
    return 0<=i<n and 0<=j<n
```

Cette fonction renvoie la valeur `True` si les indices `i` et `j` passés en paramètres représentent une position valide sur un goban $n \times n$, et `False` sinon.

Cette fonction pourra être utilisée dans la suite de cet exercice.

<div class="sl-steps" start="2" markdown>

1. La fonction `libertes_pierre(go, pi, pj)` a pour paramètres une liste `go` représentant un goban et des indices `pi` et `pj` qui repèrent l’intersection où se situe une pierre. Cette fonction renvoie les positions des intersections libres autour de cette pierre sous la forme d’une liste de tuples où chaque tuple est l’une de ces positions.

    Par exemple, si `goban` représente le goban ci-dessous, l’appel `libertes_pierre(goban, 4, 2)` renvoie une liste qui contient, dans un ordre quelconque, les tuples `(4, 1)` et `(3, 2)`.

    ![](assets/23-NSIJ2AS1-3.5.svg){ .center-img }

    Sur votre copie, recopier et compléter le code ci-dessous.

    ```python
    def libertes_pierre(go, pi, pj):
        libertes = []
        n = len(go)

        ... # plusieurs lignes

        return libertes
    ```

    //// html | div.reponse
    ```python
    def libertes_pierre(go, pi, pj):
        libertes = []
        n = len(go)
        for i, j in [(pi+1, pj), (pi-1, pj), (pi, pj+1), (pi, pj-1)]:
            if est_valide(i, j, n) and go[i][j] == 0:
                libertes.append((i, j))
        return libertes
    ```

    On teste `est_valide` en premier&nbsp;: grâce à l’évaluation paresseuse de `and`, `go[i][j]` n’est lu que si la position existe.
    ////

1. Une chaîne de pierres sera représentée par une liste de tuples qui repèrent leurs positions. Afin de calculer le nombre de libertés d’une chaîne de pierres, on examine les libertés, sans répétition, de chacune des pierres qui la composent.

    On utilise pour cela une liste de listes `marquage` qui contient initialement des booléens tous égaux à `False`. Cette liste `marquage`, qui a les mêmes dimensions que le goban, permet de conserver une trace des libertés qui ne doivent pas être comptées plusieurs fois.

    Pour illustrer le rôle de la liste `marquage`, on considère, sur le goban ci-dessous, la chaîne formée des pierres dont les positions sont les tuples `(3, 1)`, `(2, 1)` et `(2, 2)`.

    ![](assets/23-NSIJ2AS1-3.6.svg){ .center-img }

    En supposant que le premier tuple examiné est `(3, 1)`, la liste `marquage` contiendra alors les valeurs ci-dessous.

    ```python
    [[False, False, False, False, False, False, False, False, False],
     [False, False, False, False, False, False, False, False, False],
     [False, False, False, False, False, False, False, False, False],
     [True , False, True , False, False, False, False, False, False],
     [False, True , False, False, False, False, False, False, False],
     [False, False, False, False, False, False, False, False, False],
     [False, False, False, False, False, False, False, False, False],
     [False, False, False, False, False, False, False, False, False],
     [False, False, False, False, False, False, False, False, False]]
    ```

    Ainsi, la liberté correspondant au tuple `(3, 2)` ne sera pas comptée une nouvelle fois lors de l’étude du tuple `(2, 2)` car `marquage[3][2]` vaut déjà `True`.

    La fonction `nb_liberte_chaine(go, chaine)` prend en paramètres une liste `go` représentant un goban et une liste `chaine` représentant une chaîne de pierres, et renvoie le nombre de libertés de la chaîne. Sur votre copie, écrire la séquence d’instructions qui sera exécutée dans la boucle `for i, j in libertes_pierre(go, pi, pj)`.

    ```python
    def nb_liberte_chaine(go, chaine):
        n = len(go)
        marquage = [[False for j in range(n)]
                     for i in range(n)]
        nb_libertes = 0
        for pos in chaine:
            pi = pos[0]
            pj = pos[1]
            for i, j in libertes_pierre(go, pi, pj):

                ... # plusieurs lignes

        return nb_libertes
    ```

    //// html | div.reponse
    ```python
            for i, j in libertes_pierre(go, pi, pj):
                if not marquage[i][j]:
                    marquage[i][j] = True
                    nb_libertes = nb_libertes + 1
    ```

    Une liberté n’est comptée que la première fois qu’elle est rencontrée, puis elle est marquée.
    ////

1. Lorsqu’une chaîne ne possède aucune liberté, on dit que les pierres qui la constituent sont prisonnières, et celles-ci sont retirées du goban.

    Dans l’exemple ci-dessous, la chaîne formée des trois pierres situées aux intersections repérées par les tuples `(4, 2)`, `(3, 2)` et `(3, 3)` n’ont plus de libertés&nbsp;: elles sont donc prisonnières et sont retirées du goban.

    ![](assets/23-NSIJ2AS1-3.7.svg){ .center-img }

    On souhaite écrire une fonction qui, si le nombre de libertés d’une chaîne est nul, renvoie le nombre de pierres prisonnières et supprime ces pierres du goban.

    Écrire une telle fonction `supprime_prisonniers(go, chaine)`. Elle a pour paramètres une liste `go` représentant un goban et une liste `chaine` représentant une chaîne de pierres.

    //// html | div.reponse
    ```python
    def supprime_prisonniers(go, chaine):
        if nb_liberte_chaine(go, chaine) == 0:
            for i, j in chaine:
                go[i][j] = 0
            return len(chaine)
        return 0
    ```

    Si la chaîne a encore des libertés, aucune pierre n’est prisonnière&nbsp;: la fonction renvoie 0 sans modifier le goban.
    ////

1. On souhaite maintenant écrire une fonction `cherche_chaine` qui construit, étant donnée la position `(pi, pj)` d’une pierre, la chaîne de pierres qui contient cette pierre. Pour cela, on examine récursivement les pierres voisines de même couleur et on ajoute leurs positions à une liste `chaine` initialement vide.

    Sur votre copie, recopier et compléter les lignes 48 et 49 de cette fonction.

    ```python linenums="42"
    def cherche_chaine(go, pi, pj, chaine):
        n = len(go)
        chaine.append((pi, pj))
        couleur = go[pi][pj]
        for i, j in [(pi+1, pj), (pi-1, pj),
                     (pi, pj+1), (pi, pj-1)]:
            if est_valide(i, j, n) and ... and ... :
                cherche_chaine( ... )
        return chaine
    ```

    Par exemple, pour le goban de la question précédente, l’appel `cherche_chaine(goban, 3, 1, [])` renvoie la liste `[(3, 1), (4, 1), (2, 1), (2, 2), (2, 3)]`.

    //// html | div.reponse
    On ne poursuit que vers les pierres de même couleur qui ne sont pas déjà dans la chaîne (sinon la récursion ne s’arrêterait pas)&nbsp;:

    ```python linenums="48"
            if est_valide(i, j, n) and go[i][j] == couleur and (i, j) not in chaine :
                cherche_chaine(go, i, j, chaine)
    ```

    La liste `chaine` est modifiée en place par les appels récursifs, d’où le résultat renvoyé à la ligne 50.
    ////

</div>
