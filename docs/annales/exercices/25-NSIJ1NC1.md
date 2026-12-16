---
hide:
  - navigation
---

[:lucide-arrow-left: Retour aux sujets](../index.md#sujets-2025){ .retour }

# Sujet 2025 Nouvelle-Calédonie Jour 1

/// html | div.pdf-links
[:lucide-file-down: Sujet complet](../pdfs/25-NSIJ1NC1.pdf){ download="25-NSIJ1NC1.pdf" }
[:lucide-file-down: Exercice 1](../pdfs/25-NSIJ1NC1-1.pdf){ download="25-NSIJ1NC1-1.pdf" }
[:lucide-file-down: Exercice 2](../pdfs/25-NSIJ1NC1-2.pdf){ download="25-NSIJ1NC1-2.pdf" }
[:lucide-file-down: Exercice 3](../pdfs/25-NSIJ1NC1-3.pdf){ download="25-NSIJ1NC1-3.pdf" }
///


## Exercice 1 – Graphe de routeurs

*Cet exercice porte sur les graphes, les protocoles réseaux et la programmation orientée objet.*

### Partie A

Le graphe suivant modélise un ensemble de routeurs&nbsp;; les sommets sont les routeurs, les arêtes les liaisons entre ceux-ci.

![](assets/25-NSIJ1NC1-1.1.svg){ .center-img }
/// caption
Figure 1. Schéma des routeurs et des liaisons
///

On désire parcourir ce graphe *en largeur* depuis le sommet A.

<div class="sl-steps" markdown>

1. Dire lequel de ces parcours est un parcours en largeur en justifiant&nbsp;:

    * ABCDEF&nbsp;;
    * ABCEDF&nbsp;;
    * ABCDFE.

    //// html | div.reponse
    Un parcours en largeur visite d’abord tous les sommets à distance 1 de A (B, C et E, dans un ordre quelconque), puis ceux à distance 2 (D), puis ceux à distance 3 (F).

    Seul **ABCEDF** respecte cet ordre. Dans ABCDEF et ABCDFE, le sommet D (distance 2) est visité avant E (distance 1).
    ////

</div>

Voici un résumé sommaire du fonctionnement du protocole RIP permettant à chaque routeur d’un réseau de taille modérée d’établir sa table de routage&nbsp;:

**Règle a (*règle d’initialisation*).** Chaque routeur initialise sa table en y ajoutant ses voisins directs. Ils sont accessibles en un saut, sans passer par aucun routeur intermédiaire.

**Règle b (*règle de transmission/réception*).** À intervalles de temps réguliers chaque routeur envoie sa table de routage à ses voisins.

**Règle c (*règle de mise à jour*).** Lorsqu’un routeur reçoit les informations d’un routeur voisin, trois cas peuvent survenir&nbsp;:

* une route vers un nouveau routeur lui est présentée&nbsp;: il l’ajoute à sa table de routage&nbsp;;
* une route vers un routeur déjà connu lui est présentée, plus longue en nombre de sauts que celle inscrite dans sa table&nbsp;: elle est ignorée&nbsp;;
* une route vers un routeur déjà connu lui est présentée, mais strictement plus courte en nombre de sauts que la précédente&nbsp;: l’ancienne est remplacée par celle-ci.

La réception par chaque routeur des tables de tous ses voisins et la mise à jour de sa table de routage en conséquence constitue une itération du protocole. Au bout d’un petit nombre de ces itérations, plus aucune table de routage ne varie, on dit que le processus est stabilisé.

Pour tout cet exercice, on n’envisagera pas les cas problématiques dans lesquels une liaison est coupée ou un routeur tombe en panne.

On considère des routeurs A, B, C, D, E et F connectés comme indiqué sur le graphe de la figure 1.

Voici la table de routage de A à l’initialisation du protocole RIP&nbsp;:

<div class="center-table" markdown>

| routeur | nombre de sauts | prochain routeur |
|:-:|:-:|:-:|
| B | 1 | – |
| C | 1 | – |
| E | 1 | – |

</div>
/// caption
Table de routage de A
///

<div class="sl-steps" start="2" markdown>

1. Donner la table de routage de F à l’initialisation du protocole RIP.

    //// html | div.reponse
    F n’a qu’un voisin direct, D&nbsp;:

    /// html | div.center-table

    | routeur | nombre de sauts | prochain routeur |
    |:-:|:-:|:-:|
    | D | 1 | – |

    ///
    ////

1. Donner la table de routage de A après une première itération de RIP (deux réponses sont possibles).

    //// html | div.reponse
    A reçoit les tables initiales de B, C et E. Celles de C et de E lui apprennent l’existence de D, à 1 saut d’eux, donc à 2 sauts de A&nbsp;:

    /// html | div.center-table

    | routeur | nombre de sauts | prochain routeur |
    |:-:|:-:|:-:|
    | B | 1 | – |
    | C | 1 | – |
    | E | 1 | – |
    | D | 2 | C |

    ///

    L’autre réponse possible a E comme prochain routeur pour D.
    ////

1. Donner le numéro de l’itération de RIP à partir duquel les tables des routeurs du réseau ne varient plus.

    //// html | div.reponse
    À l’itération $k$, chaque routeur découvre les routeurs situés à $k+1$ sauts. Le chemin le plus long du réseau relie B à F en 4 sauts (B-A-C-D-F)&nbsp;: B et F se découvrent mutuellement à la **3^e^ itération**. À partir de là, les tables ne varient plus (la 4^e^ itération ne modifie rien).
    ////

</div>

On suppose dans la question suivante que les routeurs E et F sont reliés.

<div class="sl-steps" start="5" markdown>

1. Donner la nouvelle table de routage de A après stabilisation de RIP (deux réponses sont possibles).

    //// html | div.reponse
    ![](assets/25-NSIJ1NC1-1.1C.svg){ .center-img }

    F est maintenant à 2 sauts de A en passant par E&nbsp;:

    /// html | div.center-table

    | routeur | nombre de sauts | prochain routeur |
    |:-:|:-:|:-:|
    | B | 1 | – |
    | C | 1 | – |
    | E | 1 | – |
    | D | 2 | C |
    | F | 2 | E |

    ///

    L’autre réponse possible a E comme prochain routeur pour D.
    ////

</div>

### Partie B

Pour simuler la situation précédente et les tables de routage, on modélise le fonctionnement d’un routeur par la classe `Routeur`. Chaque instance `r` de la classe `Routeur` possède quatre attributs.

* `nom`&nbsp;: une chaîne de caractères qui identifie le routeur.
* `voisins`&nbsp;: une liste d’objets de type `Routeur`. Il s’agit de routeurs qui sont directement connectés au routeur `r`.
* `nb_sauts`&nbsp;: un dictionnaire qui associe à chaque routeur accessible depuis `r` le nombre de sauts nécessaires pour l’atteindre depuis `r`.
* `prochain`&nbsp;: un dictionnaire qui associe à chaque routeur `r_accessible`, accessible depuis `r`, le premier routeur sur un chemin qui mène à `r_accessible`, en `n` sauts, où `n` est la valeur associée à `r_accessible` dans `nb_sauts`. S’il y a un unique saut de `r` à `r_accessible`, alors la valeur associée au routeur `r_accessible` est `None`.

Initialement, tous les routeurs sont déconnectés&nbsp;: l’attribut `voisins` est initialisé avec la liste vide, et les attributs `nb_sauts` et `prochain` avec le dictionnaire vide.

```python
class Routeur:
    def __init__(self, nom):
        self.nom = nom
        self.voisins = []
        self.nb_sauts = {}
        self.prochain = {}
```

Dans le programme principal, on crée les routeurs de la manière suivante&nbsp;:

```python
A = Routeur('A')
B = Routeur('B')
C = Routeur('C')
D = Routeur('D')
E = Routeur('E')
F = Routeur('F')
```

Ainsi que la liste des routeurs&nbsp;:

```python
liste_routeurs = [A, B, C, D, E, F]
```

Afin de pouvoir relier les routeurs entre eux, on souhaite écrire une méthode `relie`, de la classe `Routeur`, dont on donne le code incomplet ci-dessous. Cette méthode prend en argument le routeur `self` ainsi qu’un routeur `autre` et met à jour si nécessaire les attributs `voisins`, `nb_sauts` et `prochain` des routeurs `self` et `autre` afin d’indiquer la présence d’une connexion entre ces deux routeurs. Dans le cas où les routeurs sont déjà connectés, cette méthode ne fait rien.

```python linenums="1"
    def relie(self, autre):
        if autre not in self.voisins:
            self.voisins.append(...)
            self.nb_sauts[autre] = ...
            self.prochain[autre] = ...
            if self not in autre.voisins:
                autre.relie(...)
```

<div class="sl-steps" start="6" markdown>

1. Recopier et compléter le code de la méthode `relie`.

    //// html | div.reponse
    ```python linenums="1"
        def relie(self, autre):
            if autre not in self.voisins:
                self.voisins.append(autre)
                self.nb_sauts[autre] = 1
                self.prochain[autre] = None
                if self not in autre.voisins:
                    autre.relie(self)
    ```

    L’appel `autre.relie(self)` crée la liaison dans l’autre sens&nbsp;; lors de cet appel, `self` n’est plus ajouté une seconde fois puisque `autre` est déjà dans `self.voisins`.
    ////

1. Écrire la méthode `relie_liste` de la classe `Routeur` qui prend en paramètre une liste de routeurs `lst` et qui relie le routeur `self` à chacun des routeurs de la liste `lst`.

    //// html | div.reponse
    ```python
        def relie_liste(self, lst):
            for r in lst:
                self.relie(r)
    ```
    ////

</div>

Par exemple, pour relier le routeur A aux routeurs B, C et E, on exécute l’instruction&nbsp;:

```python
A.relie_liste([B, C, E])
# On n'appelle pas B.relie(A) car la liaison est déjà faite
```

<div class="sl-steps" start="8" markdown>

1. Écrire les instructions manquantes pour relier les routeurs de manière à obtenir le graphe de la figure 1.

    //// html | div.reponse
    Il reste les liaisons C-D, C-E, D-E et D-F&nbsp;:

    ```python
    C.relie_liste([D, E])
    D.relie_liste([E, F])
    ```
    ////

</div>

D’après la règle c (règle de mise à jour) du protocole RIP, lorsqu’un routeur reçoit les informations d’un routeur voisin, il doit mettre à jour sa table de routage. On donne ci-dessous le code incomplet de la méthode `met_a_jour_table` qui implémente la règle c du protocole RIP.

```python
    def met_a_jour_table(self, autre):
        for r in autre.nb_sauts:
            if r != self:
                if (r not in self.nb_sauts or
                    self.nb_sauts[r] > ...):
                    self.nb_sauts[r] = ...
                    self.prochain[r] = ...
```

<div class="sl-steps" start="9" markdown>

1. Recopier et compléter le code de la méthode `met_a_jour_table` ci-dessus.

    //// html | div.reponse
    En passant par `autre` (voisin direct), on atteint `r` en un saut de plus qu’`autre`&nbsp;:

    ```python
        def met_a_jour_table(self, autre):
            for r in autre.nb_sauts:
                if r != self:
                    if (r not in self.nb_sauts or
                        self.nb_sauts[r] > autre.nb_sauts[r] + 1):
                        self.nb_sauts[r] = autre.nb_sauts[r] + 1
                        self.prochain[r] = autre
    ```
    ////

1. Écrire la méthode `itere_rip` qui prend en paramètre le routeur `self` et met à jour sa table de routage lorsqu’il reçoit la table de routage de chacun des routeurs présents dans la liste de ses voisins.

    //// html | div.reponse
    ```python
        def itere_rip(self):
            for v in self.voisins:
                self.met_a_jour_table(v)
    ```
    ////

1. Écrire une fonction qui prend en paramètre une liste de routeurs `l_routeurs` et qui réalise une itération du protocole RIP pour tous les routeurs de `l_routeurs`.

    //// html | div.reponse
    ```python
    def iteration_rip(l_routeurs):
        for r in l_routeurs:
            r.itere_rip()
    ```
    ////

</div>

Au bout de quelques itérations, le protocole RIP converge&nbsp;: plus aucune table de routage du réseau n’est modifiée. On aimerait pouvoir itérer le protocole dans le programme principal jusqu’à ce que ce soit le cas, à l’aide d’une boucle `while`.

On suppose que la méthode `met_a_jour_table` de la classe `Routeur` a été modifiée de telle sorte qu’elle renvoie `True` dans le cas où le routeur `self` a procédé à une mise à jour de sa table de routage, et `False` sinon.

<div class="sl-steps" start="12" markdown>

1. Écrire une version modifiée du code de la méthode `itere_rip` de la classe `Routeur` de telle sorte que celle-ci renvoie `True` dans le cas où le routeur `self` a procédé à une modification de sa table de routage au cours de l’exécution de la méthode `itere_rip`, et `False` sinon.

    //// html | div.reponse
    ```python
        def itere_rip(self):
            modifie = False
            for v in self.voisins:
                if self.met_a_jour_table(v):
                    modifie = True
            return modifie
    ```

    On appelle bien `met_a_jour_table` pour **tous** les voisins (une écriture comme `modifie = modifie or self.met_a_jour_table(v)` sauterait les appels dès qu’une modification a eu lieu).
    ////

</div>

On donne ci-dessous le code du programme principal. On suppose que les instructions permettant de relier les routeurs ont été écrites à la suite et que la situation est celle décrite dans le graphe de la figure 1.

```python
A = Routeur('A')
B = Routeur('B')
C = Routeur('C')
D = Routeur('D')
E = Routeur('E')
F = Routeur('F')
liste_routeurs = [A, B, C, D, E, F]
# instructions permettant de relier les routeurs
```

<div class="sl-steps" start="13" markdown>

1. Compléter le code du programme principal afin que celui-ci mette à jour les tables de routage des routeurs présents dans la liste `liste_routeurs` jusqu’à ce qu’il ne soit plus nécessaire de faire des mises à jour des tables de routage. On ne demande pas de réécrire les instructions permettant de connecter les routeurs entre eux.

    //// html | div.reponse
    ```python
    modification = True
    while modification:
        modification = False
        for r in liste_routeurs:
            if r.itere_rip():
                modification = True
    ```
    ////

</div>


## Exercice 2 – Randonnées

*Cet exercice porte sur les bases de données et la programmation orientée objet.*

Dans cet exercice, on pourra utiliser les clauses du langage SQL pour&nbsp;:

* construire des requêtes d’interrogation à l’aide de `SELECT`, `FROM`, `WHERE` (avec les opérateurs logiques `AND`, `OR`), `JOIN ... ON`&nbsp;;
* construire des requêtes d’insertion et de mise à jour à l’aide de `UPDATE`, `INSERT`, `DELETE`&nbsp;;
* affiner les recherches à l’aide de `DISTINCT` et `ORDER BY`.

Susie décide de créer une base de données qui recense des randonnées allant d’un parking à un lac.

Elle crée trois relations représentées sur le schéma ci-dessous (figure 1).

![](assets/25-NSIJ1NC1-2.1.svg){ .center-img }
/// caption
Figure 1. Schéma des trois relations
///

Les clés primaires sont soulignées. Dans la relation `rando`&nbsp;:

* `depart` est une clé étrangère qui référence l’attribut `idP` de la relation `parking`&nbsp;;
* `arrivee` est une clé étrangère qui référence l’attribut `idL` de la relation `lac`.

L’altitude, exprimée en mètre, est un entier.

Voici un extrait des enregistrements de ces trois relations.

<div class="center-table" markdown>

| idP | commune | altitude | coord_GPS |
|:-:|:-:|:-:|:-:|
| 1 | Chamonix | 1&nbsp;026 | (45.98;6.89) |
| 2 | Argentiere | 1&nbsp;429 | (45.99;6.92) |
| 3 | Passy | 600 | (45.92;6.72) |
| 4 | Passy | 1&nbsp;181 | (45.95;6.71) |
| 5 | Nevache | 2&nbsp;022 | (45.05;6.52) |

</div>
/// caption
parking
///

<div class="center-table" markdown>

| idR | depart | arrivee |
|:-:|:-:|:-:|
| 1 | 1 | 1 |
| 2 | 2 | 1 |
| 3 | 1 | 2 |
| 4 | 3 | 3 |

</div>
/// caption
rando
///

<div class="center-table" markdown>

| idL | nom | altitude |
|:-:|:-:|:-:|
| 1 | Lac Blanc | 2&nbsp;354 |
| 2 | Lacs Noirs | 2&nbsp;564 |
| 3 | Lac Vert | 1&nbsp;266 |
| 4 | Lac Rouge | 2&nbsp;585 |

</div>
/// caption
lac
///

<div class="sl-steps" markdown>

1. Indiquer ce que renvoie la requête suivante lorsqu’on l’applique aux extraits précédents.

    ```sql
    SELECT nom
    FROM lac
    WHERE altitude <= 2000;
    ```

    //// html | div.reponse
    /// html | div.center-table

    | nom |
    |:-:|
    | Lac Vert |

    ///
    ////

1. Indiquer les noms des lacs qu’on peut atteindre depuis le parking de Chamonix d’après la base de données de Susie.

    //// html | div.reponse
    Le parking de Chamonix a l’identifiant 1. Les randonnées 1 et 3 en partent et arrivent aux lacs 1 et 2&nbsp;: **Lac Blanc** et **Lacs Noirs**.
    ////

</div>

À partir de maintenant, on travaille sur la totalité des enregistrements et non plus seulement sur les extraits précédents.

<div class="sl-steps" start="3" markdown>

1. Donner une requête permettant d’obtenir les coordonnées GPS des parkings situés dans la commune de Passy à une altitude comprise strictement entre 800 et 1&nbsp;000 mètres.

    //// html | div.reponse
    ```sql
    SELECT coord_GPS
    FROM parking
    WHERE commune = 'Passy' AND altitude > 800 AND altitude < 1000;
    ```
    ////

1. Donner une requête permettant d’obtenir les noms des lacs qu’il est possible d’atteindre depuis le parking situé à 1300 mètres d’altitude dans la commune de Cordon (on admet qu’un tel parking existe dans la base de données).

    //// html | div.reponse
    ```sql
    SELECT lac.nom
    FROM lac
    JOIN rando ON rando.arrivee = lac.idL
    JOIN parking ON rando.depart = parking.idP
    WHERE parking.commune = 'Cordon' AND parking.altitude = 1300;
    ```
    ////

</div>

Dans les questions suivantes, l’ordre des requêtes SQL est important. On considère une nouvelle randonnée qui part du parking dont l’identifiant est 3 à Passy et qui conduit au lac d’Anterne situé à 2&nbsp;059 mètres d’altitude.

Le parking est déjà dans la base de données mais par contre, ni la randonnée, ni le lac n’y figurent.

<div class="sl-steps" start="5" markdown>

1. Donner les requêtes permettant à Susie d’ajouter à sa base de données cette randonnée et ce lac (on pourra utiliser l’identifiant 42 pour le lac et l’identifiant 100 pour la randonnée).

    //// html | div.reponse
    Le lac doit exister avant la randonnée qui y fait référence (clé étrangère `arrivee`)&nbsp;:

    ```sql
    INSERT INTO lac VALUES (42, 'Lac d''Anterne', 2059);
    INSERT INTO rando VALUES (100, 3, 42);
    ```

    En SQL, l’apostrophe à l’intérieur d’une chaîne s’écrit en la doublant.
    ////

1. Susie a fait une erreur de saisie en insérant le nom du lac, elle a écrit `'Lc d Anterne'`. Donner la requête permettant de corriger cette erreur.

    //// html | div.reponse
    ```sql
    UPDATE lac
    SET nom = 'Lac d''Anterne'
    WHERE idL = 42;
    ```
    ////

1. Le parking dont l’identifiant est 28 a été transformé en un parc et n’existe plus. Donner les requêtes permettant de supprimer ce parking de la base de données.

    //// html | div.reponse
    Il faut d’abord supprimer les randonnées qui partent de ce parking, sinon la contrainte de clé étrangère empêche la suppression&nbsp;:

    ```sql
    DELETE FROM rando WHERE depart = 28;
    DELETE FROM parking WHERE idP = 28;
    ```
    ////

</div>

Susie souhaite obtenir pour chacun des parkings le nombre de randonnées qui en partent.

Elle n’a pas encore appris à le faire en SQL et décide de le faire en Python. Pour cela elle définit la classe `Rando` ci-dessous permettant de représenter chacune des randonnées. La table `rando` est alors donnée par une liste d’objets de la classe `Rando`.

```python linenums="1"
class Rando:
    def __init__(self, idR, depart, arrivee):
        self.idR = idR          # identifiant de la rando
        self.depart = depart    # identifiant du parking
        self.arrivee = arrivee  # identifiant du lac
```

<div class="sl-steps" start="8" markdown>

1. Recopier et compléter les lignes 3 et 5 de la fonction `get_parking` qui prend en paramètre une liste de randonnées et qui renvoie la liste des identifiants des différents parkings, points de départ de ces randonnées (cette liste ne devra pas avoir de doublon).

    ```python linenums="1"
    def get_parking(randos):
        parkings = []
        for ...:
            if rando.depart not in parkings:
                 ...
        return parkings
    ```

    Par exemple, `#!py get_parking([Rando(1, 1, 1), Rando(2, 2, 1), Rando(3, 1, 2)])` renvoie `[1, 2]`.

    //// html | div.reponse
    ```python linenums="3"
        for rando in randos:
            if rando.depart not in parkings:
                 parkings.append(rando.depart)
    ```
    ////

1. Recopier et compléter la ligne 4 de la fonction `get_nb_rando` qui prend en paramètres un identifiant de parking et une liste de randonnées, et qui renvoie le nombre de randonnées qui partent de ce parking.

    ```python linenums="1"
    def get_nb_rando(parking, randos):
        nb = 0
        for rando in randos:
            if ...:
                nb = nb + 1
        return nb
    ```

    Par exemple, `#!py get_nb_rando(1, [Rando(1, 1, 1), Rando(2, 2, 1), Rando(3, 1, 2)])` renvoie `2`.

    //// html | div.reponse
    ```python linenums="4"
            if rando.depart == parking:
    ```
    ////

1. Écrire une fonction `nb_rando_par_parking` qui prend en paramètre une liste de randonnées et qui renvoie un dictionnaire qui associe à chaque identifiant de parking le nombre de randonnées qui partent de ce parking.

    Par exemple, `#!py nb_rando_par_parking([Rando(1, 1, 1), Rando(2, 2, 1), Rando(3, 1, 2)])` renvoie `{1:2, 2:1}`.

    //// html | div.reponse
    En réutilisant les deux fonctions précédentes&nbsp;:

    ```python linenums="1"
    def nb_rando_par_parking(randos):
        resultat = {}
        for parking in get_parking(randos):
            resultat[parking] = get_nb_rando(parking, randos)
        return resultat
    ```

    Version en un seul parcours de la liste&nbsp;:

    ```python linenums="1"
    def nb_rando_par_parking(randos):
        resultat = {}
        for rando in randos:
            if rando.depart in resultat:
                resultat[rando.depart] = resultat[rando.depart] + 1
            else:
                resultat[rando.depart] = 1
        return resultat
    ```
    ////

</div>


## Exercice 3 – Objectif somme

*Cet exercice porte sur l’algorithmique, la représentation binaire des entiers positifs et la programmation en langage Python.*

### Partie A&nbsp;: Modélisation du problème

On s’intéresse à un jeu de calcul mental appelé **Objectif somme**. Le jeu se joue sur un plateau de 5x5 cases. Chaque case contient un chiffre non nul de 1 à 9. On dispose également de nombres cibles en ligne et en colonne. Le but est de trouver les cases du tableau à vider afin d’atteindre les cibles en ligne et en colonne&nbsp;:

* sur chaque ligne, la somme des cases restantes doit valoir la cible de cette ligne&nbsp;;
* sur chaque colonne, la somme des cases restantes doit valoir la cible de cette colonne.

De plus, il faut conserver au moins un chiffre par ligne.

Par exemple, la figure suivante représente un plateau de jeu et une solution&nbsp;:

![](assets/25-NSIJ1NC1-3.1.svg){ .center-img }
/// caption
Figure 1. Plateau de jeu (à gauche) et une solution (à droite).
///

Les lignes du plateau seront nommées de *L0* à *L4* et les colonnes de *C0* à *C4*.

Ainsi dans l’exemple de la figure 1, la ligne *L1* fait référence aux valeurs 8,6,3,5,1 du plateau et la colonne *C3* fait référence aux valeurs 3,5,2,8,8 du plateau.

Dans la suite, on suppose que les cibles sont nécessairement des entiers entre 1 et 45.

<div class="sl-steps" markdown>

1. Expliquer pourquoi on fait cette hypothèse.

    //// html | div.reponse
    Une ligne (ou une colonne) contient 5 chiffres compris entre 1 et 9. Comme on conserve au moins un chiffre, la somme restante vaut au moins 1&nbsp;; et elle vaut au plus $5 \times 9 = 45$ si on garde les cinq chiffres et qu’ils valent tous 9. Une cible en dehors de l’intervalle [1&nbsp;; 45] ne pourrait jamais être atteinte.
    ////

1. Donner la plus petite valeur de cible que la ligne `[6,4,5,8,2]` peut atteindre. Donner aussi la plus grande valeur de cible que la ligne peut atteindre.

    //// html | div.reponse
    * Plus petite cible&nbsp;: **2** (on ne garde que le plus petit chiffre).
    * Plus grande cible&nbsp;: $6 + 4 + 5 + 8 + 2 = $ **25** (on garde tout).
    ////

</div>

Dans la suite on appelle plateau une liste de 5 listes de 5 entiers. Chacune des listes de 5 entiers représente une ligne. Les entiers de ces listes sont compris entre 0 et 9, 0 représente une case vide. Pour représenter un jeu, un plateau doit être accompagné de deux listes de 5 entiers&nbsp;: la liste des cibles de lignes, la liste des cibles des colonnes.

Voici une représentation en langage Python de la figure 1&nbsp;:

```python
plateau_ex = [[7, 9, 2, 3, 2],
              [8, 6, 3, 5, 1],
              [7, 7, 3, 2, 7],
              [6, 4, 5, 8, 2],
              [8, 6, 8, 8, 4]]

ciblesLignes_ex = [13, 9, 12, 6, 4]

ciblesColonnes_ex = [15, 13, 5, 2, 9]
```

<div class="sl-steps" start="3" markdown>

1. Écrire une fonction `extraireLigne` qui prend en paramètre un `plateau` et un indice `i` (`i` compris entre 0 et 4 inclus) et renvoie la ligne *Li* du plateau. Par exemple, la valeur de retour de l’appel `extraireLigne(plateau, 0)` est `[7, 9, 2, 3, 2]`.

    //// html | div.reponse
    ```python linenums="1"
    def extraireLigne(plateau, i):
        return [plateau[i][j] for j in range(5)]
    ```

    On renvoie une copie de la ligne (`return plateau[i]` conviendrait aussi, mais renverrait la ligne elle-même et non une copie).
    ////

1. Écrire une fonction `extraireColonne` qui prend en paramètre un `plateau` et un indice `i` (compris entre 0 et 4 inclus) et renvoie la colonne *Ci* du plateau. Par exemple, la valeur de retour de l’appel `extraireColonne(plateau, 1)` est `[9, 6, 7, 4, 6]`.

    //// html | div.reponse
    ```python linenums="1"
    def extraireColonne(plateau, i):
        return [plateau[k][i] for k in range(5)]
    ```
    ////

</div>

### Partie B&nbsp;: Simplification du problème

Dans la figure 1, la solution comporte des cases vides. Ces cases correspondent aux chiffres que l’on a éliminés. En langage Python, on représentera ces cases vides par des zéros. Ainsi, pour éliminer du plateau un chiffre, il suffira de le remplacer par 0.

<div class="sl-steps" start="5" markdown>

1. Donner la représentation en langage Python du plateau de la solution proposée.

    //// html | div.reponse
    ```python
    solution = [[0, 9, 2, 0, 2],
                [8, 0, 0, 0, 1],
                [7, 0, 3, 2, 0],
                [0, 4, 0, 0, 2],
                [0, 0, 0, 0, 4]]
    ```
    ////

</div>

On se propose d’utiliser deux règles pour éliminer simplement certains chiffres du plateau.

**Règle 1**&nbsp;: on remarque que les chiffres d’une ligne ou d’une colonne donnée du plateau doivent être inférieurs ou égaux à la cible. Par exemple, pour la ligne *L4* de la figure 1, la cible est 4, on peut alors éliminer tous les chiffres 8 et 6. En appliquant la règle 1, *L4* devient alors `[0, 0, 0, 0, 4]`.

<div class="sl-steps" start="6" markdown>

1. Pour le jeu représenté à gauche sur la figure 1, donner en Python le plateau obtenu en appliquant la règle 1 à chaque ligne.

    //// html | div.reponse
    Seules les lignes *L3* (cible 6&nbsp;: on élimine le 8) et *L4* (cible 4) sont modifiées&nbsp;:

    ```python
    [[7, 9, 2, 3, 2],
     [8, 6, 3, 5, 1],
     [7, 7, 3, 2, 7],
     [6, 4, 5, 0, 2],
     [0, 0, 0, 0, 4]]
    ```
    ////

</div>

La fonction à compléter `regle1` ci-dessous est une implémentation de la règle 1. Elle prend en paramètre `plateau`, `ciblesLignes` et `ciblesColonnes` décrivant un jeu comme expliqué plus haut, et elle modifie `plateau` en appliquant la règle 1 à chaque ligne et à chaque colonne.

```python linenums="1"
def regle1(plateau, ciblesLignes, ciblesColonnes):
    for i in range(5):
        tab = extraireLigne(plateau, i)
        cible = ...
        for j in range(5):
            if tab[j] > cible:
                plateau[i][j] = 0
    for j in range(5):
        tab = extraireColonne(plateau, j)
        cible = ...
        for i in range(5):
            if tab[i] > cible:
                plateau[i][j] = 0
```

<div class="sl-steps" start="7" markdown>

1. Recopier et compléter les lignes 4 et 10 pour compléter le code de la fonction `regle1`.

    //// html | div.reponse
    ```python linenums="4"
            cible = ciblesLignes[i]
    ```

    ```python linenums="10"
            cible = ciblesColonnes[j]
    ```
    ////

</div>

**Règle 2**&nbsp;: S’il n’y a qu’un seul nombre impair dans une ligne ou une colonne dont la cible est paire, on peut éliminer ce nombre impair. Par exemple, pour la ligne *L3* de la figure 1, la cible est 6 et il n’y a qu’un nombre impair&nbsp;: 5. On peut donc éliminer ce 5.

<div class="sl-steps" start="8" markdown>

1. Écrire une fonction `unImpair` qui prend comme paramètre une liste d’entiers, et qui renvoie `True` si la liste ne contient qu’un seul entier impair et `False` sinon.

    //// html | div.reponse
    ```python linenums="1"
    def unImpair(liste):
        nb_impairs = 0
        for x in liste:
            if x % 2 == 1:
                nb_impairs = nb_impairs + 1
        return nb_impairs == 1
    ```
    ////

</div>

La fonction à compléter `regle2` ci-dessous est une implémentation de la règle 2. Elle prend en paramètre `plateau`, `ciblesLignes` et `ciblesColonnes` décrivant un jeu comme expliqué plus haut, et elle modifie `plateau` en appliquant la règle 2 à chaque ligne et à chaque colonne.

<div class="sl-steps" start="9" markdown>

1. Recopier et compléter les lignes 4, 5, 11 et 12 pour compléter le code de la fonction `regle2` ci-dessous qui prend comme paramètre un plateau, une `ciblesLignes` et une `ciblesColonnes` et qui applique la règle 2.

    ```python linenums="1"
    def regle2(plateau, ciblesLignes, ciblesColonnes):
        for i in range(5):
            ligne = extraireLigne(plateau, i)
            ...
            if ...:
                for j in range(5):
                    if plateau[i][j] % 2 == 1:
                        plateau[i][j] = 0
        for j in range(5):
            colonne = extraireColonne(plateau, j)
            ...
            if ...:
                for i in range(5):
                    if plateau[i][j] % 2 == 1:
                        plateau[i][j] = 0
    ```

    //// html | div.reponse
    ```python linenums="4"
            cible = ciblesLignes[i]
            if cible % 2 == 0 and unImpair(ligne):
    ```

    ```python linenums="11"
            cible = ciblesColonnes[j]
            if cible % 2 == 0 and unImpair(colonne):
    ```

    En effet, une somme paire contient forcément un nombre pair de termes impairs&nbsp;: si un seul chiffre est impair, il ne peut pas être conservé.
    ////

</div>

Ces règles permettent de simplifier le jeu mais pas de le résoudre dans tous les cas. Il est nécessaire d’utiliser d’autres méthodes.

### Partie C&nbsp;: Problème sur une ligne et représentation binaire

Pour aider à la résolution du jeu Objectif somme, on cherche dans cette partie à résoudre le problème sur une ligne seulement. Il s’agit de trouver les nombres d’une liste de 5 entiers dont la somme est égale à un nombre cible.

Par exemple, une solution pour la liste `[6, 4, 5, 8, 2]` avec la cible 6 est de conserver le chiffre 6 uniquement. Une autre solution est de conserver le 4 et le 2.

On représente la première solution (conserver le 6) par la liste `[1, 0, 0, 0, 0]`. Cela signifie que la solution choisie est uniquement le premier élément de la liste. La liste `[1, 0, 0, 0, 0]` est appelée un *masque solution* du problème. Le masque solution correspondant à la solution avec le 4 et le 2, est alors `[0, 1, 0, 0, 1]`.

<div class="sl-steps" start="10" markdown>

1. Expliquer pourquoi `[1, 1, 0, 0, 1]` est un masque solution pour la liste `[1, 2, 3, 5, 2]` et la cible 5. Donner tous les autres masques solutions.

    //// html | div.reponse
    Ce masque conserve le 1, le premier 2 et le dernier 2&nbsp;: $1 + 2 + 2 = 5$, qui est bien la cible.

    Les autres masques solutions sont&nbsp;:

    * `[0, 0, 0, 1, 0]`&nbsp;: 5&nbsp;;
    * `[0, 1, 1, 0, 0]`&nbsp;: $2 + 3 = 5$&nbsp;;
    * `[0, 0, 1, 0, 1]`&nbsp;: $3 + 2 = 5$.
    ////

1. Écrire une fonction `somme` qui prend comme paramètres une liste de 5 entiers et un masque (une liste de taille 5 de 0 et de 1) et qui renvoie la somme des chiffres du tableau correspondant au masque. Par exemple, `#!py somme([1, 5, 3, 4, 8], [0, 1, 1, 0, 1])` doit renvoyer $5 + 3 + 8 = 16$.

    //// html | div.reponse
    ```python linenums="1"
    def somme(liste, masque):
        total = 0
        for i in range(5):
            total = total + liste[i] * masque[i]
        return total
    ```
    ////

</div>

On peut remarquer que les masques solutions correspondent à des nombres en écriture binaire. Par exemple, le masque `[0, 1, 0, 0, 1]` correspond à l’entier 9 car $0 \times 16 + 1 \times 8 + 0 \times 4 + 0 \times 2 + 1 \times 1 = 9$. Ainsi, on représente les masques possibles par des nombres en écriture binaire sur 5 bits.

<div class="sl-steps" start="12" markdown>

1. Donner la représentation binaire sur 5 bits de l’entier 26 sous la forme d’une liste de taille 5.

    //// html | div.reponse
    $26 = 16 + 8 + 2$&nbsp;: `[1, 1, 0, 1, 0]`.
    ////

1. Expliquer pourquoi on ne représente que les entiers compris entre 0 et 31 sur 5 bits.

    //// html | div.reponse
    Avec 5 bits, il y a $2^5 = 32$ combinaisons possibles. Le plus petit entier représentable est `00000` = 0 et le plus grand `11111` = $16 + 8 + 4 + 2 + 1 = 31$. Ces 32 entiers correspondent exactement aux 32 masques possibles.
    ////

1. Écrire une fonction `dec2bin` qui prend comme paramètre un entier compris entre 0 et 31 et qui renvoie sa représentation binaire sous la forme d’une liste de 5 bits. Par exemple la valeur de retour de l’appel `dec2bin(9)` est `[0, 1, 0, 0, 1]`.

    //// html | div.reponse
    Par divisions successives par 2, les restes donnent les bits de droite à gauche&nbsp;:

    ```python linenums="1"
    def dec2bin(n):
        bits = [0, 0, 0, 0, 0]
        for k in range(4, -1, -1):
            bits[k] = n % 2
            n = n // 2
        return bits
    ```
    ////

</div>

Pour résoudre le problème, on se propose de générer tous les masques possibles avec la fonction `dec2bin` et de tester si ce sont des masques solutions. On stockera alors tous ces masques solutions dans une liste. On pourra utiliser la méthode `append` appliquée à une liste. Cette méthode permet d’ajouter un élément en fin de liste. Par exemple, à l’issue du code suivant, la liste `solutions` est `[1, 2]`&nbsp;:

```python
solutions = [] # liste vide
solutions.append(1)
solutions.append(2)
```

<div class="sl-steps" start="15" markdown>

1. Écrire une fonction `masques_solutions` qui prend comme paramètres une liste de taille 5 entiers et une cible, et qui renvoie la liste de tous les masques solutions correspondant.

    //// html | div.reponse
    ```python linenums="1"
    def masques_solutions(liste, cible):
        solutions = []
        for n in range(32):
            masque = dec2bin(n)
            if somme(liste, masque) == cible:
                solutions.append(masque)
        return solutions
    ```
    ////

</div>

### Partie D&nbsp;: Retour au jeu «&nbsp;Objectif Somme&nbsp;»

Finalement, on vérifie qu’un plateau proposé comme solution respecte bien les contraintes sur les lignes et les colonnes.

<div class="sl-steps" start="16" markdown>

1. Écrire une fonction `teste_solution` qui prend comme paramètres un plateau, la liste des cibles des lignes, la liste des cibles des colonnes, et qui retourne `True` si les valeurs des cases restantes du plateau vérifient bien les cibles (sur chaque ligne et sur chaque colonne), et `False` sinon.

    //// html | div.reponse
    Les cases vides valent 0 et ne modifient donc pas les sommes&nbsp;:

    ```python linenums="1"
    def teste_solution(plateau, ciblesLignes, ciblesColonnes):
        for i in range(5):
            if sum(extraireLigne(plateau, i)) != ciblesLignes[i]:
                return False
        for j in range(5):
            if sum(extraireColonne(plateau, j)) != ciblesColonnes[j]:
                return False
        return True
    ```

    Comme les cibles valent au moins 1, une ligne qui vérifie sa cible contient forcément au moins un chiffre&nbsp;: la contrainte «&nbsp;au moins un chiffre par ligne&nbsp;» est automatiquement respectée.
    ////

</div>
