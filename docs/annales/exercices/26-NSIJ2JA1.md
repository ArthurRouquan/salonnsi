---
hide:
  - navigation
---

[:lucide-arrow-left: Retour aux sujets](../index.md#sujets-2026){ .retour }

# Sujet 2026 Asie Jour 2

/// html | div.pdf-links
[:lucide-file-down: Sujet complet](../pdfs/26-NSIJ2JA1.pdf){ download="26-NSIJ2JA1.pdf" }
[:lucide-file-down: Exercice 1](../pdfs/26-NSIJ2JA1-1.pdf){ download="26-NSIJ2JA1-1.pdf" }
[:lucide-file-down: Exercice 2](../pdfs/26-NSIJ2JA1-2.pdf){ download="26-NSIJ2JA1-2.pdf" }
[:lucide-file-down: Exercice 3](../pdfs/26-NSIJ2JA1-3.pdf){ download="26-NSIJ2JA1-3.pdf" }
///


## Exercice 1 – Taquin 3×3 et pile de coups

*Cet exercice porte sur la programmation orientée objet et les structures linéaires.*

Le taquin est un casse-tête qui se joue avec une grille de 9 cases&nbsp;: une case vide et 8 cases numérotées de 1 à 8.

Le jeu démarre en position gagnante représentée comme sur la figure 1.

![](assets/26-NSIJ2JA1-1.1.svg){ .center-img }
/// caption
Figure 1. Position gagnante d’une grille.
///

Les cases situées directement à gauche ou à droite ou en dessous ou au-dessus de la case vide peuvent permuter avec elle. Afin de jouer au jeu du taquin, on mélange la grille et l’objectif est de retrouver la position gagnante. On donne ci-dessous un exemple de grille mélangée.

![](assets/26-NSIJ2JA1-1.2.svg){ .center-img }
/// caption
Figure 2. Exemple d’une grille mélangée.
///

Par exemple, à partir de la situation de la figure 2, seules les cases numérotées 5, 1 ou 7 peuvent permuter leur position avec celle de la case vide.

On représente la grille d’un taquin à l’aide d’un tableau (type `list` en Python) dont les éléments sont les numéros des cases de la grille de gauche à droite et de haut en bas, la case vide portant le numéro 0. Le tableau ci-dessous contient les numéros de cases de la grille de la figure 2&nbsp;:

```python
tab = [5, 3, 8, 0, 1, 2, 7, 6, 4]
```

<div class="sl-steps" markdown>

1. Donner l’indice de l’élément de `tab` correspondant à la case portant le numéro 2 de la grille.

    //// html | div.reponse
    L’indice **5** (`tab[5]` vaut 2).
    ////

2. Dessiner la grille du taquin représentée par `tab` après l’exécution des instructions ci-dessous&nbsp;:

    ```python linenums="1"
    tab[3] = tab[4]
    tab[4] = 0
    ```

    //// html | div.reponse
    La case 1 glisse vers la gauche, à la place de la case vide&nbsp;: `tab` vaut `#!py [5, 3, 8, 1, 0, 2, 7, 6, 4]`.

    ![](assets/26-NSIJ2JA1-1.2C.svg){ .center-img }
    ////

3. Écrire une expression booléenne qui est évaluée à `#!py True` si le taquin représenté par le tableau `tab` est en position gagnante et `#!py False` sinon.

    //// html | div.reponse
    ```python
    tab == [0, 1, 2, 3, 4, 5, 6, 7, 8]
    ```
    ////

</div>

On souhaite utiliser une classe `Taquin` pour modéliser le jeu du taquin. On initialise cette classe de la façon suivante&nbsp;:

```python linenums="1"
class Taquin :
    def __init__(self):
        self.tab = [0, 1, 2, 3, 4, 5, 6, 7, 8]
```

<div class="sl-steps" start="4" markdown>

4. Écrire la méthode `est_gagnant` de la classe `Taquin` qui renvoie `#!py True` si l’instance de `Taquin` est en position gagnante et `#!py False` sinon.

    //// html | div.reponse
    ```python
    def est_gagnant(self):
        return self.tab == [0, 1, 2, 3, 4, 5, 6, 7, 8]
    ```
    ////

</div>

Voici le code partiel de la méthode `indice` qui renvoie l’indice de l’élément de l’attribut `tab` qui a pour valeur `numero`&nbsp;:

```python linenums="1"
def indice(self, numero):
    assert type(numero) == int, 'numero doit être entier'
    ... , 'numero de case non valide'
    i = 0
    while ... :
        i = i + 1
    return i
```

<div class="sl-steps" start="5" markdown>

5. Recopier et compléter les lignes 3 et 5 de la méthode `indice`.

    //// html | div.reponse
    ```python linenums="3"
        assert 0 <= numero <= 8, 'numero de case non valide'
        i = 0
        while self.tab[i] != numero:
    ```

    L’assertion garantit que `numero` est bien dans le tableau, donc que la boucle s’arrête.
    ////

</div>

On admet que la classe `Taquin` dispose d’une méthode `est_possible` qui prend en paramètre un entier `numero`, compris entre 1 et 8 inclus, et qui renvoie `#!py True` s’il est possible de déplacer la case portant ce numéro et `#!py False` sinon.

<div class="sl-steps" start="6" markdown>

6. Recopier et compléter les lignes 2 à 6 de la méthode `jouer` ci-après qui, s’il est possible de déplacer le numéro passé en paramètre, intervertit la case portant ce numéro et la case vide.

    ```python linenums="1"
    def jouer(self, numero):
        if ... :
            i = self.indice(numero)
            j = self.indice(0)
            ... = numero
            ... = ...
    ```

    //// html | div.reponse
    ```python linenums="1"
    def jouer(self, numero):
        if self.est_possible(numero):
            i = self.indice(numero)
            j = self.indice(0)
            self.tab[j] = numero
            self.tab[i] = 0
    ```
    ////

</div>

On admet que la classe `Taquin` possède une méthode `coups_possibles` qui renvoie un tableau dont les éléments sont les numéros des cases déplaçables. Si `t` est une instance de la classe `Taquin` qui correspond à celui de la figure 2, `t.coups_possibles()` renverra `#!py [5, 1, 7]`.

On importe le module `random` et on rappelle que, si `tab` est du type `list`, l’instruction `random.choice(tab)` renvoie au hasard un élément de `tab`.

Pour mélanger `n` fois le taquin, on choisit au hasard successivement `n` fois un numéro parmi les coups possibles. On décide de ne pas jouer deux fois de suite le même numéro.

<div class="sl-steps" start="7" markdown>

7. Recopier et compléter les lignes 4, 5, 6 et 9 de la méthode `melanger` donnée ci-dessous.

    ```python linenums="1"
    def melanger(self, n):
        precedent = None
        i = 0
        while ... :
            possibilites = ...
            choix = ...
            if choix != precedent :
                self.jouer(choix)
                precedent = ...
                i = i + 1
    ```

    //// html | div.reponse
    ```python linenums="1"
    def melanger(self, n):
        precedent = None
        i = 0
        while i < n:
            possibilites = self.coups_possibles()
            choix = random.choice(possibilites)
            if choix != precedent :
                self.jouer(choix)
                precedent = choix
                i = i + 1
    ```

    Rejouer le coup précédent annulerait simplement le dernier déplacement.
    ////

</div>

On souhaite ajouter à l’implémentation du jeu de taquin un mode résolution automatique lors duquel le jeu jouera une série de numéros afin de revenir en position gagnante. On procède ainsi&nbsp;:

* au départ, la grille est en position gagnante, on initialise une pile vide et l’instance de la classe `Taquin` n’est pas en mode résolution automatique&nbsp;;
* si l’instance n’est pas en mode résolution automatique, on empile les coups joués pour mélanger la grille ainsi que les coups joués par un joueur&nbsp;;
* si l’instance est en mode résolution automatique, tant que le taquin n’est pas gagnant, on dépile la pile et on joue le coup associé.

Par exemple, à partir d’une grille en position gagnante, on considère que les numéros 1, 4, et 5 ont été joués dans cet ordre pour mélanger la grille. Ensuite le joueur a joué le numéro 2 puis a passé le jeu en mode résolution automatique.

<div class="sl-steps" start="8" markdown>

8. Donner, pour la grille issue de l’exemple ci-dessus, les numéros des cases joués dans l’ordre lors de la résolution automatique en précisant à chaque étape l’état de la pile.

    //// html | div.reponse
    Avant la résolution, la pile contient (du bas vers le sommet) 1, 4, 5, 2. Rejouer un numéro annule son déplacement&nbsp;: on rejoue les coups dans l’ordre inverse.

    /// html | div.center-table
    | Coup joué | Pile après le coup (bas → sommet) |
    |:---:|:---:|
    | 2 | 1, 4, 5 |
    | 5 | 1, 4 |
    | 4 | 1 |
    | 1 | vide |
    ///

    La grille est alors en position gagnante.
    ////

</div>

On dispose d’une classe `Pile` dont les méthodes sont `est_vide`, `empiler` et `depiler`. La méthode `est_vide` renvoie `#!py True` si la pile est vide et `#!py False` sinon. La méthode `empiler` prend en paramètre une valeur et l’empile dans la pile. La méthode `depiler` dépile une valeur de la pile si elle n’est pas vide et la renvoie.

On modifie l’initialisation de la classe `Taquin` de la façon suivante&nbsp;:

```python linenums="1"
class Taquin :
    def __init__(self):
        self.tab = [0, 1, 2, 3, 4, 5, 6, 7, 8]
        self.pile = Pile()
        self.mode_resolution = False
```

On ajoute à la fin du code de la méthode `jouer` les deux lignes ci-dessous afin d’empiler les coups à chaque appel de cette méthode si l’instance du jeu n’est pas en mode résolution automatique&nbsp;:

```python linenums="7"
            if not self.mode_resolution :
                self.pile.empiler(numero)
```

Lorsque le joueur souhaite avoir la résolution automatique, il appelle la méthode `resoudre` qui&nbsp;:

* passe en mode résolution automatique en donnant la valeur `#!py True` à l’attribut `mode_resolution`&nbsp;;
* à chaque étape de la résolution automatique, affiche le coup joué.

<div class="sl-steps" start="9" markdown>

9. Écrire le code de la méthode `resoudre`.

    //// html | div.reponse
    ```python
    def resoudre(self):
        self.mode_resolution = True
        while not self.est_gagnant():
            numero = self.pile.depiler()
            self.jouer(numero)
            print(numero)
    ```
    ////

10. Expliquer pourquoi l’oubli du passage en mode résolution automatique dans la méthode `resoudre` entraînerait sa non-terminaison.

    //// html | div.reponse
    Hors mode résolution, `jouer` **empile** le coup joué. On dépilerait le sommet, on le jouerait, et il serait aussitôt rempilé&nbsp;: la pile ne diminuerait jamais. On rejouerait indéfiniment le même numéro, la case faisant des allers-retours, et la grille ne reviendrait jamais en position gagnante.
    ////

</div>

Jouer deux fois de suite le même numéro est inutile. Pour éviter de stocker dans la pile deux tels coups, on souhaite modifier la méthode `jouer`.

Si l’instance du jeu taquin n’est pas en mode résolution automatique alors&nbsp;:

* si la pile du taquin n’est pas vide alors&nbsp;:
    * on récupère le numéro au sommet de la pile&nbsp;;
    * si ce numéro et celui qu’on vient de jouer sont différents alors on les empile tous les deux dans le bon ordre, sinon on ne fait rien&nbsp;;
* sinon, on empile le numéro qu’on vient de jouer.

<div class="sl-steps" start="11" markdown>

11. Proposer une modification de la méthode `jouer` à partir de la ligne 8 afin de prendre en compte cette optimisation.

    //// html | div.reponse
    ```python linenums="7"
            if not self.mode_resolution :
                if not self.pile.est_vide():
                    sommet = self.pile.depiler()
                    if sommet != numero:
                        self.pile.empiler(sommet)
                        self.pile.empiler(numero)
                else:
                    self.pile.empiler(numero)
    ```

    Si le numéro joué est égal au sommet, les deux coups s’annulent&nbsp;: on ne rempile ni l’un ni l’autre.
    ////

</div>

## Exercice 2 – Jeu de société et ordre des lettres

*Cet exercice porte sur les bases de données et les graphes.*

### Partie A

Dans cette partie, on pourra utiliser les clauses du langage SQL pour&nbsp;:

* construire des requêtes d’interrogation à l’aide de `#!sql SELECT`, `#!sql FROM`, `#!sql WHERE` (avec les opérateurs logiques `#!sql AND` et `#!sql OR`), `#!sql JOIN ... ON`&nbsp;;
* construire des requêtes d’insertion et de mise à jour à l’aide de `#!sql UPDATE`, `#!sql INSERT` et `#!sql DELETE`&nbsp;;
* affiner les recherches à l’aide de `#!sql DISTINCT` et `#!sql ORDER BY`.

On considère une base de données permettant d’enregistrer des informations concernant un jeu de société. Les joueurs s’inscrivent à l’aide d’un pseudonyme et peuvent participer à plusieurs parties. Plusieurs joueurs peuvent participer à une partie de ce jeu, ils peuvent alors gagner des points grâce à cette partie.

Cette base de données est composée des deux tables suivantes&nbsp;:

* `#!sql personne`&nbsp;:
    * `id_pers`, l’identifiant de la personne&nbsp;;
    * `pseudo_pers`, le pseudonyme de la personne, c’est-à-dire un nom choisi par la personne qui s’inscrit&nbsp;;
    * `date_pers`, la date d’inscription de la personne, au format texte `'AAAA-MM-JJ'` c’est-à-dire en spécifiant d’abord l’année puis le mois et enfin le jour.
* `#!sql participation`&nbsp;:
    * `id_partie`, l’identifiant d’une partie d’un jeu&nbsp;;
    * `id_pers`, l’identifiant d’une des personnes qui a joué cette partie&nbsp;;
    * `nb_point`, le nombre de points gagnés par cette personne à cette partie.

<div class="sl-steps" markdown>

1. Donner la table dans laquelle l’attribut `id_pers` est une clé étrangère.

    //// html | div.reponse
    Dans la table `#!sql participation`&nbsp;: `id_pers` y référence la clé primaire `id_pers` de la table `#!sql personne`.
    ////

2. Justifier que la clé primaire de la table `#!sql participation` ne peut pas être `id_partie`.

    //// html | div.reponse
    Plusieurs personnes peuvent participer à la même partie&nbsp;: une même valeur de `id_partie` apparaît alors sur plusieurs lignes. Or une clé primaire doit être unique. On peut prendre le couple `(id_partie, id_pers)`.
    ////

3. Donner une requête permettant d’ajouter une personne dont le pseudonyme est `theorie` et dont la date d’inscription est le 14 décembre 2022. On prendra l’identifiant 42 pour cette personne.

    //// html | div.reponse
    ```sql
    INSERT INTO personne
    VALUES (42, 'theorie', '2022-12-14');
    ```
    ////

4. Donner une requête permettant d’obtenir tous les identifiants des parties jouées par la personne dont le pseudonyme est `test` (on admettra qu’une seule personne possède ce pseudonyme).

    //// html | div.reponse
    ```sql
    SELECT participation.id_partie
    FROM participation
    JOIN personne ON personne.id_pers = participation.id_pers
    WHERE personne.pseudo_pers = 'test';
    ```
    ////

5. Donner les requêtes permettant de supprimer la personne dont l’identifiant est 8 de la base de données.

    //// html | div.reponse
    On supprime d’abord ses participations, qui la référencent, puis la personne&nbsp;:

    ```sql
    DELETE FROM participation WHERE id_pers = 8;
    DELETE FROM personne WHERE id_pers = 8;
    ```
    ////

</div>

### Partie B

On s’intéresse au jeu suivant.

On considère un alphabet composé uniquement des voyelles a, e, i, o, u, y. Dans toute la suite, les mots considérés seront composés uniquement de ces 6 voyelles.

Le jeu mélange en secret ces 6 voyelles pour obtenir un nouvel ordre alphabétique comme `ouyeai`. Ensuite, le jeu propose au joueur une liste de couples de mots distincts tels que le premier mot du couple est classé, suivant le nouvel ordre alphabétique, avant le deuxième mot. L’objectif du jeu est de proposer un ordre sur les 6 voyelles qui soit compatible avec ce classement.

On rappelle que, dans l’ordre lexicographique, la comparaison de deux mots s’effectue lettre par lettre, en commençant par la première, puis la suivante, etc. jusqu’à obtenir une différence. C’est la première lettre qui diffère qui donne l’ordre des deux mots.

Par exemple, si l’ordre alphabétique des lettres est `ouyeai`, alors&nbsp;:

* le mot `ouu` est classé avant le mot `aei` car `o` est avant `a` dans `ouyeai`&nbsp;;
* le mot `ouy` est classé avant le mot `oue` car les deux premières lettres sont identiques et `y` est avant `e`&nbsp;;
* le mot `ou` est classé avant le mot `oue` car `ou` est un préfixe du mot `oue`.

<div class="sl-steps" start="6" markdown>

6. Recopier et compléter les lignes 3 et 4 du code de la fonction `indice` qui prend en paramètres deux chaînes de caractères&nbsp;: `lettre` qui est une des 6 voyelles et `ordre` qui est un mélange des 6 voyelles, et qui renvoie l’indice où se trouve `lettre` dans `ordre`.

    ```python linenums="1"
    def indice(lettre, ordre):
        for i in range(len(ordre)):
            if ...:
                return ...
    ```

    //// html | div.reponse
    ```python linenums="3"
            if ordre[i] == lettre:
                return i
    ```
    ////

7. Recopier et compléter les lignes 7, 9 et 11 du code de la fonction `comparer` qui prend en paramètres deux chaînes de caractères `mot1` et `mot2` représentant deux mots distincts ainsi qu’une chaîne de caractères `ordre` représentant un ordre alphabétique composé des 6 voyelles. La fonction renvoie `#!py True` si `mot1` est classé avant `mot2` selon l’ordre `ordre` et `#!py False` sinon.

    ```python linenums="1"
    def comparer(mot1, mot2, ordre):
        i = 0
        while i < len(mot1) and i < len(mot2):
            i1 = indice(mot1[i], ordre)
            i2 = indice(mot2[i], ordre)
            if i1 < i2:
                return ...
            elif i1 > i2:
                return ...
            i += 1
        return ...
    ```

    //// html | div.reponse
    ```python linenums="7"
                return True
            elif i1 > i2:
                return False
            i += 1
        return len(mot1) < len(mot2)
    ```

    Si la boucle se termine, l’un des mots est préfixe de l’autre&nbsp;: le plus court est classé en premier.
    ////

</div>

On s’intéresse maintenant à une stratégie pour atteindre l’objectif du jeu. Lorsque le joueur récupère la liste des couples de mots, il en déduit que certaines lettres sont placées avant d’autres. Par exemple, avec le couple de mots (`oou`, `ooai`), il peut déduire que la lettre `u` est placée avant la lettre `a`.

Ensuite, il construit un graphe orienté de la manière suivante&nbsp;: les sommets sont les 6 voyelles et à chaque fois qu’il déduit qu’une lettre (par exemple `e`) est avant une autre lettre (par exemple `a`), il va ajouter un arc partant de `e` vers `a` (s’il n’existait pas déjà).

Par exemple, on suppose que le jeu fournit la liste `mots_exemple`&nbsp;:

```python
mots_exemple = [("oou", "ooai"), ("yee", "ieo"),
("ye", "aaaa"), ("a", "ieo"), ("euee", "eyy"),
("ao", "au"), ("e", "a")]
```

Le joueur en déduit alors que `u` est avant `a`, `y` est avant `i`, `y` est avant `a`, `a` est avant `i`, `u` est avant `y`, `o` est avant `u` et que `e` est avant `a`. Il construit alors le graphe orienté de la figure 1.

![](assets/26-NSIJ2JA1-2.1.svg){ .center-img }
/// caption
Figure 1. Graphe de l’exemple.
///

<div class="sl-steps" start="8" markdown>

8. Écrire le code de la fonction `premiere_diff` qui prend en paramètres deux chaînes de caractères `mot1` et `mot2` représentant deux mots distincts et qui renvoie le premier indice où les deux lettres sont différentes. Si l’un des deux mots est un préfixe de l’autre, la fonction renvoie la taille du préfixe.

    ```pycon
    >>> premiere_diff("oou", "ooai")
    2
    >>> premiere_diff("aio", "aioiee")
    3
    ```

    //// html | div.reponse
    ```python
    def premiere_diff(mot1, mot2):
        i = 0
        while i < len(mot1) and i < len(mot2) and mot1[i] == mot2[i]:
            i += 1
        return i
    ```
    ////

</div>

La fonction `dico_adj`, dont le code est donné ci-dessous, prend en paramètre une liste `mots` représentant une liste des couples de mots distincts donnés par le jeu et renvoie un dictionnaire `adj` représentant les listes d’adjacence du graphe.

```python linenums="1"
def dico_adj(mots):
    adj = {}
    for (mot1, mot2) in mots:
        ident = premiere_diff(mot1, mot2)
        if ident < len(mot1) and ident < len(mot2):
            petite = mot1[ident]
            grande = mot2[ident]
            if petite not in adj:
                adj[petite] = [grande]
            else:
                adj[petite].append(grande)
    return adj
```

<div class="sl-steps" start="9" markdown>

9. Donner le dictionnaire obtenu après l’appel `dico_adj(mots_exemple)` où `mots_exemple` est la liste définie précédemment dans l’énoncé.

    //// html | div.reponse
    Les couples sont traités dans l’ordre de la liste&nbsp;:

    ```python
    {'u': ['a', 'y'], 'y': ['i', 'a'], 'a': ['i'], 'o': ['u'], 'e': ['a']}
    ```

    Les lettres sans successeur (`i`) n’apparaissent pas comme clés.
    ////

</div>

La fonction `parcours` réalise un parcours du graphe. Ses paramètres d’entrée sont&nbsp;:

* un dictionnaire `adj` représentant les listes d’adjacence d’un graphe&nbsp;;
* une chaîne de caractères `s` représentant un sommet du graphe&nbsp;;
* une liste `deja_vus` contenant les sommets du graphe qui ont déjà été ajoutés aux sommets à traiter&nbsp;;
* une liste `tri` qui sera vide lors du premier appel puis qui va s’agrandir d’une lettre à chaque appel récursif.

```python linenums="1"
def parcours(adj, s, deja_vus, tri):
    if s in adj:
        for v in adj[s]:
            if v not in deja_vus:
                deja_vus.append(v)
                parcours(adj, v, deja_vus, tri)
    tri.append(s)
```

<div class="sl-steps" start="10" markdown>

10. Indiquer de quel type de parcours il s’agit.

    //// html | div.reponse
    C’est un **parcours en profondeur** (récursif). Un sommet n’est ajouté à `tri` qu’une fois tous ses successeurs traités (ordre postfixe)&nbsp;: inverser `tri` donne un **tri topologique** du graphe.
    ////

11. Écrire une fonction `trier` qui prend en paramètre une liste `mots` représentant la liste des couples de mots et qui renvoie un ordre des 6 voyelles compatible avec le classement des mots donnés dans la liste. Pour cela, on suivra l’algorithme suivant&nbsp;:

    * récupérer le dictionnaire des listes d’adjacence du graphe&nbsp;;
    * initialiser une liste vide appelée `tri`&nbsp;;
    * initialiser une liste vide appelée `deja_vus`&nbsp;;
    * pour chaque voyelle qui n’est pas dans `deja_vus`, l’ajouter à `deja_vus` et lancer le parcours depuis ce sommet&nbsp;;
    * lorsque toutes les lettres ont été parcourues, inverser les éléments de la liste `tri` et la renvoyer.

    On pourra utiliser `liste.reverse()`. La méthode `reverse` ne renvoie rien mais modifie `liste` en inversant ses éléments.

    //// html | div.reponse
    ```python
    def trier(mots):
        adj = dico_adj(mots)
        tri = []
        deja_vus = []
        for voyelle in "aeiouy":
            if voyelle not in deja_vus:
                deja_vus.append(voyelle)
                parcours(adj, voyelle, deja_vus, tri)
        tri.reverse()
        return tri
    ```

    Avec `mots_exemple`, on obtient `#!py ['o', 'u', 'y', 'e', 'a', 'i']`, c’est-à-dire l’ordre `ouyeai`.
    ////

</div>

## Exercice 3 – Robots communicants

*Cet exercice porte sur la programmation Python et le routage RIP.*

On étudie dans cet exercice des robots qui peuvent se déplacer et communiquer entre eux.

### Partie A&nbsp;: gestion des déplacements du robot

Chaque robot peut se déplacer en avant et tourner de 90 degrés à droite ou à gauche. Il reçoit ses instructions sous la forme d’une chaîne de caractères contenant des lettres et éventuellement des entiers et des parenthèses. S’il lit un `'A'`, le robot avance d’une distance correspondant à «&nbsp;un pas&nbsp;» (valeur fixée dans les réglages du robot). Il tourne à droite s’il lit un `'D'` et à gauche s’il lit un `'G'`.

Insérer un entier dans la chaîne permet de répéter une action ou une suite d’actions écrites entre parenthèses.

`'12A'` est équivalent à `'AAAAAAAAAAAA'`, `'3(AD)'` est équivalent à `'ADADAD'`.

La figure 1 représente le parcours du robot lorsqu’il reçoit la chaîne `'3ADA'`.

![](assets/26-NSIJ2JA1-3.1.svg){ .center-img }
/// caption
Figure 1. Exemple de parcours.
///

<div class="sl-steps" markdown>

1. Représenter le parcours effectué par le robot s’il reçoit la chaîne `'4(AG)'`.

    //// html | div.reponse
    `'4(AG)'` équivaut à `'AGAGAGAG'`&nbsp;: le robot avance d’un pas puis tourne à gauche, quatre fois. Il parcourt un carré dans le sens inverse des aiguilles d’une montre et revient à son point de départ, dans sa direction initiale.

    ![](assets/26-NSIJ2JA1-3.1C.svg){ .center-img }
    ////

</div>

Les premières fonctions exécutées vérifient que la chaîne transmise au robot ne comporte pas d’erreurs, en particulier que&nbsp;:

* tous les caractères de la chaîne sont des caractères inclus dans `'0123456789ADG()'`&nbsp;;
* on n’a pas d’entier en fin de chaîne, ni d’entier juste avant une parenthèse fermante&nbsp;;
* le parenthésage est correct (chaque parenthèse ouverte doit être refermée, dans le bon ordre).

Dans toute cette partie, l’opérateur `in` teste la présence ou l’absence d’un élément dans une chaîne de caractères. On peut également le combiner avec l’opérateur `not`.

```pycon
>>> 'a' in 'bateau'
True
>>> 'y' in 'bateau'
False
>>> 'a' not in 'bateau'
False
>>> 'y' not in 'bateau'
True
```

<div class="sl-steps" start="2" markdown>

2. Recopier et compléter la ligne 4 du code de la fonction `caracteres_valides` qui prend en paramètre une chaîne de caractères et renvoie un booléen indiquant si tous les caractères de la chaîne sont valides.

    ```python linenums="1"
    def caracteres_valides(chaine):
        valides = '0123456789ADG()'
        intrus = [c for c in chaine if c not in valides]
        ... # Vrai si la liste est vide, faux sinon
    ```

    //// html | div.reponse
    ```python linenums="4"
        return len(intrus) == 0
    ```
    ////

3. Recopier et compléter les lignes 4, 8 et 9 du code de la fonction `entiers_valides` qui prend en paramètre une chaîne de caractères et renvoie un booléen indiquant si tous les entiers sont bien placés dans la chaîne.

    ```python linenums="1"
    def entiers_valides(chaine):
        chiffres = '0123456789'
        if chaine[len(chaine)-1] in chiffres:
            ...
        for indice in range(1,len(chaine)):
            if chaine[indice] == ')':
                if chaine[indice - 1] in chiffres:
                    ...
        ...
    ```

    //// html | div.reponse
    ```python linenums="1"
    def entiers_valides(chaine):
        chiffres = '0123456789'
        if chaine[len(chaine)-1] in chiffres:
            return False
        for indice in range(1,len(chaine)):
            if chaine[indice] == ')':
                if chaine[indice - 1] in chiffres:
                    return False
        return True
    ```
    ////

</div>

Pour déterminer si le parenthésage est correct, on propose l’algorithme suivant&nbsp;:

* on initialise une variable `parenthese` à la valeur 0&nbsp;;
* on parcourt les caractères de `chaine`, et pour chaque caractère lu&nbsp;:
    * si le caractère lu est `'('`, on augmente `parenthese` de 1&nbsp;;
    * si le caractère lu est `')'`, on diminue `parenthese` de 1&nbsp;;
    * si `parenthese` est strictement négatif alors la fonction renvoie `#!py False`&nbsp;;
* si le parcours s’achève, la fonction renvoie `#!py True` si `parenthese` vaut 0 et `#!py False` sinon.

<div class="sl-steps" start="4" markdown>

4. Écrire le code de la fonction `parenthesage_correct` qui prend en paramètre une chaîne de caractères et qui renvoie un booléen indiquant si le parenthésage de la chaîne de caractères est correct en utilisant l’algorithme décrit ci-dessus.

    //// html | div.reponse
    ```python
    def parenthesage_correct(chaine):
        parenthese = 0
        for caractere in chaine:
            if caractere == '(':
                parenthese = parenthese + 1
            elif caractere == ')':
                parenthese = parenthese - 1
            if parenthese < 0:
                return False
        return parenthese == 0
    ```
    ////

</div>

La fonction `lire_nombre` prend en paramètres une chaîne de caractères `chaine` et un indice `indice` et renvoie la valeur du nombre dont l’écriture commence à `indice` ainsi que l’indice de son dernier chiffre.

```python linenums="1"
def lire_nombre(chaine, indice):
    chiffres = "0123456789"
    nombre = ''
    while chaine[indice] in chiffres:
        nombre = nombre + chaine[indice]
        indice = indice + 1
    return (int(nombre), indice-1)
```

Exemple&nbsp;:

```pycon
>>> lire_nombre('AD179AGA', 2)
(179, 4)
```

<div class="sl-steps" start="5" markdown>

5. Lors de cet appel, la boucle `while` réalise trois itérations. Donner les valeurs des variables `nombre` et `indice` à la fin de chacune de ces itérations.

    //// html | div.reponse
    /// html | div.center-table
    | Fin de l’itération | `nombre` | `indice` |
    |:---:|:---:|:---:|
    | 1 | `'1'` | 3 |
    | 2 | `'17'` | 4 |
    | 3 | `'179'` | 5 |
    ///

    `chaine[5]` vaut `'A'`&nbsp;: la boucle s’arrête et la fonction renvoie `(179, 4)`.
    ////

</div>

La fonction `lire_bloc` prend en paramètres une chaîne de caractères et l’indice d’une parenthèse ouvrante. Elle renvoie le contenu du bloc délimité par cette parenthèse et la parenthèse fermante associée ainsi que l’indice de cette parenthèse fermante.

```pycon
>>> lire_bloc('2(AD)A', 1)
('AD', 4)
>>> lire_bloc('2(AD)3(2AGA)', 6)
('2AGA', 11)
>>> lire_bloc('2(3(AD)G)2A', 1)
('3(AD)G', 8)
```

<div class="sl-steps" start="6" markdown>

6. Recopier et compléter les lignes 7, 8 et 9 de la fonction `lire_bloc` donnée ci-dessous.

    ```python linenums="1"
    def lire_bloc(chaine, indice):
        indice = indice + 1
        caractere = chaine[indice]
        bloc = ""
        compteur = 1
        while compteur > 0:
            bloc = ...
            indice = ...
            caractere = ...
            if caractere == '(':
                compteur = compteur + 1
            if caractere == ')':
                compteur = compteur - 1
        return (bloc, indice)
    ```

    //// html | div.reponse
    ```python linenums="7"
            bloc = bloc + caractere
            indice = indice + 1
            caractere = chaine[indice]
    ```

    `compteur` compte les parenthèses ouvertes non refermées&nbsp;: la boucle s’arrête sur la parenthèse fermante associée, qui n’est pas ajoutée au bloc.
    ////

</div>

On suppose que la fonction `execute_mouvement` est déjà implémentée. Cette fonction prend en paramètre un caractère (`A`, `D` ou `G`) et exécute l’action du robot correspondante.

La fonction récursive `lire_parcours` permet de déplacer le robot suivant la chaîne de caractères donnée en paramètre. On donne ci-dessous le code incomplet de cette fonction.

```python linenums="1"
def lire_parcours(chaine):
    chiffres = "0123456789"
    indice = 0
    nombre = 1
    while indice < len(chaine):
        car_lu = chaine[indice]
        if car_lu in 'AGD':       # commande simple
            for k in range(nombre):
                execute_mouvement(car_lu)
            nombre = 1
        elif car_lu in chiffres: # répétition
            t = ...
            nombre = t[0]
            indice = t[1]
        elif car_lu == '(':       # début d'un bloc
            t = ...
            bloc = t[0]
            indice = t[1]
            for k in range(nombre):
                ...
            nombre = 1
        indice = indice + 1
```

<div class="sl-steps" start="7" markdown>

7. Recopier et compléter les lignes 12, 16 et 20 du code de la fonction `lire_parcours`.

    //// html | div.reponse
    ```python linenums="12"
                t = lire_nombre(chaine, indice)
    ```

    ```python linenums="16"
                t = lire_bloc(chaine, indice)
    ```

    ```python linenums="20"
                    lire_parcours(bloc)
    ```

    Le bloc entre parenthèses est lui-même une chaîne d’instructions&nbsp;: on l’exécute par un appel récursif, autant de fois que demandé.
    ////

</div>

### Partie B&nbsp;: communication et routage

On considère un réseau de robots. Chaque robot peut communiquer par radio avec les robots qui se trouvent à proximité.

Si deux robots sont assez proches l’un de l’autre, ils peuvent communiquer directement. Lorsque deux robots sont trop éloignés l’un de l’autre, le message est relayé de robot en robot jusqu’à son destinataire.

On représente un réseau de robots par un graphe dont les arêtes symbolisent la possibilité de communiquer entre deux robots.

Exemple&nbsp;: dans la configuration ci-dessous, si le robot numéro 4 veut envoyer un message au robot 12, il devra le transmettre au robot 46 qui le transmettra alors au robot 12.

![](assets/26-NSIJ2JA1-3.2.svg){ .center-img }
/// caption
Figure 2. Un réseau constitué de quatre robots.
///

Le routage des messages est effectué à l’aide du protocole RIP qui minimise la distance calculée en nombre de sauts réalisés entre deux routeurs. Chaque robot joue le rôle d’un routeur&nbsp;: il maintient une table de routage dans laquelle figurent les informations permettant de joindre les autres robots connus.

Une table de routage contient trois colonnes&nbsp;:

* la colonne «&nbsp;destination&nbsp;» donne l’identifiant du robot à atteindre&nbsp;;
* la colonne «&nbsp;prochain robot&nbsp;» donne l’identifiant du prochain robot sur le chemin vers la destination&nbsp;;
* la colonne «&nbsp;distance&nbsp;» indique le nombre total de transmissions à effectuer pour joindre la destination.

Exemple&nbsp;: le réseau suivant est constitué par les robots 46, 4, 57, 91, 22 disposés comme dans le graphe ci-dessous.

![](assets/26-NSIJ2JA1-3.3.svg){ .center-img }
/// caption
Figure 3. Réseau constitué par les cinq robots.
///

La table de routage du robot 91 est&nbsp;:

<div class="center-table" markdown>
| destination | prochain robot | distance |
|:---:|:---:|:---:|
| 4 | 4 | 1 |
| 46 | 22 | 3 |
| 22 | 22 | 1 |
| 57 | 22 | 2 |
</div>

On suppose maintenant qu’à la suite d’un déplacement du robot 4, une liaison directe avec le robot 46 est possible&nbsp;:

![](assets/26-NSIJ2JA1-3.4.svg){ .center-img }
/// caption
Figure 4. Le même réseau après mouvement du robot 4.
///

<div class="sl-steps" start="8" markdown>

8. Indiquer les modifications apportées à la table de routage du robot 91.

    //// html | div.reponse
    Seule la ligne du robot 46 change&nbsp;: en passant par 4, il n’est plus qu’à 2 sauts (91 → 4 → 46) au lieu de 3.

    /// html | div.center-table
    | destination | prochain robot | distance |
    |:---:|:---:|:---:|
    | 4 | 4 | 1 |
    | 46 | **4** | **2** |
    | 22 | 22 | 1 |
    | 57 | 22 | 2 |
    ///

    Pour 57, la route par 4 et 46 coûterait 3&nbsp;: on garde la route par 22.
    ////

</div>

Un nouveau robot, portant l’identifiant 87, rejoint le réseau en contactant le robot numéro 91. Il lui envoie sa table de routage&nbsp;:

<div class="center-table" markdown>
| destination | prochain robot | distance |
|:---:|:---:|:---:|
| 91 | 91 | 1 |
| 63 | 63 | 1 |
| 36 | 63 | 2 |
</div>
/// caption
Table de routage du robot 87
///

<div class="sl-steps" start="9" markdown>

9. Décrire les nouvelles modifications à apporter à la table de routage du robot 91.

    //// html | div.reponse
    Le robot 91 ajoute trois lignes, toutes avec 87 comme prochain robot (la distance annoncée par 87 augmentée de 1)&nbsp;; la ligne de 87 vers 91 lui-même est ignorée&nbsp;:

    /// html | div.center-table
    | destination | prochain robot | distance |
    |:---:|:---:|:---:|
    | 87 | 87 | 1 |
    | 63 | 87 | 2 |
    | 36 | 87 | 3 |
    ///
    ////

</div>

### Partie C&nbsp;: programmation du routage

Afin de gérer la communication entre les robots du réseau, on implémente la classe `Module_comm` et chaque robot possède une instance de cette classe.

```python linenums="1"
class Module_comm:
    def __init__(self, id_robot):
        self.identifiant = id_robot
        self.table_routage = {}
```

Chaque clé du dictionnaire `table_routage` est l’identifiant d’un robot du réseau. La valeur associée est un dictionnaire donnant le premier robot sur le chemin vers ce robot ainsi que le nombre total de transmissions, c’est-à-dire le nombre de sauts à effectuer.

La table de routage du robot 91 de la figure 3 est implémentée comme suit&nbsp;:

```python linenums="1"
{
      4 : { "prochain": 4, "distance": 1},
      46 : { "prochain": 22, "distance": 3},
      22 : { "prochain": 22, "distance": 1},
      57 : { "prochain": 22, "distance": 2},
}
```

La méthode `ajouter_voisin` prend en paramètre l’identifiant d’un robot avec lequel il peut directement communiquer puis crée une entrée dans le dictionnaire `table_routage`.

<div class="sl-steps" start="10" markdown>

10. Écrire le code de la méthode `ajouter_voisin`.

    //// html | div.reponse
    ```python
    def ajouter_voisin(self, id_voisin):
        self.table_routage[id_voisin] = {"prochain": id_voisin, "distance": 1}
    ```
    ////

</div>

La méthode `nombre_sauts` prend en paramètre l’identifiant d’un robot et renvoie le nombre de sauts nécessaires pour communiquer avec ce robot. Pour cette implémentation, on fixe le nombre de sauts maximum à 15.

Si l’identifiant reçu par `nombre_sauts` ne figure pas dans la table de routage, la fonction renvoie la valeur 16.

On rappelle que les opérateurs `in` et `not in` permettent de savoir si un objet figure dans les clés d’un dictionnaire Python.

```pycon
>>> D = {4 : { "prochain": 31, "distance": 2},
         46 : { "prochain": 22, "distance": 3} }
>>> 4 in D
True
>>> 5 not in D
True
```

<div class="sl-steps" start="11" markdown>

11. Recopier et compléter la ligne 5 du code de la méthode `nombre_sauts`&nbsp;:

    ```python linenums="1"
    def nombre_sauts(self, identifiant):
        if identifiant not in self.table_routage:
            return 16
        else:
            return ...
    ```

    //// html | div.reponse
    ```python linenums="5"
            return self.table_routage[identifiant]["distance"]
    ```
    ////

12. Écrire le code de la méthode `voisins` qui renvoie la liste de tous les robots avec lesquels il peut directement communiquer.

    //// html | div.reponse
    Les voisins directs sont les robots à distance 1&nbsp;:

    ```python
    def voisins(self):
        resultat = []
        for robot in self.table_routage:
            if self.table_routage[robot]["distance"] == 1:
                resultat.append(robot)
        return resultat
    ```
    ////

</div>

Afin de ne pas communiquer d’informations inutiles, on souhaite communiquer à un robot voisin l’extrait de la table de routage qui contient uniquement les lignes pour lesquelles ce robot voisin n’est lui-même pas le prochain robot sur la route.

La méthode `communiquer_extrait_table` prend en paramètre l’identifiant d’un robot voisin et communique cet extrait de la table de routage. L’extrait de table renvoyé est de type dictionnaire et il possède la même structure que la table de routage complète.

<div class="sl-steps" start="13" markdown>

13. Écrire le code de la méthode `communiquer_extrait_table`.

    //// html | div.reponse
    ```python
    def communiquer_extrait_table(self, id_voisin):
        extrait = {}
        for robot in self.table_routage:
            if self.table_routage[robot]["prochain"] != id_voisin:
                extrait[robot] = self.table_routage[robot]
        return extrait
    ```
    ////

</div>
