---
hide:
  - navigation
---

[:lucide-arrow-left: Retour aux sujets](../index.md#sujets-2025){ .retour }

# Sujet 2025 Amérique du Nord Jour 2

/// html | div.pdf-links
[:lucide-file-down: Sujet complet](../pdfs/25-NSIJ2AN1.pdf){ download="25-NSIJ2AN1.pdf" }
[:lucide-file-down: Exercice 1](../pdfs/25-NSIJ2AN1-1.pdf){ download="25-NSIJ2AN1-1.pdf" }
[:lucide-file-down: Exercice 2](../pdfs/25-NSIJ2AN1-2.pdf){ download="25-NSIJ2AN1-2.pdf" }
[:lucide-file-down: Exercice 3](../pdfs/25-NSIJ2AN1-3.pdf){ download="25-NSIJ2AN1-3.pdf" }
///


## Exercice 1 – Erreurs de transmission

*Cet exercice porte sur les tableaux, les dictionnaires, les arbres binaires, la programmation en Python et la récursivité.*

Lors de la transmission de données, des erreurs peuvent se glisser.

On se propose d’étudier des techniques permettant de minimiser les conséquences de telles erreurs.

### Partie A

Pour encoder un texte en binaire, on traduit chaque caractère en un octet, par exemple en utilisant le code ASCII. La table ASCII permet de traduire les caractères classiques en entiers compris entre 0 et 127, qui peuvent ensuite être écrits en binaire sur un octet, c’est-à-dire une suite de 8 bits valant chacun 0 ou 1.

Dans la table ASCII, le code associé au caractère `a` est 97.

<div class="sl-steps" markdown>

1. Donner l’écriture binaire de `a` sur 8 bits.

    //// html | div.reponse
    97 = 64 + 32 + 1, d’où l’écriture binaire sur 8 bits&nbsp;: `01100001`.
    ////

</div>

Pour pouvoir corriger les erreurs durant les transmissions, on peut ajouter de la redondance dans les informations transmises, c’est-à-dire ajouter des moyens permettant de retrouver le message initial même si un ou plusieurs bits ont été modifiés. Une manière de le faire consiste à envoyer trois fois le même message.

Ainsi, même si l’une des copies se retrouve modifiée, on peut retrouver le message tant que la majorité des copies a été transmise sans erreur.

La fonction `replique` suivante implémente cette stratégie. Cette fonction prend en paramètre une liste `tab` composée de 0 et de 1.

```python linenums="1"
def replique(tab):
    n = len(tab)
    return [tab[i // 3] for i in range(3 * n)]
```

<div class="sl-steps" start="2" markdown>

1. Donner le résultat de l’appel `#!py replique([0,0,1,0,1])`.

    //// html | div.reponse
    Chaque bit est répété trois fois consécutivement&nbsp;:

    ```pycon
    >>> replique([0,0,1,0,1])
    [0, 0, 0, 0, 0, 0, 1, 1, 1, 0, 0, 0, 1, 1, 1]
    ```
    ////

1. Recopier et compléter les lignes 14 et 16 du code de la fonction `nb_occurrences`, donné ci-après, qui prend en paramètres une liste `tab` et un entier `i` et qui renvoie un dictionnaire qui associe, à chaque élément son nombre d’occurrences.

    ```python linenums="1"
    def nb_occurrences(tab, i):
        '''
        Renvoie un dictionnaire qui associe, à chaque élément
        apparaissant dans tab entre la position 3i
        incluse et la position 3(i + 1) exclue,
        son nombre d'occurrences.
        >>> nb_occurrences([0, 0, 1, 1, 0, 1, 0, 1, 1], 1)
        {1: 2, 0: 1}
        '''
        nb_occ = {}
        for j in range(3 * i, 3 * (i + 1)):
            x = tab[j]
            if x in nb_occ:
                ...
            else:
                ...
        return nb_occ
    ```

    //// html | div.reponse
    ```python linenums="13"
            if x in nb_occ:
                nb_occ[x] = nb_occ[x] + 1
            else:
                nb_occ[x] = 1
    ```
    ////

1. Recopier et compléter à partir de la ligne 10 (le nombre de lignes et l’indentation sont suggérés mais ne sont pas obligatoires) du code de la fonction `majorite`, donné ci-après. Cette fonction prend en paramètre un dictionnaire `dict` et renvoie une clé du dictionnaire pour laquelle la valeur associée est la plus grande.

    ```python linenums="1"
    def majorite(dict):
        '''
        Renvoie une clé du dictionnaire dict pour laquelle la
        valeur associée est la plus grande.
        Précondition : dict est un dictionnaire dont toutes
        les valeurs sont positives.
        '''
        cle_max = None
        valeur_max = -1
        for cle in dict.keys():
            ...
                ...
                ...
        return cle_max
    ```

    //// html | div.reponse
    ```python linenums="10"
        for cle in dict.keys():
            if dict[cle] > valeur_max:
                cle_max = cle
                valeur_max = dict[cle]
        return cle_max
    ```
    ////

</div>

Pour transmettre 4 bits d’information, il faut envoyer 12 bits par cette méthode.

### Partie B

On s’intéresse à présent à une autre solution, reposant sur l’ajout de bits de parité.

Pour transmettre 4 bits b~3~ b~2~ b~1~ b~0~, on les place dans une matrice comme suit, et on complète les lignes et les colonnes par un bit de parité (0 ou 1) pour que chaque ligne et chaque colonne possède un nombre pair de bits valant 1.

![](assets/25-NSIJ2AN1-1.1.svg){ .center-img }

Lorsqu’il n’y a qu’une seule erreur, elle se situe à l’intersection de la ligne et de la colonne qui possèdent un nombre impair de bits valant 1.

<div class="sl-steps" start="5" markdown>

1. On reçoit le tableau suivant.

    ![](assets/25-NSIJ2AN1-1.2.svg){ .center-img }

    Sachant qu’une unique erreur de transmission s’est produite, recopier le tableau et entourer le bit qui a subi cette erreur (transformation d’un 0 en 1 ou d’un 1 en 0).

    //// html | div.reponse
    Les lignes contiennent respectivement 3, 2 et 2 bits à 1&nbsp;: seule la première ligne est impaire. Les colonnes contiennent 2, 3 et 2 bits à 1&nbsp;: seule la deuxième colonne est impaire. L’erreur porte donc sur le bit de la ligne 1, colonne 2 (le bit b~2~).

    ![](assets/25-NSIJ2AN1-1.2C.svg){ .center-img }
    ////

</div>

On représente une telle matrice en Python par la liste de ses lignes où chaque ligne est elle-même représentée par la liste de ses bits (0 ou 1).

<div class="sl-steps" start="6" markdown>

1. Écrire le code d’une fonction `erreur_colonne` qui prend en paramètre une matrice `mat` dans laquelle exactement une erreur a eu lieu lors de la transmission et qui renvoie l’indice de la colonne ayant une parité erronée.

    //// html | div.reponse
    ```python
    def erreur_colonne(mat):
        for j in range(len(mat[0])):
            somme = 0
            for i in range(len(mat)):
                somme = somme + mat[i][j]
            if somme % 2 == 1:
                return j
    ```
    ////

</div>

Grâce à cette méthode, on peut transmettre 4 bits d’information en utilisant 9 bits, tout en détectant et corrigeant une unique erreur.

### Partie C

Richard Hamming a mis au point une méthode qui permet d’arriver au même résultat avec seulement 7 bits transmis.

Le tableau suivant établit une correspondance entre chaque mot de 4 bits et une unique suite de 7 bits.

<div class="center-table" markdown>

| Mot | Code associé | Mot | Code associé |
|:-:|:-:|:-:|:-:|
| 0000 | 0000000 | 1000 | 1110000 |
| 0001 | 1101001 | 1001 | 0011001 |
| 0010 | 0101010 | 1010 | 1011010 |
| 0011 | 1000011 | 1011 | 0110011 |
| 0100 | 1001100 | 1100 | 0111100 |
| 0101 | 0100101 | 1101 | 1010101 |
| 0110 | 1100110 | 1110 | 0010110 |
| 0111 | 0001111 | 1111 | 1111111 |

</div>
/// caption
Code de Hamming (4, 7)
///

On admet que ce tableau est construit de sorte que, étant donné une suite de 7 bits,

* soit elle est présente dans le tableau&nbsp;;
* soit, dans le cas contraire, il existe un unique code du tableau qui ne diffère avec elle que d’un bit.

Un mot de 4 bits ayant été encodé selon cette correspondance est transmis.

<div class="sl-steps" start="7" markdown>

1. Une unique erreur se glisse dans cette transmission, de sorte que le code reçu est `1010000`. Déterminer, en justifiant, le mot de 4 bits initial.

    //// html | div.reponse
    `1010000` n’est pas dans le tableau. Le code `1110000` n’en diffère que par le deuxième bit&nbsp;: c’est l’unique code à distance 1, donc le code envoyé. Le mot initial est **1000**.
    ////

</div>

On souhaite écrire une fonction de correction des codes reçus.

<div class="sl-steps" start="8" markdown>

1. Recopier et compléter les lignes 17, 20 et 25 du code de la fonction `corriger_erreur` ci-après, qui prend en paramètre la liste des entiers 0 ou 1 correspondant au code reçu et qui renvoie cette liste si c’est un code associé, ou le code associé qui ne diffère que d’un bit de celle-ci sinon.

    Exemples&nbsp;:

    ```pycon
    >>> corriger_erreur([1,1,0,1,0,0,1])
    [1, 1, 0, 1, 0, 0, 1]
    >>> corriger_erreur([1,0,1,0,0,0,0])
    [1, 1, 1, 0, 0, 0, 0]
    ```

    ```python linenums="1"
    # liste composée de tous les codes
    # associés de Hamming(4, 7).
    hamming_4_7 = [
        [0,0,0,0,0,0,0], [1,1,0,1,0,0,1],
        [0,1,0,1,0,1,0], [1,0,0,0,0,1,1],
        [1,0,0,1,1,0,0], [0,1,0,0,1,0,1],
        [1,1,0,0,1,1,0], [0,0,0,1,1,1,1],
        [1,1,1,0,0,0,0], [0,0,1,1,0,0,1],
        [1,0,1,1,0,1,0], [0,1,1,0,0,1,1],
        [0,1,1,1,1,0,0], [1,0,1,0,1,0,1],
        [0,0,1,0,1,1,0], [1,1,1,1,1,1,1]]
    def corriger_erreur(code_recu):
      if code_recu in hamming_4_7:
        return code_recu
      else:
        # Copie du code reçu créée par compréhension
        code = ...
        for indice in range(7):
          # Inversion du bit d'indice courant
          code[indice] = (code[indice] + 1) ...
          if code in hamming_4_7:
            return code
          else:
            # Réinit. du bit d'indice courant
            code[indice] = ...
    ```

    //// html | div.reponse
    ```python linenums="17"
        code = [bit for bit in code_recu]
    ```

    ```python linenums="20"
          code[indice] = (code[indice] + 1) % 2
    ```

    ```python linenums="25"
            code[indice] = (code[indice] + 1) % 2
    ```

    (À la ligne 25, on peut aussi écrire `code[indice] = code_recu[indice]`.)
    ////

</div>

On se propose de construire un décodeur pour le code de Hamming (4, 7) à l’aide d’un arbre binaire. Il s’agit d’un arbre binaire de hauteur 7 dont chaque feuille est étiquetée par le mot de 4 bits susceptible d’avoir donné le code correspondant au chemin menant à cette feuille.

Pour décoder un code reçu, on descend dans l’arbre en lisant ce code de la gauche vers la droite. Si on rencontre un bit valant `0`, on continue dans le sous-arbre gauche. Si on rencontre un bit valant `1`, on continue dans le sous-arbre droit.

![](assets/25-NSIJ2AN1-1.3.svg){ .center-img }
/// caption
Figure 1. Représentation partielle de l’arbre décodeur du code de Hamming (4, 7).
///

Par exemple, le chemin indiqué en gras sur la Figure 1 indique comment on peut retrouver le mot `0010` après avoir reçu le code `0101010`.

<div class="sl-steps" start="9" markdown>

1. Indiquer combien l’arbre décodeur complet du code de Hamming (4,7) comporte de feuilles.

    //// html | div.reponse
    Chaque suite de 7 bits correspond à un chemin de la racine à une feuille&nbsp;: l’arbre comporte 2^7^ = **128 feuilles**.
    ////

</div>

Un arbre binaire non vide est représenté en Python par une classe `Noeud` qui possède 3 attributs&nbsp;:

* `gauche` correspond à son sous-arbre gauche s’il s’agit d’un nœud interne, et vaut `None` s’il s’agit d’une feuille&nbsp;;
* `droit` correspond à son sous-arbre droit s’il s’agit d’un nœud interne, et vaut `None` s’il s’agit d’une feuille&nbsp;;
* `etiquette` correspond à la chaîne de caractères désignant le mot décodé s’il s’agit d’une feuille, et vaut `None` s’il s’agit d’un nœud interne.

<div class="sl-steps" start="10" markdown>

1. Recopier et compléter les lignes 12 à 14 du code de la fonction récursive `decode`, donné ci-après. Cette fonction prend en paramètres un arbre décodeur `arbre`, une liste `code` et un indice `i` et renvoie le mot étiquetant la feuille atteinte.

    ```python linenums="1"
    def decode(arbre, code, i):
      '''
      Descend dans l'arbre binaire arbre en lisant le
      tableau code à partir de l'indice i et renvoie
      le mot étiquetant la feuille atteinte.
      Précondition : arbre est un arbre binaire
      de hauteur len(code) - i
      '''
      if i == len(code):
        return arbre.etiquette
      if code[i] == 0:
        return decode(...)
      if code[i] == 1:
        return decode(...)
    ```

    //// html | div.reponse
    ```python linenums="11"
      if code[i] == 0:
        return decode(arbre.gauche, code, i + 1)
      if code[i] == 1:
        return decode(arbre.droit, code, i + 1)
    ```
    ////

</div>


## Exercice 2 – Collier de bonbons

*Cet exercice porte sur la gestion des bugs, l’algorithmique, les structures de données et la programmation orientée objet.*

### Partie A

Un jour, Bob s’apprête à manger un collier de bonbons, et se pose la question suivante&nbsp;: «&nbsp;*Si je mange un bonbon sur trois, encore et encore jusqu’à ce qu’il n’en reste qu’un seul, quel sera le dernier bonbon restant&nbsp;?*&nbsp;»

![](assets/25-NSIJ2AN1-2.1.svg){ .center-img }
/// caption
Figure 1. Collier de bonbons.
///

Pour un collier ayant `5` bonbons, il décide de les numéroter de `0` à `4`. Il commence par manger le bonbon d’indice `0`, se décale de trois bonbons et mange ensuite celui d’indice `3`. En répétant la démarche, il mange ensuite le bonbon d’indice `2` et enfin celui d’indice `4`.

Les indices des bonbons mangés sont donc, dans l’ordre, `0`, `3`, `2` et `4`. Le bonbon restant est celui d’indice `1`.

![](assets/25-NSIJ2AN1-2.2.svg){ .center-img }
/// caption
Figure 2. Les étapes pour un collier de `5` bonbons.
///

<div class="sl-steps" markdown>

1. Donner les indices dans l’ordre dans lequel les bonbons sont mangés dans le cas où le collier possède initialement `8` bonbons et l’indice du bonbon restant.

    //// html | div.reponse
    On mange `0`, puis en comptant à chaque fois trois bonbons encore présents&nbsp;: `3`, `6`, `2`, `7`, `5` et `1`. Le bonbon restant est celui d’indice **`4`**.
    ////

</div>

Afin de répondre à la question dans un cadre général, Bob décide de formaliser le problème. Il considère un collier de `n` bonbons numérotés de `0` à `n - 1`, où `n` est un entier strictement positif.

Bob vient d’étudier en classe les valeurs booléennes. Il se dit qu’il peut représenter avec Python le collier par une liste `collier` telle que, pour toute valeur entière de `i` comprise entre `0` et `n - 1`, la valeur booléenne `collier[i]` vaut `True` si le bonbon d’indice `i` du `collier` est encore présent, et vaut `False` si le bonbon d’indice `i` du `collier` a été mangé.

Dès lors, il envisage l’algorithme suivant&nbsp;:

* on initialise une liste `collier` représentant `n` bonbons qui n’ont pas encore été mangés&nbsp;;
* on commence par manger le bonbon à l’indice `0`&nbsp;;
* tant qu’il reste des bonbons à manger&nbsp;:
    * on détermine l’indice du prochain bonbon à manger dans la liste `collier`&nbsp;;
    * on mange le bonbon à cet indice&nbsp;;
* on renvoie l’indice du dernier bonbon mangé.

Afin de créer la liste `collier` décrite ci-dessus, Bob saisit dans la console l’instruction

```python
collier = [true for i in range(8)]
```

Il obtient alors le message d’erreur suivant&nbsp;:

```pycon
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
NameError: name 'true' is not defined
```

<div class="sl-steps" start="2" markdown>

1. Expliquer ce qu’est une erreur de type `NameError` et comment la corriger dans l’instruction proposée.

    //// html | div.reponse
    Une erreur `NameError` se produit lorsqu’on utilise un nom (de variable, de fonction…) qui n’a pas été défini. Ici, `true` n’existe pas&nbsp;: le booléen vrai s’écrit `True` en Python, avec une majuscule.

    ```python
    collier = [True for i in range(8)]
    ```
    ////

</div>

Bob écrit ensuite le code d’une fonction `dernier` qui prend en paramètre le nombre de bonbons `n` et renvoie l’indice du dernier bonbon restant. On fournit ci-après une partie du code de la fonction `dernier`.

```python linenums="1"
def dernier(n):
    collier = ...
    indice = 0
    collier[indice] = False
    for etape in range(n-1):
        nb_bonbons_vus = 0
        while nb_bonbons_vus ...:
            indice += 1
            if ...:
                indice = 0
            if ...:
                nb_bonbons_vus += 1
        collier[indice] = ...
    return indice
```

<div class="sl-steps" start="3" markdown>

1. Recopier et compléter les lignes 2, 7, 9, 11 et 13 du code de la fonction `dernier`.

    //// html | div.reponse
    ```python linenums="1" hl_lines="2 7 9 11 13"
    def dernier(n):
        collier = [True for i in range(n)]
        indice = 0
        collier[indice] = False
        for etape in range(n-1):
            nb_bonbons_vus = 0
            while nb_bonbons_vus < 3:
                indice += 1
                if indice == n:
                    indice = 0
                if collier[indice]:
                    nb_bonbons_vus += 1
            collier[indice] = False
        return indice
    ```
    ////

</div>

### Partie B

Bob se dit qu’une structure de file lui permettrait de résoudre astucieusement le problème des bonbons.

On considère la classe `File` dont on fournit ci-après l’interface.

```python linenums="1"
class File:
    """Classe définissant une structure de file"""

    def __init__(self):
        """Initialise une file vide"""

    def est_vide(self):
        """Renvoie le booléen indiquant
         si la file est vide"""

    def enfile(self, x):
        """Place x à la queue de la file"""

    def defile(self):
        """Retire et renvoie l'élément placé à la
        tête de la file
        Provoque une erreur si la file est vide
        """

    def affiche(self):
        """Affiche la file"""
```

Le code Python ci-après montre un exemple d’utilisation de la classe `File`.

```pycon
>>> f = File()
>>> f.enfile(0)
>>> f.enfile(1)
>>> f.affiche()
(Tête) 0 1 (Queue)
```

L’acronyme LIFO signifie «&nbsp;Last In First Out&nbsp;» à savoir «&nbsp;Dernier entré, premier sorti&nbsp;». L’acronyme FIFO signifie «&nbsp;First In First Out&nbsp;» à savoir «&nbsp;Premier entré, premier sorti&nbsp;».

<div class="sl-steps" start="4" markdown>

1. Donner l’acronyme le plus adapté à la structure de donnée `File`.

    //// html | div.reponse
    **FIFO**&nbsp;: le premier élément enfilé est le premier défilé.
    ////

1. Déterminer l’affichage réalisé lors de l’exécution des instructions ci-après.

    ```pycon
    >>> f = File()
    >>> for x in [0, 1, 2, 3, 4]:
    >>>     f.enfile(x)
    >>> f.defile()
    >>> f.enfile(f.defile())
    >>> f.enfile(f.defile())
    >>> f.affiche()
    ```

    //// html | div.reponse
    Après les enfilements, la file est `0 1 2 3 4`. On défile `0` (la console affiche alors la valeur renvoyée, `0`), puis on déplace deux fois l’élément de tête à la queue&nbsp;: `2 3 4 1`, puis `3 4 1 2`. Le dernier affichage est&nbsp;:

    ```text
    (Tête) 3 4 1 2 (Queue)
    ```
    ////

1. Écrire le code de la fonction `dernier_file` qui prend en paramètre le nombre de bonbons `n` et renvoie l’indice du dernier bonbon restant.

    //// html | div.reponse
    On place les bonbons dans une file. Après avoir mangé le bonbon de tête, on fait passer deux bonbons de la tête à la queue&nbsp;: le troisième se retrouve en tête et c’est lui qu’on mange.

    ```python
    def dernier_file(n):
        f = File()
        for i in range(n):
            f.enfile(i)
        dernier = f.defile()          # on mange le bonbon 0
        while not f.est_vide():
            for k in range(2):
                f.enfile(f.defile())  # on passe deux bonbons
            dernier = f.defile()      # on mange le troisième
        return dernier
    ```
    ////

</div>

### Partie C

Bob souhaite utiliser la structure de données «&nbsp;*liste doublement chaînée*&nbsp;». Une telle liste est composée de *maillons* contenant chacun trois informations&nbsp;:

* une valeur&nbsp;;
* un prédécesseur et un successeur qui sont tous deux des maillons.

Cette structure se prête bien au problème des bonbons&nbsp;: dans un collier, un bonbon est précédé et suivi par d’autres bonbons. Le successeur du dernier bonbon est le premier et le prédécesseur du premier, le dernier.

![](assets/25-NSIJ2AN1-2.3.svg){ .center-img }
/// caption
Figure 3. Collier de cinq `Bonbon`.
///

Bob crée la classe `Bonbon` ci-après&nbsp;:

```python linenums="1"
class Bonbon:
    def __init__(self, valeur):
        self.pred = None  # prédécesseur de ce bonbon
        self.valeur = valeur
        self.succ = None  # successeur de ce bonbon
```

<div class="sl-steps" start="7" markdown>

1. Donner le terme correspondant aux variables `pred`, `valeur` et `succ` dans le vocabulaire de la programmation orientée objet.

    //// html | div.reponse
    Ce sont des **attributs** de la classe `Bonbon`.
    ////

</div>

Les instructions ci-dessous permettent de représenter un collier de trois bonbons de valeurs 0, 1 et 2.

```pycon
>>> zero = Bonbon(0)
>>> un = Bonbon(1)
>>> deux = Bonbon(2)

>>> zero.succ = un
>>> un.pred = zero

>>> un.succ = deux
>>> deux.pred = un

>>> deux.succ = zero
>>> zero.pred = deux

>>> a = zero.succ.valeur
>>> b = un.succ.succ.pred.valeur
```

<div class="sl-steps" start="8" markdown>

1. Déterminer les valeurs des variables `a` et `b` après l’exécution de ces instructions.

    //// html | div.reponse
    * `zero.succ` est `un`, donc `a` vaut **1**&nbsp;;
    * `un.succ.succ` est `deux.succ`, c’est-à-dire `zero`, et `zero.pred` est `deux`&nbsp;: `b` vaut **2**.
    ////

</div>

La fonction `creer_collier` prend en paramètre un entier `n` strictement positif représentant la taille d’un collier et renvoie un objet de type `Bonbon` représentant le premier bonbon (de valeur 0) du collier.

On prendra soin de faire se succéder et précéder les différents bonbons ainsi que de «&nbsp;refermer&nbsp;» le collier en liant le dernier bonbon au premier.

<div class="sl-steps" start="9" markdown>

1. Recopier et compléter les lignes 5, 6, 7, 9 et 10 du code de la fonction `creer_collier`, donné ci-après.

    ```python linenums="1"
    def creer_collier(n):
       premier = Bonbon(0)
       actuel = premier
       for i in range(1, n):
           nouveau = Bonbon(...)
           actuel.succ = ...
           ...
           actuel = nouveau
       ...
       ...
       return premier
    ```

    //// html | div.reponse
    ```python linenums="1" hl_lines="5 6 7 9 10"
    def creer_collier(n):
       premier = Bonbon(0)
       actuel = premier
       for i in range(1, n):
           nouveau = Bonbon(i)
           actuel.succ = nouveau
           nouveau.pred = actuel
           actuel = nouveau
       actuel.succ = premier
       premier.pred = actuel
       return premier
    ```
    ////

</div>

On considère le code Python suivant.

```pycon
>>> bonbon = Bonbon(3)
>>> bonbon.pred = bonbon
>>> bonbon.succ = bonbon
```

À l’issue de l’exécution de ce code, on obtient la liste doublement chaînée représentée ci-dessous.

![](assets/25-NSIJ2AN1-2.4.svg){ .center-img }
/// caption
Figure 4. Un collier d’un seul `Bonbon`.
///

<div class="sl-steps" start="10" markdown>

1. On considère le code Python suivant.

    ```pycon
    >>> premier = creer_collier(4)
    >>> premier.pred.succ = premier.succ
    >>> premier.succ.pred = premier.pred
    >>> bonbon = premier.succ
    ```

    Dessiner une représentation du «&nbsp;collier&nbsp;» dont le premier élément est l’objet `bonbon` obtenu à l’issue de l’exécution du code Python ci-dessus.

    //// html | div.reponse
    Le bonbon 0 a été retiré du collier&nbsp;: le bonbon 3 a maintenant pour successeur le bonbon 1, qui a pour prédécesseur le bonbon 3. `bonbon` est le bonbon de valeur 1.

    ![](assets/25-NSIJ2AN1-2.4C.svg){ .center-img }
    ////

1. Dans le cas où il ne reste qu’un bonbon, donner l’expression qui s’évalue à `True`, parmi les quatre propositions ci-dessous&nbsp;:

    * Proposition A&nbsp;: `valeur.succ == valeur.bonbon`
    * Proposition B&nbsp;: `pred == succ`
    * Proposition C&nbsp;: `bonbon.valeur == bonbon.succ.valeur`
    * Proposition D&nbsp;: `bonbon.valeur == succ.valeur`

    //// html | div.reponse
    **Proposition C**&nbsp;: s’il ne reste qu’un bonbon, son successeur est lui-même, donc `bonbon.succ.valeur` est égal à `bonbon.valeur`. Les autres propositions utilisent des noms (`valeur`, `pred`, `succ`) qui ne sont pas des variables définies.
    ////

1. Recopier et compléter les lignes 3, 4, 5 et 6 du code de la fonction `dernier_chaine`, donné ci-après, qui prend en paramètre le nombre de bonbons `n` et renvoie la valeur du dernier bonbon restant.

    ```python linenums="1"
    def dernier_chaine(n):
       bonbon = creer_collier(n)
       while ... != ...:
           bonbon.pred.succ = ...
           ... = bonbon.pred
           bonbon = ... # décalage de 3 bonbons
       return bonbon.valeur
    ```

    //// html | div.reponse
    On retire `bonbon` du collier en reliant son prédécesseur et son successeur, puis on avance de trois bonbons (le bonbon retiré pointe toujours vers son ancien successeur)&nbsp;:

    ```python linenums="1" hl_lines="3 4 5 6"
    def dernier_chaine(n):
       bonbon = creer_collier(n)
       while bonbon.succ != bonbon:
           bonbon.pred.succ = bonbon.succ
           bonbon.succ.pred = bonbon.pred
           bonbon = bonbon.succ.succ.succ # décalage de 3 bonbons
       return bonbon.valeur
    ```
    ////

</div>


## Exercice 3 – Compagnie aérienne AirInfo

*Cet exercice porte sur les bases de données, la programmation en Python, la récursivité et les algorithmes de parcours de graphes.*

### Partie A

Dans cette partie, on pourra utiliser les clauses du langage SQL pour&nbsp;:

* construire des requêtes d’interrogation à l’aide de `SELECT`, `FROM`, `WHERE` (avec les opérateurs logiques `AND`, `OR`), `JOIN … ON`&nbsp;;
* construire des requêtes d’insertion et de mise à jour à l’aide de `UPDATE`, `INSERT`, `DELETE`&nbsp;;
* affiner les recherches à l’aide de `DISTINCT`, `ORDER BY`.

La compagnie aérienne *AirInfo* souhaite utiliser un système de gestion de bases de données relationnelles afin de l’aider à gérer les informations dont elle dispose sur les aéroports desservis, les vols proposés, les passagers et les réservations effectuées par ces passagers.

Elle crée donc la base de données `compagnie_aerienne`, constituée de quatre relations. Le schéma relationnel de cette base de données est le suivant&nbsp;:

* aeroport(id_aeroport&nbsp;: TEXT, ville&nbsp;: TEXT, pays&nbsp;: TEXT)
* vol(id_vol&nbsp;: TEXT, aeroport_dep&nbsp;: TEXT, aeroport_arr&nbsp;: TEXT, distance&nbsp;: INT)
* passager(id_passager&nbsp;: INT, nom&nbsp;: TEXT, prenom&nbsp;: TEXT, ville&nbsp;: TEXT, d_totale&nbsp;: INT)
* reservation(id_vol&nbsp;: TEXT, id_passager&nbsp;: INT)

Une clé primaire de la relation `vol` est l’attribut `id_vol`. Les autres clés primaires et étrangères ne sont pas précisées.

Les quatre tables ci-après constituent, en l’état, la base de données `compagnie_aerienne` complète.

Les valeurs des champs `distance` et `d_totale` intervenant respectivement dans les tables `vol` et `passager` sont exprimées en milliers de kilomètres.

<div class="center-table" markdown>

| id_aeroport | ville | pays |
|:-:|:-:|:-:|
| CDG | Paris | France |
| IAD | Washington | USA |
| QPP | Berlin | Allemagne |
| NRT | Tokyo | Japon |
| SYD | Sydney | Australie |
| YUL | Montréal | Canada |

</div>
/// caption
Table aeroport
///

<div class="center-table" markdown>

| id_vol | aeroport_dep | aeroport_arr | distance |
|:-:|:-:|:-:|:-:|
| AI0006 | CDG | IAD | 6 |
| AI0015 | IAD | CDG | 6 |
| AI0256 | CDG | SYD | 17 |
| AI0258 | SYD | CDG | 17 |
| AI0276 | CDG | NRT | 10 |
| AI0292 | NRT | CDG | 10 |
| AI1280 | NRT | QPP | 9 |
| AI1681 | QPP | NRT | 9 |
| AI1785 | NRT | SYD | 8 |
| AI1845 | SYD | NRT | 8 |

</div>
/// caption
Table vol
///

<div class="center-table" markdown>

| id_passager | nom | prenom | ville | d_totale |
|:-:|:-:|:-:|:-:|:-:|
| 1 | Dupont | Alice | Paris | 6 |
| 2 | Smith | John | Washington | 6 |
| 3 | Brown | Sarah | Berlin | 9 |
| 4 | Yamada | Taro | Tokyo | 17 |
| 5 | Williams | Emma | Sydney | 10 |

</div>
/// caption
Table passager
///

<div class="center-table" markdown>

| id_vol | id_passager |
|:-:|:-:|
| AI0006 | 1 |
| AI0006 | 2 |
| AI0256 | 4 |
| AI0276 | 5 |
| AI1681 | 3 |

</div>
/// caption
Table reservation
///

<div class="sl-steps" markdown>

1. Expliquer pourquoi l’attribut `id_vol` ne peut pas être une clé primaire de la table `reservation`.

    //// html | div.reponse
    Une clé primaire doit prendre des valeurs distinctes sur chaque ligne. Or plusieurs passagers peuvent réserver le même vol&nbsp;: la valeur `AI0006` apparaît deux fois dans la table `reservation`.
    ////

1. Proposer une clé primaire pour la table `reservation`.

    //// html | div.reponse
    Le couple `(id_vol, id_passager)`&nbsp;: un passager ne réserve qu’une fois un vol donné.
    ////

1. Expliquer le rôle d’une clé étrangère dans une relation.

    //// html | div.reponse
    Une clé étrangère fait référence à la clé primaire d’une autre relation&nbsp;: elle permet de lier les tables entre elles (pour des jointures) et garantit l’intégrité référentielle, c’est-à-dire que ses valeurs correspondent toujours à une ligne existante de la table référencée (par exemple, on ne peut pas réserver un vol inexistant).
    ////

1. Écrire le résultat renvoyé par la requête SQL suivante&nbsp;:

    ```sql
    SELECT id_vol
    FROM vol
    WHERE aeroport_arr = 'CDG';
    ```

    //// html | div.reponse
    Les vols à destination de Paris CDG&nbsp;:

    /// html | div.center-table

    | id_vol |
    |:-:|
    | AI0015 |
    | AI0258 |
    | AI0292 |

    ///
    ////

1. Écrire une requête SQL qui donne les noms des villes qui sont destination d’un vol au départ de l’aéroport CDG.

    //// html | div.reponse
    ```sql
    SELECT aeroport.ville
    FROM vol
    JOIN aeroport ON vol.aeroport_arr = aeroport.id_aeroport
    WHERE vol.aeroport_dep = 'CDG';
    ```

    On obtient Washington, Sydney et Tokyo.
    ////

</div>

La compagnie *AirInfo* envisage de récompenser la fidélité de ses usagers en tenant compte de la distance totale qu’ils parcourent sur leurs lignes. Ainsi, à chaque nouvelle réservation, la table `passager` doit être mise à jour&nbsp;: si l’usager avait déjà parcouru une distance totale $d_{\text{totale}}$, puis réserve un vol d’une distance $d_{\text{vol}}$, l’attribut `d_totale` est modifié en prenant pour nouvelle valeur $d_{\text{totale}} + d_{\text{vol}}$.

<div class="sl-steps" start="6" markdown>

1. La passagère d’identifiant 5 a déjà parcouru 10 milliers de kilomètres. Elle réserve un vol de Washington (IAD) à Paris (CDG), d’une distance de 6 milliers de kilomètres.

    Écrire la requête permettant de mettre à jour la table `passager`.

    //// html | div.reponse
    ```sql
    UPDATE passager
    SET d_totale = d_totale + 6
    WHERE id_passager = 5;
    ```

    (On peut aussi écrire directement `SET d_totale = 16`.)
    ////

</div>

La compagnie aérienne offre maintenant la possibilité de relier Paris CDG à Montréal YUL (Canada) par un vol de 6 milliers de kilomètres. Afin de prendre en compte ce nouveau trajet dans la base de données, on souhaite l’ajouter dans la table `vol` dont la clé primaire est `id_vol`. On propose, de manière incorrecte, la requête d’insertion ci-après&nbsp;:

```sql
INSERT INTO vol
VALUES ('AI0256', 'CDG', 'YUL', 6);
```

<div class="sl-steps" start="7" markdown>

1. Proposer, en justifiant, une correction relative à l’erreur commise.

    //// html | div.reponse
    L’identifiant `AI0256` est déjà utilisé par le vol CDG → SYD. Comme `id_vol` est la clé primaire, deux vols ne peuvent pas avoir le même identifiant&nbsp;: l’insertion viole la contrainte d’unicité. Il faut choisir un identifiant inutilisé, par exemple&nbsp;:

    ```sql
    INSERT INTO vol
    VALUES ('AI0300', 'CDG', 'YUL', 6);
    ```
    ////

</div>

### Partie B

Dans cette partie, on considère les villes suivantes&nbsp;: Washington (W)&nbsp;; Paris (P)&nbsp;; Berlin (B)&nbsp;; Tokyo (T)&nbsp;; Sydney (S).

Les distances des vols entre ces villes, exprimées en milliers de kilomètres, sont les suivantes&nbsp;:

* Washington - Paris&nbsp;: 6&nbsp;;
* Washington - Berlin&nbsp;: 7&nbsp;;
* Paris - Berlin&nbsp;: 1&nbsp;;
* Paris - Tokyo&nbsp;: 10&nbsp;;
* Paris - Sydney&nbsp;: 17&nbsp;;
* Berlin - Tokyo&nbsp;: 9&nbsp;;
* Tokyo - Sydney&nbsp;: 8.

La compagnie *AirInfo* propose certains de ces vols. Son réseau aérien est représenté par le graphe pondéré non orienté de la Figure 1 dans lequel&nbsp;:

* chaque ville est représentée par un sommet&nbsp;;
* chaque vol direct entre deux villes est représenté par une arête.

Le nombre indiqué sur chaque arête est appelé poids&nbsp;: il représente la distance entre deux villes. Cette distance est la même dans un sens ou dans l’autre.

![](assets/25-NSIJ2AN1-3.1.svg){ .center-img }
/// caption
Figure 1. Graphe non orienté pondéré correspondant au réseau aérien de la compagnie *AirInfo*.
///

On choisit de représenter ce graphe en Python à l’aide d’un dictionnaire dans lequel chaque clé est un sommet du graphe et la valeur associée à cette clé est elle-même un dictionnaire, dont les clés sont les villes voisines et les valeurs sont les distances correspondantes.

Le dictionnaire associé au graphe, représenté par la Figure 1, est donné ci-après.

```python linenums="1"
graphe_airinfo = {
    'W': {'P': 6},
    'P': {'W': 6, 'T': 10, 'S': 17},
    'B': {'T': 9},
    'T': {'B': 9, 'P': 10, 'S': 8},
    'S': {'P': 17, 'T': 8}
}
```

<div class="sl-steps" start="8" markdown>

1. Déterminer la valeur de l’expression `#!py graphe_airinfo['T']['P']`.

    //// html | div.reponse
    C’est la distance entre Tokyo et Paris&nbsp;: **10**.
    ////

1. Écrire le code d’une fonction Python `vol_direct` permettant de déterminer s’il existe une liaison directe entre deux villes. Cette fonction prend en paramètres un dictionnaire `graphe` représentant le graphe, et deux clés du dictionnaire `ville1` et `ville2` représentant deux villes, et renvoie `True` si une telle liaison entre les villes `ville1` et `ville2` existe, c’est-à-dire si les deux sommets `ville1` et `ville2` sont reliés dans le graphe `graphe` par une arête, `False` sinon.

    Exemples&nbsp;:

    ```pycon
    >>> vol_direct(graphe_airinfo, 'T', 'B')
    True
    >>> vol_direct(graphe_airinfo, 'W', 'B')
    False
    ```

    //// html | div.reponse
    ```python
    def vol_direct(graphe, ville1, ville2):
        return ville2 in graphe[ville1]
    ```
    ////

</div>

Afin de limiter leurs empreintes carbone, les voyageurs demandent fréquemment aux compagnies aériennes de déterminer, à partir d’une ville donnée, la liste des villes qu’il est possible d’atteindre par un vol direct tout en ne dépassant pas une certaine distance.

<div class="sl-steps" start="10" markdown>

1. Écrire le code d’une fonction Python `liste_villes_proches` qui permet de répondre à la demande des voyageurs. Cette fonction prend en paramètres un dictionnaire `graphe` représentant le graphe, une clé du dictionnaire `ville` et un entier `d_max` représentant une distance et renvoie la liste des villes reliées à `ville` par une arête dans `graphe` dont le poids est au plus égal à `d_max`.

    Exemples&nbsp;:

    ```pycon
    >>> liste_villes_proches(graphe_airinfo, 'T', 7)
    []
    >>> liste_villes_proches(graphe_airinfo, 'T', 9)
    ['B', 'S']
    ```

    //// html | div.reponse
    ```python
    def liste_villes_proches(graphe, ville, d_max):
        proches = []
        for voisine, distance in graphe[ville].items():
            if distance <= d_max:
                proches.append(voisine)
        return proches
    ```
    ////

</div>

La compagnie aérienne *Droidevant*, concurrente de la compagnie *AirInfo*, assure des liaisons différentes. Son réseau aérien peut également être représenté par un graphe dont le dictionnaire correspondant en Python est donné ci-après.

```python linenums="1"
graphe_droidevant = {
    'W': {'P': 6, 'B': 7},
    'P': {'W': 6, 'B': 1},
    'B': {'W': 7, 'P': 1},
    'T': {'S': 8},
    'S': {'T': 8}
}
```

<div class="sl-steps" start="11" markdown>

1. Dessiner, en indiquant le poids sur chaque arête, le graphe représentant le réseau aérien de la compagnie *Droidevant*.

    //// html | div.reponse
    ![](assets/25-NSIJ2AN1-3.1C.svg){ .center-img }
    ////

</div>

On dit qu’un graphe est connexe s’il existe un chemin entre chaque paire de sommets, autrement dit, si pour tout sommet s1 et pour tout sommet s2, il existe un chemin entre s1 et s2 dans le graphe.

<div class="sl-steps" start="12" markdown>

1. Indiquer, parmi les deux propositions suivantes, celle qui est correcte&nbsp;:

    * Proposition A&nbsp;: le graphe de la compagnie *AirInfo* est connexe&nbsp;;
    * Proposition B&nbsp;: le graphe de la compagnie *Droidevant* est connexe.

    //// html | div.reponse
    **Proposition A**. Dans le graphe d’*AirInfo*, tous les sommets sont reliés (W – P – T – B et T – S). Celui de *Droidevant* comporte deux parties séparées&nbsp;: {W, P, B} et {T, S}&nbsp;; il n’y a par exemple aucun chemin de W à T.
    ////

</div>

On peut adapter un algorithme de parcours de graphe pour déterminer si un graphe est connexe.

On considère la fonction `parcours` qui permet d’explorer les villes d’un graphe accessibles à partir d’une ville donnée et qui prend en paramètres&nbsp;:

* `graphe`&nbsp;: un dictionnaire représentant le graphe&nbsp;;
* `visitees`&nbsp;: une liste des villes déjà visitées&nbsp;;
* `ville`&nbsp;: la ville actuelle à partir de laquelle on effectue l’exploration.

```python linenums="1"
def parcours(graphe, visitees, ville):
    """Parcours d'un graphe à partir d'une ville non
    visitée, en ayant déjà visité un certain nombre de
    villes.
    """
    # Marque la ville comme visitée
    visitees.append(ville)
    # Parcourt les voisines de la ville
    for voisine in graphe[ville]:
        if voisine not in visitees:
            # Explore depuis les voisines non visitées
            parcours(graphe, visitees, voisine)
```

<div class="sl-steps" start="13" markdown>

1. Expliquer en quoi la fonction `parcours` est une fonction récursive.

    //// html | div.reponse
    La fonction `parcours` s’appelle elle-même (ligne 12), pour explorer chaque voisine non encore visitée.
    ////

1. Déterminer le contenu des variables `visitees1` et `visitees2` après l’exécution des lignes de code données ci-après.

    ```python linenums="1"
    visitees1 = []
    parcours(graphe_airinfo, visitees1, 'W')

    visitees2 = []
    parcours(graphe_droidevant, visitees2, 'W')
    ```

    //// html | div.reponse
    * Dans `graphe_airinfo`&nbsp;: W, puis sa seule voisine P, puis la première voisine non visitée de P, T, puis B (voisine de T), puis, de retour en T, S&nbsp;: `#!py visitees1 = ['W', 'P', 'T', 'B', 'S']`.
    * Dans `graphe_droidevant`&nbsp;: W, P, puis B (voisine de P)&nbsp;; T et S ne sont pas accessibles&nbsp;: `#!py visitees2 = ['W', 'P', 'B']`.
    ////

1. Indiquer, parmi les propositions suivantes, laquelle correspond au type de parcours effectué par la fonction `parcours`&nbsp;:

    * Proposition A&nbsp;: un parcours en largeur&nbsp;;
    * Proposition B&nbsp;: un parcours en grandeur&nbsp;;
    * Proposition C&nbsp;: un parcours en profondeur.

    //// html | div.reponse
    **Proposition C**&nbsp;: un parcours en profondeur (on explore entièrement depuis une voisine avant de passer à la suivante).
    ////

</div>

On cherche à écrire une fonction `est_connexe` qui prend en paramètre un graphe, représenté à l’aide d’un dictionnaire de dictionnaires de voisins, et qui renvoie `True` si le graphe est connexe, `False` sinon.

On admet disposer d’une fonction `ville_arbitraire` qui renvoie un sommet arbitraire d’un graphe.

Par exemple, `#!py ville_arbitraire(graphe_airinfo)` pourrait renvoyer `'T'` ou n’importe quel autre sommet.

On considère le code de la fonction Python incomplet suivant&nbsp;:

```python linenums="1"
def est_connexe(graphe):
    """Vérifie si un graphe est connexe."""
    depart = ville_arbitraire(graphe)
    visitees = ...
    parcours(graphe, visitees, depart)
    return ...
```

<div class="sl-steps" start="16" markdown>

1. Recopier et compléter les lignes 4 et 6 du code de la fonction `est_connexe`. On pourra, si nécessaire, ajouter de nouvelles lignes.

    //// html | div.reponse
    Le graphe est connexe si le parcours depuis un sommet atteint tous les sommets&nbsp;:

    ```python linenums="1" hl_lines="4 6"
    def est_connexe(graphe):
        """Vérifie si un graphe est connexe."""
        depart = ville_arbitraire(graphe)
        visitees = []
        parcours(graphe, visitees, depart)
        return len(visitees) == len(graphe)
    ```
    ////

</div>

On considère maintenant le code de la fonction, donné ci-après, `mystere`, qui prend en paramètres&nbsp;:

* `graphe`, un dictionnaire représentant un graphe&nbsp;;
* `ville`, une clé du dictionnaire `graphe` représentant une ville de départ&nbsp;;
* `chemin`, une liste de clés représentant les villes&nbsp;;
* `cout`, un entier représentant une distance&nbsp;;
* `arrivee`, une clé du dictionnaire `graphe` représentant une ville d’arrivée.

```python linenums="1"
def mystere(graphe, ville, chemin, cout, arrivee):
    # Ajoute la ville actuelle au chemin
    chemin = chemin + [ville]
    if ville == arrivee:
        # Affiche le chemin et son coût total
        print(chemin, cout)
    # Parcourt les villes voisines et leurs poids
    for voisine, poids in graphe[ville].items():
        # Vérifie que la ville n'est pas déjà visitée
        if voisine not in chemin:
            mystere(graphe, voisine, chemin, cout + poids, arrivee)
```

<div class="sl-steps" start="17" markdown>

1. Déterminer les affichages produits lors de l’exécution de l’appel suivant&nbsp;:

    ```python
    mystere(graphe_airinfo, 'W', [], 0, 'B')
    ```

    //// html | div.reponse
    Depuis W on va en P (6), puis on essaie T (16) qui mène à B (25), puis S (23) qui mène à T (31) puis B (40)&nbsp;:

    ```text
    ['W', 'P', 'T', 'B'] 25
    ['W', 'P', 'S', 'T', 'B'] 40
    ```
    ////

1. Expliquer, de manière générale, ce que réalise l’appel `#!py mystere(graphe, ville, [], 0, arrivee)` pour un graphe `graphe` et deux villes `ville` et `arrivee`.

    //// html | div.reponse
    Il affiche tous les chemins élémentaires (sans passer deux fois par la même ville) allant de `ville` à `arrivee`, chacun accompagné de sa longueur totale (somme des poids des arêtes empruntées).
    ////

</div>
