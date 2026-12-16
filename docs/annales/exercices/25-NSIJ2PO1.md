---
hide:
  - navigation
---

[:lucide-arrow-left: Retour aux sujets](../index.md#sujets-2025){ .retour }

# Sujet 2025 Polynésie Jour 2

/// html | div.pdf-links
[:lucide-file-down: Sujet complet](../pdfs/25-NSIJ2PO1.pdf){ download="25-NSIJ2PO1.pdf" }
[:lucide-file-down: Exercice 1](../pdfs/25-NSIJ2PO1-1.pdf){ download="25-NSIJ2PO1-1.pdf" }
[:lucide-file-down: Exercice 2](../pdfs/25-NSIJ2PO1-2.pdf){ download="25-NSIJ2PO1-2.pdf" }
[:lucide-file-down: Exercice 3](../pdfs/25-NSIJ2PO1-3.pdf){ download="25-NSIJ2PO1-3.pdf" }
///


## Exercice 1 – Jeu «&nbsp;6 qui prend&nbsp;»

*Cet exercice porte sur la programmation orientée objet, l’algorithmique et la programmation en Python.*

Marc souhaite coder le jeu de cartes «&nbsp;6 qui prend&nbsp;» afin d’y jouer contre l’ordinateur ou en ligne avec ses amis. Il va réaliser le code en Python en utilisant la programmation orientée objet, sans se préoccuper de l’interface graphique.

Ce jeu est composé de 104 cartes numérotées de 1 à 104. Chacune possède une ou plusieurs «&nbsp;têtes de bœuf&nbsp;» (notée TdB) qui représentent des points de pénalité. Le but est d’avoir le moins de «&nbsp;têtes de bœuf&nbsp;» possible à la fin de la partie.

### Partie A&nbsp;: La classe `Carte`

On commence par créer la classe `Carte` pour modéliser les 104 cartes.

Le constructeur de cette classe prend en paramètre une valeur (de type `int`) comprise entre 1 et 104 et l’affecte à l’attribut `valeur` (de type `int`).

On ajoute l’attribut `TdB` (de type `int`) qui contient le nombre de «&nbsp;têtes de bœuf&nbsp;» qui sera calculé à l’aide de la méthode de classe `calcul_TdB` (définie à la question suivante) qui n’a pas de paramètre.

<div class="sl-steps" markdown>

1. Écrire le code du constructeur de la classe `Carte`.

    //// html | div.reponse
    ```python
    class Carte:
        def __init__(self, valeur):
            self.valeur = valeur
            self.TdB = self.calcul_TdB()
    ```

    L’attribut `valeur` doit être affecté **avant** l’appel à `calcul_TdB`, qui l’utilise.
    ////

</div>

Chaque carte possède une ou plusieurs «&nbsp;têtes de bœuf&nbsp;». Ce nombre est déterminé de la façon suivante&nbsp;:

* si la valeur de la carte est divisible par 11 alors la carte reçoit 5 «&nbsp;têtes de bœuf&nbsp;»&nbsp;;
* si la valeur de la carte se termine par 0 alors la carte reçoit 3 «&nbsp;têtes de bœuf&nbsp;»&nbsp;;
* si la valeur de la carte se termine par 5 alors la carte reçoit 2 «&nbsp;têtes de bœuf&nbsp;»&nbsp;;
* si la valeur de la carte ne remplit aucune de ces conditions alors elle ne reçoit qu’1 «&nbsp;tête de bœuf&nbsp;».

Attention, ces règles se cumulent.

Par exemple, 55 est divisible par 11 et se termine par 5 donc la carte 55 comporte 7 «&nbsp;têtes de bœuf&nbsp;».

<div class="sl-steps" start="2" markdown>

1. Écrire le code de la méthode `calcul_TdB` de la classe `Carte` afin de calculer le nombre de «&nbsp;têtes de bœuf&nbsp;» pour une carte donnée.

    //// html | div.reponse
    Le dernier chiffre d’un entier est son reste dans la division par 10&nbsp;:

    ```python
        def calcul_TdB(self):
            total = 0
            if self.valeur % 11 == 0:
                total = total + 5
            if self.valeur % 10 == 0:
                total = total + 3
            if self.valeur % 10 == 5:
                total = total + 2
            if total == 0:
                total = 1
            return total
    ```

    On utilise des `if` successifs (et non des `elif`) puisque les règles se cumulent. Malgré l’expression «&nbsp;méthode de classe&nbsp;» employée par l’énoncé, il s’agit d’une méthode d’instance ordinaire, qui ne prend que `self`.
    ////

</div>

On veut ajouter à la classe `Carte` une méthode `est_superieure_a` qui prend en paramètre une carte `autre` (de type `Carte`) et qui renvoie `True` si la valeur de la carte considérée est strictement supérieure à la valeur de la carte `autre`.

<div class="sl-steps" start="3" markdown>

1. Écrire le code de cette méthode.

    //// html | div.reponse
    ```python
        def est_superieure_a(self, autre):
            return self.valeur > autre.valeur
    ```
    ////

</div>

La classe `Carte` possède également la méthode `difference` qui prend en paramètre une carte `autre` (de type `Carte`) et qui renvoie la valeur absolue de la différence entre les valeurs des deux cartes considérées.

### Partie B&nbsp;: La classe `Paquet`

Maintenant que les cartes sont modélisées, on crée une classe `Paquet` pour gérer les différents paquets de cartes durant ce jeu.

Le constructeur de la classe `Paquet` prend en paramètre une liste (de type `list`) contenant des cartes (de type `Carte`) que l’on affecte à l’attribut `contenu`.

On ajoute deux méthodes à cette classe `Paquet`&nbsp;:

* la méthode `afficher` permet d’afficher la valeur de toutes les cartes du paquet,
* la méthode `ajouter_carte` prend en paramètre une carte (de type `Carte`) et l’ajoute au contenu du paquet considéré.

<div class="sl-steps" start="4" markdown>

1. Compléter le code suivant en recopiant les lignes 6, 7 et 10 sur votre copie&nbsp;:

    ```python linenums="1"
    class Paquet:
        def __init__(self, L):
            self.contenu = L

        def afficher(self):
            ...
            ...

        def ajouter_carte(self, carte):
            ...
    ```

    //// html | div.reponse
    ```python linenums="5" hl_lines="2 3 6"
        def afficher(self):
            for carte in self.contenu:
                print(carte.valeur)

        def ajouter_carte(self, carte):
            self.contenu.append(carte)
    ```
    ////

1. Écrire le code de la méthode `nombre_TdB` de la classe `Paquet` qui renvoie le nombre total de «&nbsp;têtes de bœuf&nbsp;» contenus sur les cartes de ce paquet.

    //// html | div.reponse
    ```python
        def nombre_TdB(self):
            total = 0
            for carte in self.contenu:
                total = total + carte.TdB
            return total
    ```
    ////

</div>

La classe `Paquet` contient aussi une méthode `distribuer` qui prend en paramètre un entier naturel `nbr` correspondant au nombre de joueurs (au maximum 10) à servir et qui renvoie la liste contenant les `nbr` paquets.

Cette liste est initialisée avec `nbr` instances de classe `Paquet` dont le contenu est vide.

Chaque joueur reçoit 10 cartes. La première carte du paquet est donnée au premier joueur, la deuxième au deuxième joueur et ainsi de suite.

Ainsi chacun des `nbr` paquets contiendra 10 cartes prises du paquet sur lequel on appelle la méthode (donc enlevées de ce paquet initial).

<div class="sl-steps" start="6" markdown>

1. Écrire le code de la méthode `distribuer` de la classe `Paquet`.

    //// html | div.reponse
    On fait 10 tours de table&nbsp;; à chaque tour, chaque joueur reçoit la première carte restante, que l’on retire du paquet avec `pop(0)`.

    ```python
        def distribuer(self, nbr):
            paquets = [Paquet([]) for _ in range(nbr)]
            for _ in range(10):
                for j in range(nbr):
                    carte = self.contenu.pop(0)
                    paquets[j].ajouter_carte(carte)
            return paquets
    ```

    Il faut écrire `Paquet([])` dans la compréhension, et non `[Paquet([])] * nbr`, qui créerait `nbr` références vers **un même** paquet.
    ////

</div>

La classe `Paquet` possède également les méthodes suivantes&nbsp;:

* la méthode `prendre_carte` n’a pas de paramètre et renvoie la carte choisie par l’utilisateur dont il saisit la valeur lors de l’appel de cette méthode (on demande une valeur tant que celle-ci n’est pas valable, ainsi la carte est obligatoirement une carte du paquet). Cette carte est supprimée du paquet&nbsp;;
* la méthode `trier` n’a pas de paramètre et permet de trier les cartes du paquet dans l’ordre croissant de leur valeur.

### Partie C&nbsp;: La classe `Joueur` et modélisation du plateau de jeu → classe `Plateau`

Il reste à gérer les joueurs&nbsp;: leur nom, leur paquet de cartes, etc. C’est le rôle de la classe `Joueur`.

Le constructeur de la classe `Joueur` prend en paramètres&nbsp;:

* le nom du joueur (de type `str`) que l’on affecte à l’attribut `nom`&nbsp;;
* un paquet de cartes (de type `Paquet`) que l’on affecte à l’attribut `main`.

On ajoute également les attributs `cartes_ramassees` qui est initialisé avec un paquet de cartes vide et `penalite` initialisé à 0.

```python linenums="1"
class Joueur():
    def __init__(self, nom, main):
        self.nom = nom
        self.main = main
        self.cartes_ramassees = Paquet([])
        self.penalite = 0
```

<div class="sl-steps" start="7" markdown>

1. Écrire une commande Python permettant d’instancier le joueur nommé `Joueur 1` ayant pour paquet de cartes `L[0]` et qui affecte l’objet créé à la variable `J1`.

    //// html | div.reponse
    ```python
    J1 = Joueur('Joueur 1', L[0])
    ```
    ////

</div>

La classe `Joueur` possède également la méthode `ramasser_paquet` qui prend en paramètre un paquet (de type `Paquet`), l’ajoute à l’attribut `cartes_ramassees`, et met à jour l’attribut `penalite` en lui ajoutant le nombre total de «&nbsp;têtes de bœuf&nbsp;» contenus dans le paquet ramassé.

Maintenant que les trois classes sont prêtes, on initialise le jeu pour deux joueurs dans le programme principal.

<div class="sl-steps" start="8" markdown>

1. Compléter le script ci-dessous en recopiant les lignes 3, 7 et 9 sur votre copie&nbsp;:

    ```python linenums="1"
    from random import *
    # créer les 104 cartes du jeu initial grâce à une liste par compréhension
    jeu = [... for i in range (..., ...)]
    # mélanger cette liste de cartes
    shuffle(jeu)
    # instancier le paquet de cartes avec cette liste de cartes
    jeu_initial = ...
    # distribuer 10 cartes aux deux joueurs que l'on intancie en les nommant `J1` et `Ordi`.
    distri = ...
    Ordi = Joueur("Ordi", distri[0])
    J1 = Joueur("J1", distri[1])
    ```

    //// html | div.reponse
    ```python linenums="3"
    jeu = [Carte(i) for i in range(1, 105)]
    ```

    ```python linenums="7"
    jeu_initial = Paquet(jeu)
    ```

    ```python linenums="9"
    distri = jeu_initial.distribuer(2)
    ```
    ////

</div>

## Exercice 2 – Champignons

*Cet exercice porte sur la programmation Python, la programmation orientée objet, les bases de données relationnelles et les requêtes SQL.*

Cet exercice est composé de deux parties indépendantes.

### Partie A

Dans cette partie, nous allons utiliser une base de données sur les champignons. Le tableau ci-dessous nous donne un extrait du résultat obtenu, après avoir effectué la requête suivante&nbsp;:

```sql
SELECT * FROM champignon;
```

<div class="center-table" markdown>

| id | nom                    | id_ordre | lamelle | couleur | chapeau_min | chapeau_max | pied_min | pied_max |
|:--:|:-----------------------|:--------:|:-------:|:-------:|:-----------:|:-----------:|:--------:|:--------:|
| 1  | champignon de Paris    | 1        | oui     | blanc   | 4           | 10          | 2        | 5        |
| 2  | champignon noir        | 2        | non     | noir    | 2           | 10          | 0        | 0        |
| 3  | coprin chevelu         | 1        | oui     | blanc   | 5           | 20          | 10       | 40       |
| 4  | bolet à pied rouge     | 3        | non     | jaune   | 7           | 19          | 5        | 15       |
| 5  | amanite des Césars     | 4        | oui     | orange  | 8           | 20          | 8        | 15       |

</div>
/// caption
table champignon (extrait)
///

Les attributs `nom`, `lamelle` et `couleur` sont des chaines de caractères. La taille du chapeau et la longueur du pied des champignons sont des nombres exprimés en centimètres.

<div class="sl-steps" markdown>

1. Mathilde vient de trouver un champignon avec des lamelles et de couleur orange. Écrire la requête qu’elle doit écrire pour avoir la liste des noms des champignons possibles pour sa trouvaille.

    //// html | div.reponse
    ```sql
    SELECT nom
    FROM champignon
    WHERE lamelle = 'oui' AND couleur = 'orange';
    ```

    Sur l’extrait&nbsp;: amanite des Césars.
    ////

1. Par ailleurs, Romain a trouvé un champignon sans pied et un chapeau de 15 cm. Écrire la requête qu’il doit écrire pour avoir la liste des noms des champignons possibles pour son spécimen.

    //// html | div.reponse
    Un champignon sans pied a une longueur de pied nulle (`pied_min` et `pied_max` valent 0), et 15 doit être compris entre `chapeau_min` et `chapeau_max`&nbsp;:

    ```sql
    SELECT nom
    FROM champignon
    WHERE pied_min = 0 AND pied_max = 0
      AND chapeau_min <= 15 AND chapeau_max >= 15;
    ```

    Sur l’extrait, la requête ne renvoie rien&nbsp;: le seul champignon sans pied, le champignon noir, a un chapeau d’au plus 10 cm.
    ////

</div>

Les champignons sont classés selon différents ordres selon la table `ordre` suivante où l’on trouve également la classe à laquelle appartient chaque ordre. Voici le contenu de la table `ordre`.

<div class="center-table" markdown>

| id | nom             | classe                |
|:--:|:----------------|:----------------------|
| 1  | agaricales      | agaricomycètes        |
| 2  | trémellales     | phragmabasidiomycètes |
| 3  | bolétales       | agaricomycètes        |
| 4  | amanitales      | agaricomycètes        |
| 5  | cantharellales  | agaricomycètes        |
| 6  | polyporales     | basidiomycètes        |
| 7  | clavariales     | homobasidiomycètes    |
| 8  | tricholomatales | agaricomycètes        |

</div>
/// caption
table ordre
///

<div class="sl-steps" start="3" markdown>

1. Donner la clé étrangère de la table `champignon` faisant référence à la clé primaire `id` de la table `ordre`.

    //// html | div.reponse
    C’est l’attribut `id_ordre`.
    ////

1. Écrire la requête permettant d’obtenir la liste des noms des champignons appartenant à la classe des agaricomycètes.

    //// html | div.reponse
    ```sql
    SELECT champignon.nom
    FROM champignon
    JOIN ordre ON champignon.id_ordre = ordre.id
    WHERE ordre.classe = 'agaricomycètes';
    ```
    ////

</div>

Le champignon nommé amanite solitaire est un champignon blanc qui appartient à l’ordre des amanitales. Il possède des lamelles. Son chapeau mesure entre 6 et 20 cm et son pied entre 4 et 10 cm.

<div class="sl-steps" start="5" markdown>

1. Écrire une requête permettant d’ajouter ce champignon avec l’id 56 dans la table `champignon`.

    //// html | div.reponse
    L’ordre des amanitales a l’identifiant 4&nbsp;:

    ```sql
    INSERT INTO champignon
    VALUES (56, 'amanite solitaire', 4, 'oui', 'blanc', 6, 20, 4, 10);
    ```
    ////

</div>

On décide d’ajouter les différentes toxicités des champignons en ajoutant un attribut `id_toxicite` dans la relation `champignon` et une table `toxicite`. Voici le contenu de la table `toxicite`&nbsp;:

<div class="center-table" markdown>

| id_tox | type         | effets                                        |
|:------:|:-------------|:----------------------------------------------|
| 1      | très toxique | Entrainant la mort                            |
| 2      | toxique      | Entrainant des problèmes digestifs ou nerveux |
| 3      | à rejeter    | Champignons suspects ou ayant un mauvais gout |
| 4      | comestible   | Champignons pouvant être consommés            |

</div>
/// caption
table toxicite
///

<div class="sl-steps" start="6" markdown>

1. Écrire le schéma relationnel de la base de données contenant ces trois tables en soulignant les clés primaires et en faisant précéder les clés étrangères du caractère #.

    //// html | div.reponse
    * champignon(<u>id</u>, nom, #id_ordre, lamelle, couleur, chapeau_min, chapeau_max, pied_min, pied_max, #id_toxicite)
    * ordre(<u>id</u>, nom, classe)
    * toxicite(<u>id_tox</u>, type, effets)

    `champignon.id_ordre` référence `ordre.id` et `champignon.id_toxicite` référence `toxicite.id_tox`.
    ////

</div>

Une erreur s’est glissée dans cette table&nbsp;: le champignon de nom amanite citrine est très toxique car son ingestion peut entrainer la mort.

<div class="sl-steps" start="7" markdown>

1. Écrire la requête permettant de corriger cette erreur dans la table `champignon`.

    //// html | div.reponse
    ```sql
    UPDATE champignon
    SET id_toxicite = 1
    WHERE nom = 'amanite citrine';
    ```
    ////

1. Écrire une requête permettant d’obtenir les noms des champignons de l’ordre des amanitales de toxicité très toxique.

    //// html | div.reponse
    ```sql
    SELECT champignon.nom
    FROM champignon
    JOIN ordre ON champignon.id_ordre = ordre.id
    JOIN toxicite ON champignon.id_toxicite = toxicite.id_tox
    WHERE ordre.nom = 'amanitales' AND toxicite.type = 'très toxique';
    ```
    ////

</div>

### Partie B

Quentin fait quelques recherches afin de trouver les recettes possibles avec des champignons selon les saisons. Il trouve notamment les informations suivantes pour le lactaire délicieux&nbsp;:

Lactaire délicieux&nbsp;:

* localisation&nbsp;: sous les pins
* saison&nbsp;: été
* recette&nbsp;: lactaires grillés à l’huile d’olive
* cuisson&nbsp;: 12 minutes à feu moyen

Pour chaque champignon, il souhaite stocker les informations dans un objet de la classe `Champignon` définie ci-dessous&nbsp;:

```python linenums="1"
class Champignon():
    def __init__(self, nom, lieu, saison, recette, cuisson):
        self.nom = nom
        self.localisation = lieu
        self.saison = saison
        self.recette = recette
        self.cuisson = cuisson
```

Donc l’instruction permettant d’instancier l’objet `champignon1` du champignon lactaire délicieux est la suivante&nbsp;:

```python
champignon1 = Champignon('Lactaire délicieux', 'Sous les pins', 'été', 'Lactaires grillés à l\'huile d\'olive', '12 minutes à feu moyen')
```

Quentin décide de stocker l’ensemble des instances de classe `Champignon` dans une variable `liste_champi` de type `list`.

<div class="sl-steps" start="9" markdown>

1. Recopier et compléter le programme ci-dessous permettant d’afficher le(s) nom(s) des champignons que l’on trouve lors de la saison été.

    ```python
    for e in liste_champi:
        if ...... == 'été':
            print(...)
    ```

    //// html | div.reponse
    ```python
    for e in liste_champi:
        if e.saison == 'été':
            print(e.nom)
    ```
    ////

</div>

La plaque de cuisson de Quentin est défectueuse. Il ne peut cuire des aliments qu’à feu moyen. Il écrit donc rapidement le programme suivant afin de savoir s’il peut cuire ses champignons à feu moyen.

```python linenums="1"
for c in liste_champi:
    if c.nom == 'Lactaire délicieux':
        return c.cuisson == 'feu moyen'
```

Ce programme renvoie `False`, alors que le lactaire délicieux se cuisine bien à feu moyen.

<div class="sl-steps" start="10" markdown>

1. Expliquer pourquoi il n’obtient pas le résultat attendu alors que Quentin n’a fait aucune erreur dans sa liste de champignons.

    //// html | div.reponse
    L’attribut `cuisson` du lactaire délicieux vaut `'12 minutes à feu moyen'`. L’opérateur `==` compare les deux chaînes **en entier**, caractère par caractère&nbsp;: `'12 minutes à feu moyen'` n’est pas égale à `'feu moyen'`, même si elle la contient. La comparaison vaut donc `False`.

    (Remarque&nbsp;: tel quel, ce code devrait être placé dans une fonction, car `return` n’est pas autorisé en dehors d’une fonction.)
    ////

</div>

Malgré ce problème, Quentin ne souhaite pas modifier son travail et téléphone à son ami Iris qui lui fournit une fonction `recherche_textuelle` qui prend en paramètre deux chaines de caractères `texte` et `mot` et qui retourne `True` si `mot` est un mot appartenant à `texte` et `False` sinon.

```pycon
>>> recherche_textuelle('dans une forêt', 'forêt')
True
>>> recherche_textuelle('près de la mer', 'mare')
False
```

<div class="sl-steps" start="11" markdown>

1. Corriger le programme de la question précédente en utilisant la fonction `recherche_textuelle`.

    //// html | div.reponse
    On cherche le mot `'moyen'` dans le texte de cuisson&nbsp;:

    ```python
    def cuisson_feu_moyen(liste_champi):
        for c in liste_champi:
            if c.nom == 'Lactaire délicieux':
                return recherche_textuelle(c.cuisson, 'moyen')
    ```

    Comme `recherche_textuelle` cherche **un** mot, on utilise `'moyen'`. On accepte aussi `recherche_textuelle(c.cuisson, 'feu moyen')` si l’on considère que la fonction recherche une suite de mots.
    ////

</div>

## Exercice 3 – Échelle de mots

*Dans cet exercice il est question de tableaux, de dictionnaires, de recherche de chemins dans un graphe, de piles, de files et de POO.*

On considère une liste de mots de quatre lettres. Par exemple gars, grue, mars, mors, ours, purs, durs …

Deux mots sont voisins s’ils ne diffèrent que d’une seule lettre sans se soucier de l’ordre des lettres dans les mots. Par exemple&nbsp;:

* mars et mors sont voisins (on change le a en o)&nbsp;;
* mors et ours sont voisins (on change le m en u)&nbsp;;
* grue et ours ne sont pas voisins (il faudrait changer g en o et e en s).

L’exercice consiste à partir d’un mot de départ (par exemple mars) pour atteindre un mot de destination (par exemple ours) en passant de voisins en voisins et en empruntant le moins de voisins possible.

Les mots utilisés, du mot de départ au mot de destination, forment alors le chemin emprunté. Par exemple mars, mors, ours est le chemin qui relie le mot mars au mot ours.

On considère qu’il est toujours possible de trouver un tel chemin.

### Partie A

Pour résoudre notre problème nous aurons besoin, entre autres, d’une structure de pile, d’une structure de file et d’un graphe.

<div class="sl-steps" markdown>

1. Décrire le fonctionnement d’une Pile.

    //// html | div.reponse
    Une pile est une structure de données de type **LIFO** (*Last In, First Out*)&nbsp;: le dernier élément ajouté est le premier retiré, comme dans une pile d’assiettes. On ajoute (empiler) et on retire (dépiler) les éléments par le même côté, le sommet.
    ////

1. Décrire le fonctionnement d’une File.

    //// html | div.reponse
    Une file est une structure de données de type **FIFO** (*First In, First Out*)&nbsp;: le premier élément ajouté est le premier retiré, comme dans une file d’attente. On ajoute (enfiler) les éléments en queue et on les retire (défiler) en tête.
    ////

</div>

On va utiliser un graphe dont les sommets sont les mots et dont les arêtes relient deux sommets si les mots sont voisins.

<div class="sl-steps" start="3" markdown>

1. Expliquer pourquoi un graphe non orienté est adapté à la situation.

    //// html | div.reponse
    La relation «&nbsp;être voisin&nbsp;» est symétrique&nbsp;: si on passe de `mot1` à `mot2` en changeant une lettre, on revient de `mot2` à `mot1` en changeant la lettre inverse. Une arête n’a donc pas besoin de sens&nbsp;: un graphe non orienté suffit.
    ////

1. Dessiner le graphe si la liste de mots est&nbsp;: gars, mars, mors, ours et purs.

    //// html | div.reponse
    Seules les paires gars–mars, mars–mors, mors–ours et ours–purs sont à distance 1 (par exemple, gars et ours diffèrent de deux lettres, de même que mors et purs). Le graphe est une simple chaîne&nbsp;:

    ![](assets/25-NSIJ2PO1-3.4C.svg){ .center-img }
    ////

</div>

### Partie B

La distance entre deux mots est le nombre minimum de lettres qu’il faut modifier pour passer de l’un à l’autre. Par exemple, la distance entre mars et mors est 1 (on change le a en o) tandis que la distance entre grue et ours est 2 (on change le g en o et le e en s).

Deux mots sont voisins si et seulement si la distance entre eux vaut 1.

Dans toute cette partie, on dispose d’une variable globale `TAB_MOTS`, un tableau (type `list` en Python) dont les éléments sont des chaines de quatre caractères qui correspondent à des mots.

<div class="sl-steps" start="5" markdown>

1. Recopier et compléter la fonction `chaine_vers_tab(mot)` ci-dessous. Cette fonction prend en paramètre une chaine de quatre caractères et renvoie un tableau (type `list` en Python) dont les éléments sont les caractères de cette chaine.

    Ainsi l’appel de la fonction `chaine_vers_tab('ours')` renvoie `['o', 'u', 'r', 's']`.

    ```python linenums="1"
    def chaine_vers_tab(mot):
        tab_lettres = ...
        for ... in ... :
            tab_lettres....
        return tab_lettres
    ```

    //// html | div.reponse
    ```python linenums="1"
    def chaine_vers_tab(mot):
        tab_lettres = []
        for lettre in mot:
            tab_lettres.append(lettre)
        return tab_lettres
    ```
    ////

1. Expliquer pourquoi la fonction ci-dessous renvoie effectivement la distance entre les deux mots `mot1` et `mot2`, deux chaines de quatre caractères.

    ```python linenums="1"
    def distance(mot1, mot2):
        tab = chaine_vers_tab(mot1)
        for lettre in mot2:
            if lettre in tab:
                tab.remove(lettre)
        return len(tab)
    ```

    //// html | div.reponse
    `tab` contient au départ les quatre lettres de `mot1`. Pour chaque lettre de `mot2` qui figure aussi dans `tab`, on retire **une** occurrence de cette lettre&nbsp;: c’est une lettre commune aux deux mots, qu’il n’est pas nécessaire de modifier. Comme on retire une seule occurrence à la fois, les lettres répétées sont correctement comptées.

    À la fin, `tab` contient exactement les lettres de `mot1` qui n’ont pas trouvé de correspondante dans `mot2`. Ce sont celles qu’il faut changer, l’ordre des lettres ne comptant pas. Les deux mots ayant la même longueur, `len(tab)` est bien le nombre minimum de lettres à modifier.

    Par exemple, pour `distance('grue', 'ours')`, on retire `u` puis `r`&nbsp;: il reste `['g', 'e']`, et la distance vaut 2.
    ////

1. Recopier et compléter la fonction `renvoie_voisins(mot)` qui renvoie un tableau dont les éléments sont les mots de `TAB_MOTS` qui sont voisins de `mot`, une chaine de quatre caractères, passé en paramètre.

    ```python linenums="1"
    def renvoie_voisins(mot):
        tab_voisins = ...
        for voisin_possible in ... :
            if ... :
                tab_voisins....
        return ...
    ```

    //// html | div.reponse
    ```python linenums="1"
    def renvoie_voisins(mot):
        tab_voisins = []
        for voisin_possible in TAB_MOTS:
            if distance(mot, voisin_possible) == 1:
                tab_voisins.append(voisin_possible)
        return tab_voisins
    ```

    Le mot lui-même n’est pas renvoyé, puisque sa distance à lui-même vaut 0.
    ////

</div>

### Partie C

Il nous faut maintenant chercher le chemin le plus court entre deux mots.

On dispose pour cela d’une classe `File` et d’une classe `Pile`.

Voici les méthodes de la classe `File` dont nous aurons besoin&nbsp;:

* `est_vide(self)` qui renvoie `True` si l’instance de `File` est vide et `False` sinon&nbsp;;
* `defiler(self)` qui, si l’instance de `File` n’est pas vide, lui enlève la tête et la renvoie&nbsp;;
* `enfiler(self, element)` qui enfile `element` dans l’instance de `File`.

Voici les méthodes de la classe `Pile` dont nous aurons besoin&nbsp;:

* `est_vide(self)` qui renvoie `True` si l’instance de `Pile` est vide et `False` sinon&nbsp;;
* `depiler(self)` qui, si l’instance de `Pile` n’est pas vide, lui enlève le sommet et le renvoie.
* `empiler(self, element)` qui empile `element` dans l’instance de `Pile`.

La fonction `dic_parent(mot_depart, mot_final)` ci-dessous renvoie le chemin entre `mot_depart`, qui est le mot de départ, et `mot_final`, qui est celui qu’on cherche à atteindre, sous la forme d’un dictionnaire `{sommet parcouru : sommet précédent}`&nbsp;:

```python linenums="1"
def dic_parent(mot_depart, mot_final):
    file_voisins = File()
    parent = {mot_depart : None}
    mot = mot_depart
    file_voisins.enfiler(mot)
    while not file_voisins.est_vide() and not mot == mot_final:
        mot = file_voisins.defiler()
        for voisin in renvoie_voisins(mot):
            if not voisin in parent:
                parent[voisin] = mot
                file_voisins.enfiler(voisin)
    return parent
```

On donne les résultats ci-dessous qui correspondent au graphe de la partie A&nbsp;:

```pycon
>>> renvoie_voisins('mars')
['gars', 'mors']
>>> renvoie_voisins('gars')
['mars']
>>> renvoie_voisins('mors')
['mars', 'ours']
>>> renvoie_voisins('ours')
['mors', 'purs']
```

Voici le début de l’exécution pas à pas de la fonction `dic_parent` en prenant `'mars'` pour mot de départ et `'ours'` pour mot final&nbsp;:

* Avant le début de la boucle&nbsp;:
    * `parent = {'mars': None}`
    * `file_voisins` contient uniquement `'mars'`
* Premier tour de boucle&nbsp;:
    * on défile `'mars'`
    * les voisins de `'mars'` sont `'gars'` et `'mors'`. Ils ne sont pas encore présents dans le dictionnaire `parent` donc ils ont tous les deux pour parent `'mars'` et on les enfile dans cet ordre dans `file_voisins`. Ainsi on obtient&nbsp;:
    * `parent = {'mars': None, 'gars': 'mars', 'mors': 'mars'}`
    * `file_voisins` contient, de la tête à la queue, `'gars'` puis `'mors'`.
* Deuxième tour de boucle&nbsp;:
    * on défile `'gars'`
    * le seul voisin de `'gars'` est `'mars'`. `'mars'` est déjà dans `parent`. Ainsi on obtient&nbsp;:
    * `parent = {'mars': None, 'gars': 'mars', 'mors': 'mars'}`
    * `file_voisins` contient uniquement `'mors'`

<div class="sl-steps" start="8" markdown>

1. Poursuivre le déroulement de la fonction pas à pas sur le modèle ci-dessus en détaillant chaque tour de boucle jusqu’à l’issue de la fonction.

    //// html | div.reponse
    * Troisième tour de boucle (la file n’est pas vide et `mot` vaut `'gars'`, différent de `'ours'`)&nbsp;:
        * on défile `'mors'`&nbsp;;
        * les voisins de `'mors'` sont `'mars'` et `'ours'`. `'mars'` est déjà dans `parent`&nbsp;; `'ours'` ne l’est pas, il a pour parent `'mors'` et on l’enfile&nbsp;;
        * `parent = {'mars': None, 'gars': 'mars', 'mors': 'mars', 'ours': 'mors'}`&nbsp;;
        * `file_voisins` contient uniquement `'ours'`.
    * Quatrième tour de boucle (la file n’est pas vide et `mot` vaut `'mors'`)&nbsp;:
        * on défile `'ours'`&nbsp;;
        * les voisins de `'ours'` sont `'mors'` (déjà dans `parent`) et `'purs'`, qui a pour parent `'ours'` et que l’on enfile&nbsp;;
        * `parent = {'mars': None, 'gars': 'mars', 'mors': 'mars', 'ours': 'mors', 'purs': 'ours'}`&nbsp;;
        * `file_voisins` contient uniquement `'purs'`.
    * Fin&nbsp;: `mot` vaut maintenant `'ours'`, égal à `mot_final`, donc la boucle s’arrête (bien que la file ne soit pas vide). La fonction renvoie

        `{'mars': None, 'gars': 'mars', 'mors': 'mars', 'ours': 'mors', 'purs': 'ours'}`.
    ////

</div>

Dans cette question on souhaite construire une instance de `Pile` dans laquelle on va empiler chaque mot du chemin en remontant les mots, depuis le mot final jusqu’au mot de départ, grâce au dictionnaire renvoyé par la fonction `dic_parent`.

<div class="sl-steps" start="9" markdown>

1. Recopier et compléter la fonction `renvoie_pile(parent, mot_final)`.

    Cette fonction prend en paramètres&nbsp;:

    * `parent`, un dictionnaire obtenu grâce à la fonction `dic_parent`&nbsp;;
    * `mot_final`, le mot final.

    Elle renvoie une pile dont le premier élément empilé est le mot final et dont le sommet est le mot de départ.

    ```python linenums="1"
    def renvoie_pile(parent, mot_final):
        ma_pile = Pile()
        mot = mot_final
        while mot != ... :
            ma_pile....
            mot = ...
        return ma_pile
    ```

    //// html | div.reponse
    On remonte de parent en parent jusqu’au mot de départ, dont le parent est `None`&nbsp;:

    ```python linenums="1"
    def renvoie_pile(parent, mot_final):
        ma_pile = Pile()
        mot = mot_final
        while mot != None:
            ma_pile.empiler(mot)
            mot = parent[mot]
        return ma_pile
    ```

    Avec l’exemple&nbsp;: on empile `'ours'`, `'mors'` puis `'mars'`, qui se trouve au sommet.
    ////

1. Recopier et compléter la fonction `construit_chemin`&nbsp;:

    * son paramètre est une pile de mots obtenue grâce à la fonction `renvoie_pile`&nbsp;;
    * elle renvoie un tableau dont les éléments sont les mots du chemin recherché dans le bon ordre.

    ```python linenums="1"
    def construit_chemin(ma_pile):
        tab = ...
        while ...:
            mot = ...
            tab....
        return tab
    ```

    //// html | div.reponse
    Le sommet de la pile est le mot de départ&nbsp;: en dépilant, on obtient directement les mots dans l’ordre du chemin.

    ```python linenums="1"
    def construit_chemin(ma_pile):
        tab = []
        while not ma_pile.est_vide():
            mot = ma_pile.depiler()
            tab.append(mot)
        return tab
    ```
    ////

1. Coder, en utilisant les fonctions précédentes, la fonction `chercher_chemin` de paramètres `mot_depart`, le mot de départ, et `mot_final`, le mot à atteindre, et qui renvoie un tableau dont les éléments sont les mots qui constituent le chemin du mot de départ jusqu’au mot final.

    //// html | div.reponse
    ```python
    def chercher_chemin(mot_depart, mot_final):
        parent = dic_parent(mot_depart, mot_final)
        ma_pile = renvoie_pile(parent, mot_final)
        return construit_chemin(ma_pile)
    ```

    Par exemple, `chercher_chemin('mars', 'ours')` renvoie `['mars', 'mors', 'ours']`. Le parcours en largeur (avec une file) garantit que ce chemin emprunte le moins de voisins possible.
    ////

</div>
