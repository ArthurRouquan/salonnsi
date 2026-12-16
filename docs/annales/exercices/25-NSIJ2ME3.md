---
hide:
  - navigation
---

[:lucide-arrow-left: Retour aux sujets](../index.md#sujets-2025){ .retour }

# Sujet 2025 Métropole Jour 2 (remplacement)

/// html | div.pdf-links
[:lucide-file-down: Sujet complet](../pdfs/25-NSIJ2ME3.pdf){ download="25-NSIJ2ME3.pdf" }
[:lucide-file-down: Exercice 1](../pdfs/25-NSIJ2ME3-1.pdf){ download="25-NSIJ2ME3-1.pdf" }
[:lucide-file-down: Exercice 2](../pdfs/25-NSIJ2ME3-2.pdf){ download="25-NSIJ2ME3-2.pdf" }
[:lucide-file-down: Exercice 3](../pdfs/25-NSIJ2ME3-3.pdf){ download="25-NSIJ2ME3-3.pdf" }
///


## Exercice 1 – Chiffrement de Playfair

*Cet exercice porte sur la programmation Python et la cryptographie.*

Le chiffrement Playfair, popularisé par Lord Playfair et utilisé par l’armée britannique durant les guerres du XX^e^ siècle, est basé sur le chiffrement de paires de lettres (appelées digrammes).

### Partie A&nbsp;: la clef de chiffrement

Ce chiffrement utilise un tableau de 5×5 lettres contenant un mot clef. On remplit le tableau avec les lettres du mot clef (sans doublons), puis on le complète avec les lettres restantes de l’alphabet (sans la lettre W) dans leur ordre alphabétique. Une lettre n’apparait qu’une seule fois dans le tableau.

Par exemple, si on choisit comme clef le mot PLAYFAIR, le carré de chiffrement obtenu est le suivant&nbsp;:

![](assets/25-NSIJ2ME3-1.1.svg){ .center-img }
/// caption
Figure 1. Carré de chiffrement obtenu avec le mot clef PLAYFAIR.
///

On commence par les lettres de la clef (cases blanches) sans les doublons (ici le A) puis on complète le tableau (cases grisées) avec les lettres restantes de l’alphabet, dans l’ordre alphabétique.

<div class="sl-steps" markdown>

1. Donner le carré de chiffrement si la clef est `EPREUVEDENSI`.

    //// html | div.reponse
    Les lettres de la clef sans doublon sont E, P, R, U, V, D, N, S, I (9 lettres, cases blanches)&nbsp;; on complète avec A, B, C, F, G, H, J, K, L, M, O, Q, T, X, Y, Z.

    ![](assets/25-NSIJ2ME3-1.1C.svg){ .center-img }
    ////

</div>

On donne ci-dessous le code Python de la fonction `creer_liste_clef` qui prend en paramètre la clef de chiffrement et renvoie une liste contenant 25 lettres ordonnées de la façon suivante&nbsp;: d’abord les lettres de la clef choisie (sans doublon) puis les lettres de l’alphabet restantes (classées par ordre alphabétique).

```python linenums="1"
def creer_liste_clef(clef):
    """
    hypothèse : la clef ne contient pas la lettre W
    """
    deja_utilises = []
    # alphabet sans la lettre W:
    alphabet = 'ABCDEFGHIJKLMNOPQRSTUVXYZ'
    for i in range(len(clef)):
        if not (clef[i] in deja_utilises):
            deja_utilises.append(clef[i])
    for lettre in alphabet:
        if not lettre in deja_utilises:
            deja_utilises.append(lettre)
    return deja_utilises
```

Exemple&nbsp;:

```pycon
>>> creer_liste_clef('PLAYFAIR')
['P', 'L', 'A', 'Y', 'F', 'I', 'R', 'B', 'C', 'D', 'E',
'G', 'H', 'J', 'K', 'M', 'N', 'O', 'Q', 'S', 'T', 'U', 'V',
'X', 'Z']
```

<div class="sl-steps" start="2" markdown>

1. Donner l’assertion à insérer en début de la fonction `creer_liste_clef` afin de s’assurer que l’hypothèse sur la clef soit respectée.

    //// html | div.reponse
    ```python
    assert 'W' not in clef, "la clef ne doit pas contenir la lettre W"
    ```
    ////

</div>

On donne ci-dessous le code incomplet de la fonction `creer_carre` qui prend en paramètre la liste créée par la fonction `creer_liste_clef` et renvoie le carré de chiffrement.

```python linenums="1"
def creer_carre(liste_clef):
    carre = [[0 for i in range(5)] for j in range(5)]
    for i in range(25):
        carre[...][...] = liste_clef[i]
    return carre
```

Exemple&nbsp;:

```pycon
>>> creer_carre(creer_liste_clef('PLAYFAIR'))
[['P', 'L', 'A', 'Y', 'F'], ['I', 'R', 'B', 'C', 'D'],
['E', 'G', 'H', 'J', 'K'], ['M', 'N', 'O', 'Q', 'S'], ['T',
'U', 'V', 'X', 'Z']]
```

<div class="sl-steps" start="3" markdown>

1. Recopier et compléter la ligne 4 du code de cette fonction `creer_carre`, en utilisant les opérateurs `%` (reste de la division entière) et `//` (division entière).

    //// html | div.reponse
    La lettre d’indice `i` se trouve sur la ligne `i // 5` et dans la colonne `i % 5`&nbsp;:

    ```python linenums="4"
            carre[i // 5][i % 5] = liste_clef[i]
    ```
    ////

</div>

### Partie B&nbsp;: chiffrer un message

Le chiffrement d’un message se fait en deux étapes&nbsp;:

* 1^ère^ étape&nbsp;: on découpe le message en digrammes (paires de lettres)&nbsp;;
* 2^ème^ étape&nbsp;: on chiffre chacun des digrammes avec le carré de chiffrement.

Pour découper le message en digrammes, on prend les lettres deux par deux en tenant compte de deux cas particuliers&nbsp;:

* si les deux lettres sont identiques, on ajoute un `'X'` après la première lettre et on poursuit le découpage deux à deux à partir de la deuxième lettre&nbsp;;
* s’il ne reste qu’une seule lettre, on forme une dernière paire en lui ajoutant la lettre `'X'`.

Par exemple, le découpage de `'BACCALAUREAT'` donnera `'BA'`, `'CX'`, `'CA'`, `'LA'`, `'UR'`, `'EA'`, `'TX'`.

Le chiffrement d’un message se fait ensuite en chiffrant chaque digramme (paire de lettres), de la manière suivante&nbsp;:

* si les lettres du digramme se trouvent sur la même ligne du carré de chiffrement, il faut les remplacer par celles se trouvant immédiatement à leur droite (en bouclant sur la gauche si le bord est atteint)&nbsp;;
* si les lettres apparaissent sur la même colonne du carré de chiffrement, les remplacer par celles qui sont juste en dessous (en bouclant par le haut si le bas de la table est atteint)&nbsp;;
* sinon, remplacer les lettres par celles se trouvant sur la même ligne du carré de chiffrement, mais dans le coin opposé du rectangle défini par la paire originale.

Par exemple, si le message est `'VIVELANSI'`, les digrammes sont&nbsp;: `'VI'`, `'VE'`, `'LA'`, `'NS'`, `'IX'` et leurs codages avec la clef PLAYFAIR sont&nbsp;:

<div class="center-table" markdown>

| digramme | VI | VE | LA | NS | IX |
|:-:|:-:|:-:|:-:|:-:|:-:|
| **chiffré** | TB | TH | AY | OM | CT |

</div>
/// caption
Figure 2. Chiffrement de quelques digrammes.
///

On donne ci-dessous le code incomplet de la fonction `couper_en_digrammes` qui prend en paramètre une chaine de caractères et renvoie la liste des digrammes la constituant&nbsp;:

```python linenums="1"
def couper_en_digrammes(message):
    digrammes = []
    i = 0
    while i < len(message) - 1:
        if message[i] == message[i+1]:
            digrammes.append(message[i] + 'X')
            i = i + 1
        else:
            ...
            i = i + 2
    if i == len(message) - 1: #il reste une lettre isolée
        digrammes.append(message[i] + 'X')
    return digrammes
```

<div class="sl-steps" start="4" markdown>

1. Donner le code de la ligne 9 manquante de cette fonction `couper_en_digrammes`.

    //// html | div.reponse
    ```python linenums="9"
                digrammes.append(message[i] + message[i+1])
    ```
    ////

1. Donner le résultat de l’appel `#!py couper_en_digrammes('BONJOUR')`.

    //// html | div.reponse
    Les lettres sont prises deux par deux (aucune paire de lettres identiques) et il reste le R isolé&nbsp;:

    ```pycon
    >>> couper_en_digrammes('BONJOUR')
    ['BO', 'NJ', 'OU', 'RX']
    ```
    ////

1. Donner le chiffrement du message BONJOUR avec le carré de chiffrement PLAYFAIR donné en Figure 1.

    //// html | div.reponse
    * `BO`&nbsp;: B et O sont dans la même colonne (colonne 2)&nbsp;: on prend les lettres en dessous, H et V&nbsp;→ `HV`&nbsp;;
    * `NJ`&nbsp;: N (ligne 3, colonne 1) et J (ligne 2, colonne 3) forment un rectangle&nbsp;: N devient Q (ligne 3, colonne 3) et J devient G (ligne 2, colonne 1)&nbsp;→ `QG`&nbsp;;
    * `OU`&nbsp;: O (3, 2) et U (4, 1)&nbsp;: O devient N (3, 1) et U devient V (4, 2)&nbsp;→ `NV`&nbsp;;
    * `RX`&nbsp;: R (1, 1) et X (4, 3)&nbsp;: R devient C (1, 3) et X devient U (4, 1)&nbsp;→ `CU`.

    Le message chiffré est **HVQGNVCU**.
    ////

1. Donner le code Python de la fonction `ligne_colonne` qui prend en paramètres une lettre et le carré de chiffrement créé par la fonction `creer_carre`, et qui renvoie les coordonnées de la lettre dans le carré de chiffrement.

    Exemple (avec le carré de chiffrement de la Figure 1)&nbsp;:

    ```pycon
    >>> ligne_colonne('A', carre)
    (0, 2)
    >>> ligne_colonne('N', carre)
    (3, 1)
    ```

    //// html | div.reponse
    ```python
    def ligne_colonne(lettre, carre):
        for i in range(5):
            for j in range(5):
                if carre[i][j] == lettre:
                    return (i, j)
    ```
    ////

1. Donner le code Python de la fonction `sur_la_meme_ligne` qui prend en paramètres un digramme et le carré de chiffrement créé par la fonction `creer_carre`, et qui renvoie `True` si les deux lettres du digramme sont sur la même ligne, ou `False` sinon.

    Exemple (avec le carré de chiffrement de la Figure 1)&nbsp;:

    ```pycon
    >>> sur_la_meme_ligne('RT', carre)
    False
    >>> sur_la_meme_ligne('PL', carre)
    True
    ```

    //// html | div.reponse
    ```python
    def sur_la_meme_ligne(digramme, carre):
        i1, j1 = ligne_colonne(digramme[0], carre)
        i2, j2 = ligne_colonne(digramme[1], carre)
        return i1 == i2
    ```
    ////

</div>

On dispose pour la suite de la fonction `sur_la_meme_colonne`, similaire à `sur_la_meme_ligne` mais en colonne.

Voici le code incomplet de la fonction `chiffrer_digramme` qui prend en paramètres le carré de chiffrement et un digramme, et qui renvoie le digramme chiffré correspondant&nbsp;:

```python linenums="1"
def chiffrer_digramme(digramme, carre):
    lettre1 = digramme[0]
    lettre2 = digramme[1]
    i1, j1 = ligne_colonne(lettre1, carre)
    i2, j2 = ligne_colonne(lettre2, carre)
    if sur_la_meme_ligne(digramme, carre):
        digramme_chiffre = carre[i1][(j1 + 1)%5] + carre[i2][(j2 + 1)%5]
    elif sur_la_meme_colonne(digramme, carre):
        digramme_chiffre = ...
    else:
        digramme_chiffre = ...
    return digramme_chiffre
```

<div class="sl-steps" start="9" markdown>

1. Donner le code complet des lignes 9 et 11 de cette fonction `chiffrer_digramme`.

    //// html | div.reponse
    Dans la même colonne, on descend d’une ligne (en bouclant)&nbsp;; sinon, chaque lettre garde sa ligne et prend la colonne de l’autre lettre&nbsp;:

    ```python linenums="9"
            digramme_chiffre = carre[(i1 + 1)%5][j1] + carre[(i2 + 1)%5][j2]
    ```

    ```python linenums="11"
            digramme_chiffre = carre[i1][j2] + carre[i2][j1]
    ```
    ////

1. Écrire le code python de la fonction `chiffrer_playfair` qui prend en paramètres deux chaînes de caractères `message` et `clef` correspondant au message à chiffrer et au mot-clef choisi, et qui renvoie le message chiffré, en utilisant les fonctions déjà écrites précédemment.

    Exemple&nbsp;:

    ```pycon
    >>> chiffrer_playfair('VIVELANSI', 'PLAYFAIR')
    'TBTHAYOMCT'
    ```

    //// html | div.reponse
    ```python
    def chiffrer_playfair(message, clef):
        carre = creer_carre(creer_liste_clef(clef))
        resultat = ''
        for digramme in couper_en_digrammes(message):
            resultat = resultat + chiffrer_digramme(digramme, carre)
        return resultat
    ```
    ////

</div>


## Exercice 2 – Permissions de fichiers

*Cet exercice porte sur les systèmes d’exploitation ainsi que sur programmation et la programmation orientée objet.*

### Partie A

<div class="sl-steps" markdown>

1. Écrire, dans un système Linux, la commande masquée en noir qui a permis d’obtenir le résultat de la Figure 1.

    ```console
    alovelace@cerebro:~$ ██████████
    total 21297
    -rw-r--r--   8 root        www-data     1257  janv. 29   2019   concat.pls
    drwxrwxr-x   2 alovelace   alovelace    4096  févr. 18   2023   graph
    -rwxrwxr--   4 root        adminsys      344  juin   13  2021   todo.txt
    -rwxrw-r--   1 alovelace   www-data      118  octo.  05  2024   verify.sh
    ```
    /// caption
    Figure 1. Capture d’écran d’un terminal Linux.
    ///

    //// html | div.reponse
    Il s’agit de la commande `ls -l`, qui liste le contenu du répertoire courant au format long (permissions, nombre de liens, propriétaire, groupe, taille, date, nom).
    ////

</div>

Dans la Figure 1, les permissions des fichiers apparaissent au début de chaque ligne et sont composées de 10 caractères. En lisant de la gauche vers la droite&nbsp;:

* le premier caractère indique la nature du fichier, `-` pour un fichier classique, `d` pour un répertoire et `l` pour un lien&nbsp;;
* ensuite, on trouve trois groupes de 3 caractères chacun, indiquant si le fichier (ou répertoire) est autorisé en lecture `r`, écriture `w` ou exécution `x`. Si la permission n’est pas accordée, le caractère est remplacé par `-`. Les 3 groupes correspondent, dans cet ordre, aux droits du propriétaire (user), du groupe (group) puis du reste des utilisateurs (other).

<div class="sl-steps" start="2" markdown>

1. Décrire les permissions que les trois types d’utilisateurs (user, group ou other) ont sur le fichier `verify.sh` d’après la Figure 1.

    //// html | div.reponse
    Les permissions de `verify.sh` sont `-rwxrw-r--`&nbsp;:

    * le propriétaire (`alovelace`) peut lire, écrire et exécuter le fichier (`rwx`)&nbsp;;
    * les membres du groupe `www-data` peuvent le lire et y écrire, mais pas l’exécuter (`rw-`)&nbsp;;
    * les autres utilisateurs peuvent seulement le lire (`r--`).
    ////

1. D’après la Figure 1, écrire la commande que l’utilisateur, propriétaire du fichier `concat.pls`, doit saisir pour supprimer ce fichier.

    //// html | div.reponse
    Le propriétaire de `concat.pls` est `root`&nbsp;; il doit saisir&nbsp;:

    ```console
    rm concat.pls
    ```
    ////

</div>

On s’intéresse à la façon de modifier les permissions d’un fichier avec la commande `chmod`. Pour cela on saisit dans un terminal la commande `man chmod`. La Figure 2 ci-après reproduit l’affichage obtenu.

```text
NOM
       chmod - Modifier les bits de comportement de fichier

SYNOPSIS
       chmod [OPTION]... MODE[,MODE]... FICHIER...
       chmod [OPTION]... MODE-OCTAL FICHIER
       chmod [OPTION]... --reference=FICHIER-R FICHIER

       Cette page de manuel documente la version GNU du programme chmod. Le
       programme chmod modifie les bits de comportement de fichier de chacun
       des fichiers indiqués, en suivant l'indication de mode, qui peut être
       une représentation symbolique des changements à effectuer, ou un nombre
       octal représentant le motif binaire des nouveaux bits de comportement.

       Le format d'un mode symbolique [ugoa...][[+-=][permissions...]...], où
       permissions vaut soit zéro, soit plusieurs lettres de l'ensemble
       rwx, soit une seule lettre de l'ensemble ugo. Plusieurs modes
       symboliques peuvent être indiqués ensemble, séparés par des virgules.

       Une combinaison des lettres ugoa contrôle la catégorie d'accès à
       modifier. Il peut s'agir de l'utilisateur possédant le fichier (u), des
       autres utilisateurs du même groupe que le fichier (g), des utilisateurs
       n'appartenant pas au groupe du fichier (o), ou de tous les utilisateurs
       (a).

       L'opérateur + ajoute à chaque fichier les bits de comportement de
       fichier spécifiés à ceux déjà existants, l'opérateur - les enlève,

       Les lettres rwx sélectionnent les bits de comportement de fichier
       des utilisateurs concernés : lecture (r), écriture (w), exécution (ou
       recherche pour les répertoires) (x).
```
/// caption
Figure 2. Extrait de la page de manuel de `chmod`.
///

<div class="sl-steps" start="4" markdown>

1. Avec les éléments de la Figure 1 et à la lecture de la documentation Figure 2, expliquer quel sera l’effet de l’instruction `chmod g-wx todo.txt`.

    //// html | div.reponse
    `g-wx` retire (`-`) les droits d’écriture (`w`) et d’exécution (`x`) aux membres du groupe (`g`) du fichier, ici le groupe `adminsys`. Les permissions de `todo.txt` passent de `-rwxrwxr--` à `-rwxr--r--`&nbsp;: les membres du groupe ne peuvent plus que lire le fichier, les droits du propriétaire et des autres sont inchangés.
    ////

</div>

### Partie B

Dans la suite de la documentation de la commande `chmod`, on peut lire l’extrait suivant.

```text
l'indication de mode, qui peut être une représentation
symbolique des changements à effectuer, ou un nombre octal
représentant le motif binaire des nouveaux bits de
comportement.
```

Cela signifie que l’on peut indiquer les permissions soit sous la forme d’une chaîne de 9 caractères composée de `-`, `r`, `w` et `x`, appelée représentation symbolique, soit sous la forme d’une valeur numérique `abc` composée de trois chiffres `a`, `b` et `c` compris entre 0 et 7 appelée représentation octale.

Le but de cette partie est d’écrire des fonctions Python permettant de passer d’une représentation symbolique à une représentation octale des permissions.

On considère une chaîne de trois caractères dont&nbsp;:

* le premier caractère est `'-'` ou `'r'`&nbsp;;
* le second caractère est `'-'` ou `'w'`&nbsp;;
* et le dernier est `'-'` ou `'x'`.

On souhaite déterminer le motif binaire de 3 bits correspondant à cette chaîne. Pour cela, on applique les règles suivantes&nbsp;:

* si le premier caractère est `'r'`, le premier bit (celui le plus à gauche), vaut 1, sinon il vaut 0&nbsp;;
* si le second caractère est `'w'`, le second bit vaut 1, sinon il vaut 0&nbsp;;
* si le dernier caractère est `'x'`, le dernier bit vaut 1, sinon il vaut 0.

<div class="sl-steps" start="5" markdown>

1. Déterminer l’écriture en base 10 du motif binaire de 3 bits correspondant à la chaîne `'rw-'`.

    //// html | div.reponse
    `'rw-'` correspond au motif binaire `110`, soit 1 × 4 + 1 × 2 + 0 × 1 = **6**.
    ////

</div>

La représentation octale associée à une représentation symbolique est obtenue en appliquant ce qui précède trois fois&nbsp;:

* les trois caractères correspondant à user donnent le chiffre de gauche&nbsp;;
* les trois suivants (correspondant à group) donnent le chiffre du milieu&nbsp;;
* les trois derniers (correspondant à other) donnent le chiffre de droite.

Par exemple, la représentation octale associée à la représentation symbolique `rwxr-xr--` est `754`.

<div class="sl-steps" start="6" markdown>

1. Écrire le code d’une fonction Python `bin_to_oct` qui prend en paramètre une chaîne de 3 caractères composée uniquement des caractères `'0'` et `'1'` et renvoie la représentation octale correspondant à ce motif binaire (le bit de poids fort étant encore à gauche).

    Exemples&nbsp;:

    ```pycon
    >>> bin_to_oct('101')
    5
    >>> bin_to_oct('011')
    3
    ```

    //// html | div.reponse
    ```python
    def bin_to_oct(motif):
        return int(motif[0]) * 4 + int(motif[1]) * 2 + int(motif[2])
    ```
    ////

1. On considère la fonction Python `mystere` qui prend en paramètre une chaîne de 9 caractères et qui renvoie une chaîne de caractères.

    ```python linenums="1"
    def mystere(chaine):
        resultat = ''
        for c in chaine:
            if c == '-':
                resultat = resultat + '0'
            else:
                resultat = resultat + '1'
        return resultat
    ```

    Déterminer ce que renvoie `#!py mystere('rw-r-xr--')`.

    //// html | div.reponse
    Chaque `'-'` est remplacé par `'0'` et chaque lettre par `'1'`&nbsp;: l’appel renvoie `#!py '110101100'`, c’est-à-dire le motif binaire de la permission.
    ////

1. On considère dans cette question qu’on dispose d’une fonction Python `symb_to_bin` qui prend en paramètre une chaîne de 9 caractères correspondant à l’écriture symbolique d’une permission et qui renvoie une chaîne de caractères correspondant au motif binaire de cette permission.

    Recopier et compléter le code de la fonction Python `symb_to_oct` donné ci-dessous, qui prend en paramètre une représentation symbolique sous la forme d’une chaîne de caractères, et qui renvoie la représentation octale correspondante sous la forme d’une chaîne de caractères. Il est possible de répondre en une ou plusieurs lignes de code.

    ```python linenums="1"
    def symb_to_oct(chaine):
        repr_bin = symb_to_bin(chaine)
        # les 3 premiers bits correspondent au propriétaire
        user = repr_bin[0] + repr_bin[1] + repr_bin[2]
        # les 3 suivants au groupe
        group = repr_bin[3] + repr_bin[4] + repr_bin[5]
        # et les 3 derniers aux autres
        other = repr_bin[6] + repr_bin[7] + repr_bin[8]
        ...
    ```

    Exemples&nbsp;:

    ```pycon
    >>> symb_to_oct('rwxrw-r--')
    '764'
    >>> symb_to_oct('rw-r--r--')
    '644'
    ```

    //// html | div.reponse
    ```python linenums="9"
        return str(bin_to_oct(user)) + str(bin_to_oct(group)) + str(bin_to_oct(other))
    ```
    ////

</div>

### Partie C

Dans cette partie, on souhaite écrire un gestionnaire de fichiers Linux. Pour cela, on modélise les fichiers en utilisant la programmation orientée objet. On dispose de la classe `Fichier` ci-dessous.

```python linenums="1"
class Fichier:
    def __init__(self, nom, poids, proprio, groupe, permission):
        self.nom = nom
        self.poids = poids            # taille en octets
        self.proprietaire = proprio   # nom du propriétaire
        self.groupe = groupe          # nom du groupe
        self.permission = permission  # représentation symbolique
```

<div class="sl-steps" start="9" markdown>

1. Instancier l’objet `mon_fichier` de la classe `Fichier` représentant un fichier nommé `concat.pls`, dont le propriétaire est `root`, le groupe est `www-data`, le poids 1257 octets et dont les permissions sont données par la représentation symbolique `'rw-r--r--'`.

    //// html | div.reponse
    ```python
    mon_fichier = Fichier('concat.pls', 1257, 'root', 'www-data', 'rw-r--r--')
    ```
    ////

1. Écrire une méthode `chown` de la classe `Fichier` qui prend en paramètre une chaîne de caractères qui correspond au nom du nouveau propriétaire et qui modifie le propriétaire du fichier.

    //// html | div.reponse
    ```python
        def chown(self, nouveau_proprio):
            self.proprietaire = nouveau_proprio
    ```
    ////

1. Écrire une fonction `get_executable` qui prend en paramètres une liste d’objets de la classe `Fichier` ainsi qu’un nom de propriétaire et qui renvoie la liste des fichiers qui appartiennent à ce propriétaire et qui sont exécutables par ce propriétaire.

    //// html | div.reponse
    Le droit d’exécution du propriétaire est le troisième caractère (indice 2) de la représentation symbolique&nbsp;:

    ```python
    def get_executable(fichiers, proprio):
        resultat = []
        for f in fichiers:
            if f.proprietaire == proprio and f.permission[2] == 'x':
                resultat.append(f)
        return resultat
    ```
    ////

</div>


## Exercice 3 – Supermarché

*Cet exercice porte principalement sur les bases de données, les graphes et la programmation de base en Python.*

Un supermarché utilise une base de données qui contient des informations sur les produits, les fournisseurs, les commandes passées et leurs détails. Le modèle relationnel de cette base est donné par le schéma ci-dessous&nbsp;:

![](assets/25-NSIJ2ME3-3.1.svg){ .center-img }
/// caption
Figure 1. Schéma relationnel de cette base.
///

Dans ce schéma, les clés primaires sont soulignées et les clés étrangères sont précédées du symbole #. Le type de chaque attribut est indiqué entre parenthèses.

On considère l’extrait de la base de données ci-dessous&nbsp;:

<div class="center-table" markdown>

| id_commande | date_commande | total_commande |
|:-:|:-:|:-:|
| 1 | 03/06/2025 | 176.00 |
| 2 | 08/12/2024 | 1150.00 |
| 3 | 21/04/2025 | 155.00 |

</div>
/// caption
Table `Commandes`
///

<div class="center-table" markdown>

| id_produit | nom | categorie | prix | quantite_stock | id_fournisseur |
|:-:|:-:|:-:|:-:|:-:|:-:|
| 1 | Yaourts blanc x 4 | Alimentaire | 2.80 | 50 | 2 |
| 2 | Lait | Alimentaire | 1.20 | 200 | 2 |
| 3 | Pain | Alimentaire | 1.50 | 100 | 4 |
| 4 | Harry Potter 1 | Livre | 15.00 | 20 | 3 |
| 5 | Jeu d’échecs | Jeux | 40.00 | 30 | 3 |
| 6 | T-shirt taille M | Vêtement | 10.00 | 80 | 1 |
| 7 | Jeans taille M | Vêtement | 25.00 | 60 | 5 |

</div>
/// caption
Table `Produits`
///

<div class="center-table" markdown>

| id_fournisseur | nom | adresse | ville | pays |
|:-:|:-:|:-:|:-:|:-:|
| 1 | Moda e stile | Via della Moda, 45 | Milano | Italie |
| 2 | Laiteries Unies | 22 Avenue des Vaches | Lisieux | France |
| 3 | Livres en Folie | 56 Boulevard des Livres | Toulouse | France |
| 4 | Boulangerie du Coin | 34 Rue du Pain | Nantes | France |
| 5 | Estilo Español | Calle de la Moda, 123 | Madrid | Espagne |

</div>
/// caption
Table `Fournisseurs`
///

<div class="center-table" markdown>

| id_details | id_commande | id_produit | quantite | prix_unitaire |
|:-:|:-:|:-:|:-:|:-:|
| 1 | 1 | 1 | 20 | 2.80 |
| 2 | 1 | 2 | 100 | 1.20 |
| 3 | 2 | 6 | 40 | 10.00 |
| 4 | 2 | 7 | 30 | 25.00 |
| 5 | 3 | 5 | 2 | 40.00 |
| 6 | 3 | 4 | 5 | 15.00 |

</div>
/// caption
Table `Details`
///

L’énoncé de cet exercice utilise tout ou une partie des mots clefs du langage SQL suivants&nbsp;: `SELECT`, `DISTINCT`, `FROM`, `WHERE`, `JOIN … ON`, `UPDATE … SET`, `DELETE`, `INSERT INTO … VALUES`.

Avant de mettre en vente un nouveau produit, il faut le créer dans la base.

<div class="sl-steps" markdown>

1. Écrire une requête SQL permettant d’ajouter le produit croissant référencé dans la base sous le numéro 10. Il est vendu au prix unitaire de 0,90&nbsp;€. Le magasin se fournit, pour ce produit, auprès de Boulangerie du Coin.

    //// html | div.reponse
    Boulangerie du Coin a pour identifiant 4. La quantité en stock n’étant pas précisée, on peut la fixer à 0 (ou ne renseigner que les attributs connus)&nbsp;:

    ```sql
    INSERT INTO Produits
    VALUES (10, 'Croissant', 'Alimentaire', 0.90, 0, 4);
    ```
    ////

</div>

Le fournisseur Livres en Folie a changé d’entrepôt. Il se trouve maintenant au 78 Rue des Jeux à Elbeuf (France).

<div class="sl-steps" start="2" markdown>

1. Écrire la requête SQL permettant de mettre à jour la base de données.

    //// html | div.reponse
    ```sql
    UPDATE Fournisseurs
    SET adresse = '78 Rue des Jeux', ville = 'Elbeuf', pays = 'France'
    WHERE id_fournisseur = 3;
    ```
    ////

1. Décrire le résultat obtenu avec la requête SQL ci-dessous&nbsp;:

    ```sql
    SELECT nom
    FROM Produits
    WHERE categorie = 'Alimentaire' ;
    ```

    //// html | div.reponse
    La requête affiche le nom des produits de la catégorie Alimentaire&nbsp;: «&nbsp;Yaourts blanc x 4&nbsp;», «&nbsp;Lait&nbsp;» et «&nbsp;Pain&nbsp;».
    ////

1. Écrire une requête SQL permettant d’afficher les détails des commandes passées ayant un total de commande supérieur ou égal à 1000&nbsp;€.

    //// html | div.reponse
    ```sql
    SELECT Details.*
    FROM Details
    JOIN Commandes ON Details.id_commande = Commandes.id_commande
    WHERE Commandes.total_commande >= 1000;
    ```

    Seule la commande 2 est concernée&nbsp;: on obtient les lignes 3 et 4 de la table `Details`.
    ////

1. Écrire une requête SQL permettant d’afficher le nom des fournisseurs basés en Espagne ou en Italie.

    //// html | div.reponse
    ```sql
    SELECT nom
    FROM Fournisseurs
    WHERE pays = 'Espagne' OR pays = 'Italie';
    ```
    ////

1. Écrire une requête SQL qui permet d’afficher le nom de tous les fournisseurs qui ont vendu des produits alimentaires.

    //// html | div.reponse
    ```sql
    SELECT DISTINCT Fournisseurs.nom
    FROM Fournisseurs
    JOIN Produits ON Produits.id_fournisseur = Fournisseurs.id_fournisseur
    WHERE Produits.categorie = 'Alimentaire';
    ```

    On obtient Laiteries Unies et Boulangerie du Coin (`DISTINCT` évite d’afficher deux fois Laiteries Unies).
    ////

1. Écrire une requête SQL permettant d’afficher le numéro et la date des commandes ainsi que le nom des fournisseurs où des produits de catégories Vêtement ont été commandés.

    //// html | div.reponse
    ```sql
    SELECT Commandes.id_commande, Commandes.date_commande, Fournisseurs.nom
    FROM Commandes
    JOIN Details ON Details.id_commande = Commandes.id_commande
    JOIN Produits ON Produits.id_produit = Details.id_produit
    JOIN Fournisseurs ON Fournisseurs.id_fournisseur = Produits.id_fournisseur
    WHERE Produits.categorie = 'Vêtement';
    ```

    On obtient la commande 2 du 08/12/2024, avec les fournisseurs Moda e stile et Estilo Español.
    ////

</div>

Un fournisseur, dont l’entrepôt est situé à Toulouse, approvisionne différents supermarchés à travers la France, notamment dans les villes de Bordeaux, Calais, Lyon, Marseille, Nantes, Paris et Strasbourg.

On utilise un graphe dont les sommets sont les initiales des villes où se situent les supermarchés et l’entrepôt du fournisseur. Les arêtes sont pondérées avec les distances en kilomètres entre les villes.

![](assets/25-NSIJ2ME3-3.2.svg){ .center-img }
/// caption
Figure 2. Graphe représentant le réseau routier.
///

<div class="sl-steps" start="8" markdown>

1. Déterminer le plus court chemin (en termes de distance) entre Toulouse et Calais.

    //// html | div.reponse
    En appliquant l’algorithme de Dijkstra depuis T&nbsp;: B à 250, M à 400, L à 405, N à 250 + 340 = 590 (moins que 405 + 600), P à 405 + 465 = 870 (moins que 590 + 385 = 975), S à 405 + 470 = 875 et enfin C à 590 + 550 = 1140 (moins que 870 + 300 = 1170 et 875 + 600 = 1475).

    Le plus court chemin est **T → B → N → C**, de longueur 1140&nbsp;km.

    ![](assets/25-NSIJ2ME3-3.2C.svg){ .center-img }
    ////

1. Écrire la liste des sommets dans l’ordre d’un parcours en profondeur à partir de Calais (les sommets sont toujours pris dans l’ordre alphabétique s’il y a un choix à faire).

    //// html | div.reponse
    On part de C, on va en N (premier voisin), puis B, T, L, M&nbsp;; M n’a plus de voisin non visité, on revient en L d’où l’on visite P, puis S.

    Ordre&nbsp;: **C, N, B, T, L, M, P, S**.
    ////

1. Écrire la liste des sommets dans l’ordre d’un parcours en largeur à partir de Calais (les sommets sont toujours pris dans l’ordre alphabétique s’il y a un choix à faire).

    //// html | div.reponse
    Voisins de C&nbsp;: N, P, S&nbsp;; puis voisins non visités de N&nbsp;: B, L&nbsp;; P et S n’apportent rien de nouveau&nbsp;; voisin de B&nbsp;: T&nbsp;; voisin de L&nbsp;: M.

    Ordre&nbsp;: **C, N, P, S, B, L, T, M**.
    ////

</div>

Pour implémenter ce graphe, on utilise le dictionnaire en Python ci-dessous&nbsp;:

```python
graphe = {'Paris': {'Strasbourg': 490, 'Lyon': 465,
                    'Nantes': 385, 'Calais': 300},
          'Strasbourg': {'Paris': 490, 'Lyon': 470,
                         'Calais': 600},
          'Lyon': {'Paris': 465, 'Strasbourg': 470,
                   'Toulouse': 405, 'Nantes': 600},
          'Nantes': {'Paris': 385, 'Lyon': 600,
                     'Bordeaux': 340, 'Calais': 550},
          'Calais': {'Paris': 300, 'Strasbourg': 600,
                     'Nantes': 550},
          'Toulouse': {'Lyon': 405, 'Bordeaux': 250,
                       'Marseille': 400},
          'Marseille': {'Toulouse': 400},
          'Bordeaux': {'Nantes': 340, 'Toulouse': 250}
}
```

Dans cette implémentation, il manque la route entre Lyon et Marseille.

<div class="sl-steps" start="11" markdown>

1. Écrire les instructions permettant d’ajouter dans le dictionnaire `graphe` la route entre les villes de Lyon et Marseille sachant que la distance les séparant est de 315&nbsp;km.

    //// html | div.reponse
    Le graphe n’est pas orienté&nbsp;: il faut ajouter l’arête dans les deux sens.

    ```python
    graphe['Lyon']['Marseille'] = 315
    graphe['Marseille']['Lyon'] = 315
    ```
    ////

1. Écrire une fonction `distance` qui prend en paramètres le dictionnaire `graphe` et deux villes (de type `str`) et qui renvoie la distance entre ces deux villes si elles sont adjacentes, ou `None` sinon.

    //// html | div.reponse
    ```python
    def distance(graphe, ville1, ville2):
        if ville2 in graphe[ville1]:
            return graphe[ville1][ville2]
        return None
    ```
    ////

</div>

Pour déterminer le chemin entre deux villes quelconques (s’il en existe un) dans le dictionnaire `graphe`, on utilise la fonction `trouver_chemin(graphe, ville_depart, ville_destination)` qui renvoie la liste des villes parcourues. On suppose que cette fonction est codée en Python.

<div class="sl-steps" start="13" markdown>

1. Écrire une fonction `distance_totale` qui prend en paramètre le dictionnaire `graphe` et deux villes (de type `str`) et qui renvoie la distance entre ces deux villes s’il existe un chemin entre elles sinon elle retourne `None`.

    //// html | div.reponse
    On additionne les distances entre deux villes consécutives du chemin (on suppose que `trouver_chemin` renvoie `None` ou une liste vide s’il n’y a pas de chemin)&nbsp;:

    ```python
    def distance_totale(graphe, ville1, ville2):
        chemin = trouver_chemin(graphe, ville1, ville2)
        if chemin is None or len(chemin) == 0:
            return None
        total = 0
        for i in range(len(chemin) - 1):
            total = total + distance(graphe, chemin[i], chemin[i+1])
        return total
    ```
    ////

</div>

On décide désormais de prendre en compte le temps nécessaire pour parcourir les distances entre les villes.

Ainsi les arêtes du graphe sont pondérées à l’aide d’une liste contenant la distance (en km arrondie à l’unité) et la durée (en heure arrondie à deux décimales) nécessaire pour effectuer le trajet entre les deux villes.

Exemple&nbsp;:

```pycon
>>> graphe['Paris']
{'Strasbourg': [490, 6.37], 'Lyon': [465, 5.58], 'Nantes':
[385, 3.47], 'Calais': [300, 3.3]}
```

<div class="sl-steps" start="14" markdown>

1. À partir de l’exemple précédent, déterminer la valeur de `#!py graphe['Paris']['Nantes'][1]`.

    //// html | div.reponse
    `#!py graphe['Paris']['Nantes']` vaut `#!py [385, 3.47]`&nbsp;; l’élément d’indice 1 est la durée&nbsp;: **3.47**.
    ////

</div>

La fonction `ratio_duree_distance` ci-dessous prend en paramètre le dictionnaire `graphe`. Elle permet de calculer le ratio durée/distance pour toutes les arêtes du graphe et de l’ajouter à la pondération de chaque arête&nbsp;:

```python linenums="1"
def ratio_duree_distance(graphe):
    for ville, connexions in ...:
        for destination, valeurs in ...:
            distance, duree = ...
            ratio = ...
            graphe[ville][destination].append(...)
    return graphe
```

Grâce à cette fonction, on obtient la mise à jour du dictionnaire `graphe`&nbsp;:

```python
graphe = {'Paris': {'Strasbourg': [490, 6.37, 0.013],
                    'Lyon': [465, 5.58, 0.012],
                    'Nantes': [385, 3.47, 0.009],
                    'Calais': [300, 3.3, 0.011]},
          'Strasbourg': {'Paris': [490, 6.37, 0.013],
                         'Lyon': [470, 4.23, 0.009],
                         'Calais': [600, 9.0, 0.015]},
          'Lyon': {'Paris': [465, 5.58, 0.012],
                   'Strasbourg': [470, 4.23, 0.009],
                   'Toulouse': [405, 4.86, 0.012],
                   'Marseille': [315, 2.84, 0.009],
                   'Nantes': [600, 7.2, 0.012]},
          'Nantes': {'Paris': [385, 3.47, 0.009],
                     'Lyon': [600, 7.2, 0.012],
                     'Bordeaux': [340, 4.08, 0.012],
                     'Calais': [550, 8.25, 0.015]},
          'Calais': {'Paris': [300, 3.3, 0.011],
                     'Strasbourg': [600, 9.0, 0.015],
                     'Nantes': [550, 8.25, 0.015]},
          'Toulouse': {'Lyon': [405, 4.86, 0.012],
                       'Bordeaux': [250, 2.5, 0.010],
                       'Marseille': [400, 6.0, 0.015]},
          'Marseille': {'Lyon': [315, 2.84, 0.009],
                        'Toulouse': [400, 6.0, 0.015]},
          'Bordeaux': {'Nantes': [340, 4.08, 0.012],
                       'Toulouse': [250, 2.5, 0.010]}
}
```

<div class="sl-steps" start="15" markdown>

1. Recopier et compléter la fonction `ratio_duree_distance`.

    //// html | div.reponse
    Les ratios du dictionnaire sont arrondis à trois décimales&nbsp;:

    ```python linenums="1"
    def ratio_duree_distance(graphe):
        for ville, connexions in graphe.items():
            for destination, valeurs in connexions.items():
                distance, duree = valeurs
                ratio = round(duree / distance, 3)
                graphe[ville][destination].append(ratio)
        return graphe
    ```
    ////

</div>

Un élève souhaite utiliser ChatGPT pour trouver un algorithme qui détermine le chemin à privilégier entre deux villes. Il fournit son script Python contenant le dictionnaire `graphe` (et son descriptif) et les fonctions précédentes. Il écrit le prompt suivant&nbsp;:

> Écris un algorithme, en langage naturel, pour trouver un chemin entre deux villes en minimisant le ratio durée/distance où à chaque étape, on choisira l’arête avec le ratio le plus faible.

<div class="sl-steps" start="16" markdown>

1. Déterminer le nom que l’on donne à un algorithme qui construit une solution étape par étape, comme celui demandé par l’élève.

    //// html | div.reponse
    C’est un algorithme **glouton**&nbsp;: à chaque étape, il fait le choix localement optimal sans jamais revenir dessus.
    ////

1. Déterminer le chemin trouvé grâce à cet algorithme entre Toulouse et Calais.

    //// html | div.reponse
    On choisit à chaque étape l’arête de plus petit ratio vers une ville pas encore visitée&nbsp;:

    * depuis Toulouse&nbsp;: Lyon 0.012, Bordeaux 0.010, Marseille 0.015&nbsp;→ Bordeaux&nbsp;;
    * depuis Bordeaux&nbsp;: Nantes 0.012 (Toulouse est déjà visitée)&nbsp;→ Nantes&nbsp;;
    * depuis Nantes&nbsp;: Paris 0.009, Lyon 0.012, Calais 0.015&nbsp;→ Paris&nbsp;;
    * depuis Paris&nbsp;: Strasbourg 0.013, Lyon 0.012, Calais 0.011&nbsp;→ Calais.

    Le chemin trouvé est **Toulouse → Bordeaux → Nantes → Paris → Calais**.
    ////

</div>
