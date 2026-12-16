---
hide:
  - navigation
---

[:lucide-arrow-left: Retour aux sujets](../index.md#sujets-2025){ .retour }

# Sujet 2025 Asie Jour 1

/// html | div.pdf-links
[:lucide-file-down: Sujet complet](../pdfs/25-NSIJ1JA1.pdf){ download="25-NSIJ1JA1.pdf" }
[:lucide-file-down: Exercice 1](../pdfs/25-NSIJ1JA1-1.pdf){ download="25-NSIJ1JA1-1.pdf" }
[:lucide-file-down: Exercice 2](../pdfs/25-NSIJ1JA1-2.pdf){ download="25-NSIJ1JA1-2.pdf" }
[:lucide-file-down: Exercice 3](../pdfs/25-NSIJ1JA1-3.pdf){ download="25-NSIJ1JA1-3.pdf" }
///


## Exercice 1 – Programme en tant que donnée

*Cet exercice porte sur la décidabilité, l’algorithmique et la programmation en Python.*

En Python, on peut utiliser le triple guillemet pour écrire une chaîne de caractères sur plusieurs lignes. Par exemple, on peut définir une variable `programme1` qui contient la chaîne de caractères correspondant à un petit programme Python de la manière suivante&nbsp;:

```python linenums="1"
programme1 = """
x = 10
y = 10
while x > 0:
    x = x - 1
    y = y + 1
"""
```

De même, on peut définir la variable `programme2`&nbsp;:

```python linenums="1"
programme2 = """
def boucle_infinie():
    while True:
        pass # Ne rien faire
boucle_infinie()
"""
```

<div class="sl-steps" markdown>

1. On suppose que l’on exécute le programme contenu dans la variable `programme1`. Donner les valeurs de `x` et de `y` après exécution de ce programme.

    //// html | div.reponse
    La boucle s’exécute 10 fois (pour `x` valant 10, 9, …, 1)&nbsp;: à chaque tour `x` diminue de 1 et `y` augmente de 1. À la fin, **`x` vaut 0 et `y` vaut 20**.
    ////

1. Expliquer pourquoi tout programme Python peut être vu comme une chaîne de caractères.

    //// html | div.reponse
    Le code source d’un programme Python est un texte, c’est-à-dire une suite de caractères (c’est d’ailleurs ainsi qu’il est stocké dans un fichier `.py`). Ce texte peut donc être stocké dans une variable de type `str`, et manipulé comme une donnée par un autre programme (l’interpréteur Python lui-même est un programme qui prend ce texte en entrée).
    ////

</div>

En Python, la fonction `exec` permet d’exécuter le programme correspondant à une chaîne de caractères passée en paramètre.

```pycon
>>> exec("r = 42")
>>> r
42
>>> exec(programme1)
>>> x + y
20
>>> exec(programme2)
[ne termine pas]
```

On considère les quatre variables `programme3`, `programme4`, `programme5`, `programme6` suivantes&nbsp;:

```python linenums="1"
programme3 = """
x = 10
while x != 0:
     x = x - 2
"""

programme4 = """
x = 10
while x > 0:
    x = x + 2
"""

programme5 = """
x = 10
while x < 0:
    x = x + 4
"""

programme6 = """
x = 10
while x != 0:
    x = x - 4
"""
```

<div class="sl-steps" start="3" markdown>

1. On exécute les variables `programme3`, `programme4`, `programme5`, `programme6` avec la fonction `exec`. Déterminer lesquelles terminent et lesquelles ne terminent pas.

    //// html | div.reponse
    * `programme3` **termine**&nbsp;: `x` prend les valeurs 10, 8, 6, 4, 2, 0 et la boucle s’arrête.
    * `programme4` **ne termine pas**&nbsp;: `x` augmente (12, 14, …) et reste toujours strictement positif.
    * `programme5` **termine**&nbsp;: la condition `x < 0` est fausse dès le départ, la boucle n’est jamais exécutée.
    * `programme6` **ne termine pas**&nbsp;: `x` prend les valeurs 10, 6, 2, −2, −6… et ne vaut jamais 0.
    ////

</div>

On cherche à écrire une fonction `arret` telle que `arret(programme)` renvoie `True` si `exec(programme)` termine et `False` si `exec(programme)` ne termine pas. Cette fonction `arret` doit donc s’arrêter dans tous les cas.

<div class="sl-steps" start="4" markdown>

1. Indiquer ce que réalise le programme suivant et s’il permet de répondre au problème posé ci-dessus.

    ```python linenums="1"
    def arret_essai1(programme):
        exec(programme)
        return True
    ```

    //// html | div.reponse
    `arret_essai1` exécute le programme, puis renvoie `True` une fois l’exécution terminée. Si le programme termine, la réponse `True` est correcte. Mais si le programme ne termine pas, `exec` ne rend jamais la main&nbsp;: `arret_essai1` ne termine pas non plus et ne renvoie jamais `False`. Elle ne répond donc **pas** au problème, puisque `arret` doit s’arrêter dans tous les cas.
    ////

</div>

On suppose disposer d’une fonction `recherche(mot, texte)` qui renvoie `True` si une chaîne de caractères `mot` est présente dans une chaîne de caractères `texte` et `False` sinon.

<div class="sl-steps" start="5" markdown>

1. Expliquer succinctement le principe de l’algorithme de Boyer-Moore qui permet d’implémenter cette fonction `recherche`.

    //// html | div.reponse
    On place le motif `mot` sous le texte et on compare les caractères **de droite à gauche**, en partant de la fin du motif. En cas de différence, on décale le motif vers la droite en utilisant une table pré-calculée (règle du «&nbsp;mauvais caractère&nbsp;»)&nbsp;: on aligne le caractère du texte qui a provoqué l’échec avec sa dernière occurrence dans le motif, ou on fait passer le motif entièrement au-delà de ce caractère s’il n’apparaît pas dans le motif. Ces sauts de plusieurs positions permettent d’éviter de nombreuses comparaisons, d’où une recherche en général bien plus rapide que la recherche naïve.
    ////

</div>

Une idée est d’écrire une fonction qui décrète qu’un programme s’arrête s’il ne contient pas de `while` et ne s’arrête pas s’il en contient un.

<div class="sl-steps" start="6" markdown>

1. Écrire une fonction `arret_essai2(programme)` qui renvoie `True` si la chaîne de caractères `"while"` n’est pas utilisée dans la chaîne de caractères `programme` et `False` sinon.

    //// html | div.reponse
    ```python linenums="1"
    def arret_essai2(programme):
        return not recherche("while", programme)
    ```
    ////

1. Montrer qu’il est possible que&nbsp;:

    * `arret_essai2(programme)` renvoie `True` alors que le programme ne s’arrête pas&nbsp;;
    * `arret_essai2(programme)` renvoie `False` alors que le programme s’arrête.

    Indication&nbsp;: il n’y a pas que les boucles `while` qui peuvent poser des problèmes de non terminaison.

    //// html | div.reponse
    * Le programme suivant ne contient pas `while` (donc `arret_essai2` renvoie `True`) mais ne s’arrête pas, car la liste parcourue s’allonge à chaque tour&nbsp;:

        ```python
        programme7 = """
        l = [0]
        for e in l:
            l.append(e)
        """
        ```

    * `programme1` contient `while` (donc `arret_essai2` renvoie `False`) alors qu’il s’arrête, comme vu à la question 1. Un simple commentaire `# while` dans un programme qui termine suffirait aussi.
    ////

</div>

Nos tentatives pour écrire une telle fonction `arret` sont restées vaines. Nous allons montrer qu’il est en réalité impossible d’écrire une telle fonction. On va supposer qu’une telle fonction `arret` existe. On va montrer que cette supposition aboutit à un paradoxe ce qui prouvera que la supposition est fausse.

<div class="sl-steps" start="8" markdown>

1. Écrire une fonction `terminaison_inverse` telle que l’appel `terminaison_inverse(programme)` termine si la chaîne de caractères `programme` représente un programme qui ne termine pas et ne termine pas si la chaîne de caractères `programme` représente un programme qui termine. On pourra utiliser la fonction `boucle_infinie` de `programme2` ainsi bien sûr que la fonction `arret` dont on a supposé l’existence.

    //// html | div.reponse
    ```python linenums="1"
    def terminaison_inverse(programme):
        if arret(programme):
            boucle_infinie()
        else:
            return None
    ```

    Comme `arret` termine toujours, `terminaison_inverse` termine exactement lorsque `arret(programme)` vaut `False`.
    ////

</div>

On considère `"terminaison_inverse(programme_paradoxal)"` qui n’est rien d’autre qu’une chaîne de caractères, et on définit une variable que l’on appelle `programme_paradoxal` à laquelle on affecte cette chaîne de caractères&nbsp;:

```python linenums="1"
programme_paradoxal = "terminaison_inverse(programme_paradoxal)"
```

<div class="sl-steps" start="9" markdown>

1. Étudier si le programme paradoxal termine ou non, c’est-à-dire si `exec(programme_paradoxal)` termine ou non.

    //// html | div.reponse
    `exec(programme_paradoxal)` exécute l’appel `terminaison_inverse(programme_paradoxal)`.

    * Si `exec(programme_paradoxal)` termine, alors `arret(programme_paradoxal)` vaut `True`, donc `terminaison_inverse(programme_paradoxal)` lance `boucle_infinie()` et ne termine pas&nbsp;: `exec(programme_paradoxal)` ne termine pas. Contradiction.
    * Si `exec(programme_paradoxal)` ne termine pas, alors `arret(programme_paradoxal)` vaut `False`, donc `terminaison_inverse(programme_paradoxal)` termine&nbsp;: `exec(programme_paradoxal)` termine. Contradiction.

    Dans les deux cas on aboutit à une contradiction&nbsp;: le programme paradoxal ne peut ni terminer, ni ne pas terminer.
    ////

1. Indiquer ce que l’on peut conclure sur la fonction `arret`.

    //// html | div.reponse
    L’hypothèse de départ est fausse&nbsp;: **la fonction `arret` ne peut pas exister**. Le problème de l’arrêt est **indécidable**&nbsp;: aucun programme ne peut déterminer, pour tout programme donné, s’il termine ou non.
    ////

1. Expliquer si l’impossibilité d’écrire une telle fonction `arret` est due aux limitations du langage Python.

    //// html | div.reponse
    Non. Le raisonnement n’utilise aucune particularité de Python&nbsp;: seulement le fait qu’un programme est une donnée qu’un autre programme peut manipuler et exécuter. Il s’applique à tout langage de programmation (et à tout modèle de calcul équivalent, comme les machines de Turing). C’est une limite fondamentale de l’informatique, démontrée par Alan Turing en 1936.
    ////

</div>


## Exercice 2 – Codage de Huffman

*Cet exercice porte sur les arbres et la compression d’un fichier texte.*

Quand il s’agit de transmettre de l’information sur un canal non bruité, l’objectif prioritaire est de minimiser la taille de la représentation de l’information&nbsp;: c’est le problème de la *compression de données*. Le code de Huffman (1952) est un code de longueur variable optimal, c’est-à-dire tel que la longueur moyenne d’un texte codé est minimale. On observe ainsi des réductions de taille de l’ordre de 20&nbsp;% à 90&nbsp;%. Ce code est largement utilisé, souvent combiné avec d’autres méthodes de compression.

### Partie A&nbsp;: Coder du texte

On donne, en Figure 1 ci-dessous, la table d’encodage hexadécimal des caractères ISO/CEI 8859-1, dite ASCII Latin 1.

<div class="center-table" markdown>

| | x0 | x1 | x2 | x3 | x4 | x5 | x6 | x7 | x8 | x9 | xA | xB | xC | xD | xE | xF |
|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
| **0x** | *positions inutilisées* | | | | | | | | | | | | | | | |
| **1x** | *positions inutilisées* | | | | | | | | | | | | | | | |
| **2x** | SP | &#33; | &#34; | &#35; | &#36; | &#37; | &#38; | &#39; | &#40; | &#41; | &#42; | &#43; | &#44; | &#45; | &#46; | &#47; |
| **3x** | &#48; | &#49; | &#50; | &#51; | &#52; | &#53; | &#54; | &#55; | &#56; | &#57; | &#58; | &#59; | &#60; | &#61; | &#62; | &#63; |
| **4x** | &#64; | &#65; | &#66; | &#67; | &#68; | &#69; | &#70; | &#71; | &#72; | &#73; | &#74; | &#75; | &#76; | &#77; | &#78; | &#79; |
| **5x** | &#80; | &#81; | &#82; | &#83; | &#84; | &#85; | &#86; | &#87; | &#88; | &#89; | &#90; | &#91; | &#92; | &#93; | &#94; | &#95; |
| **6x** | &#96; | &#97; | &#98; | &#99; | &#100; | &#101; | &#102; | &#103; | &#104; | &#105; | &#106; | &#107; | &#108; | &#109; | &#110; | &#111; |
| **7x** | &#112; | &#113; | &#114; | &#115; | &#116; | &#117; | &#118; | &#119; | &#120; | &#121; | &#122; | &#123; | &#124; | &#125; | &#126; |  |
| **8x** | *positions inutilisées* | | | | | | | | | | | | | | | |
| **9x** | *positions inutilisées* | | | | | | | | | | | | | | | |
| **Ax** | NBSP | &#161; | &#162; | &#163; | &#164; | &#165; | &#166; | &#167; | &#168; | &#169; | &#170; | &#171; | &#172; | SHY | &#174; | &#175; |
| **Bx** | &#176; | &#177; | &#178; | &#179; | &#180; | &#181; | &#182; | &#183; | &#184; | &#185; | &#186; | &#187; | &#188; | &#189; | &#190; | &#191; |
| **Cx** | &#192; | &#193; | &#194; | &#195; | &#196; | &#197; | &#198; | &#199; | &#200; | &#201; | &#202; | &#203; | &#204; | &#205; | &#206; | &#207; |
| **Dx** | &#208; | &#209; | &#210; | &#211; | &#212; | &#213; | &#214; | &#215; | &#216; | &#217; | &#218; | &#219; | &#220; | &#221; | &#222; | &#223; |
| **Ex** | &#224; | &#225; | &#226; | &#227; | &#228; | &#229; | &#230; | &#231; | &#232; | &#233; | &#234; | &#235; | &#236; | &#237; | &#238; | &#239; |
| **Fx** | &#240; | &#241; | &#242; | &#243; | &#244; | &#245; | &#246; | &#247; | &#248; | &#249; | &#250; | &#251; | &#252; | &#253; | &#254; | &#255; |

</div>
/// caption
Figure 1. Table ISO/CEI 8859-1
///

Chaque caractère est codé sur 8 bits, soit deux chiffres hexadécimaux, correspondant respectivement à la ligne et à la colonne à l’intersection desquelles il figure.

Par exemple, pour la lettre `'H'` figurant à l’intersection de la ligne `4x` et de la colonne `x8`, le code hexadécimal est `48`.

La chaîne de caractères `'Hello_World_!'` est codée par&nbsp;:

`48 65 6C 6C 6F 5F 57 6F 72 6C 64 5F 21`

Dans cette table, le caractère ESPACE est symbolisé par SP.

Soit la chaîne de caractères `#!py txt = "SIX ANANAS"`.

<div class="sl-steps" markdown>

1. Calculer la taille en octets du texte contenu dans la variable `txt`. En déduire la taille en bits nécessaire pour le stocker.

    //// html | div.reponse
    `"SIX ANANAS"` contient 10 caractères (l’espace compte)&nbsp;; chacun est codé sur un octet&nbsp;: le texte occupe **10 octets**, soit $10 \times 8 = $ **80 bits**.
    ////

1. Donner le codage de la chaîne de caractères `txt`.

    //// html | div.reponse
    S → `53`, I → `49`, X → `58`, SP → `20`, A → `41`, N → `4E`&nbsp;:

    `53 49 58 20 41 4E 41 4E 41 53`
    ////

</div>

### Partie B&nbsp;: Compression de Huffman

**Nombre d’occurrences**

On appelle nombre d’occurrences d’un symbole le nombre de répétitions de ce symbole dans le texte étudié. Ainsi, dans la phrase «&nbsp;DEECDDEBFACCECCEDBAEE&nbsp;» on peut associer le tableau d’occurrences ci-dessous&nbsp;:

<div class="center-table" markdown>

| Symbole | A | B | C | D | E | F |
|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
| Nombre d’occurrences | 2 | 2 | 5 | 4 | 7 | 1 |

</div>

<div class="sl-steps" start="3" markdown>

1. Écrire le tableau d’occurrences associé à la chaîne de caractères `txt`.

    //// html | div.reponse
    /// html | div.center-table

    | Symbole | S | I | X | SP | A | N |
    |:-:|:-:|:-:|:-:|:-:|:-:|:-:|
    | Nombre d’occurrences | 2 | 1 | 1 | 1 | 3 | 2 |

    ///
    ////

1. Préciser à quoi correspond la somme des nombres d’occurrences.

    //// html | div.reponse
    C’est le nombre total de caractères du texte, c’est-à-dire sa longueur (ici $2 + 1 + 1 + 1 + 3 + 2 = 10$).
    ////

</div>

Ce tableau d’occurrences peut être stocké dans un dictionnaire Python où les clés sont les symboles rencontrés dans le texte et les valeurs les nombres d’occurrences de chaque symbole. Ainsi, pour l’exemple ci-dessus, le dictionnaire serait `#!py {'D' : 4, 'E' : 7, 'C' : 5, 'B' : 2, 'F' : 1, 'A' : 2}`.

<div class="sl-steps" start="5" markdown>

1. Recopier et compléter le code de la fonction `occurrence` ci-dessous qui, pour un texte passé en paramètre, renvoie le dictionnaire d’occurrences associé.

    ```python linenums="1"
    def occurrence(texte):
        dico = {}
        for lettre in ... :
            if lettre in ... :
                dico[lettre] = dico[lettre]+1
            else:
                ...
        return ...
    ```

    //// html | div.reponse
    ```python linenums="1" hl_lines="3 4 7 8"
    def occurrence(texte):
        dico = {}
        for lettre in texte :
            if lettre in dico :
                dico[lettre] = dico[lettre]+1
            else:
                dico[lettre] = 1
        return dico
    ```
    ////

</div>

**Arbre de Huffman**

L’algorithme de Huffman met en œuvre plusieurs structures de données. Il opère sur un ensemble dynamique d’arbres binaires pondérés (une forêt), structuré en file à priorité.

Initialement, la forêt est constituée d’arbres binaires,

* tous restreints à leur seule racine, dont l’étiquette est un symbole du texte&nbsp;;
* et respectivement dotés d’un poids correspondant à l’effectif de ce symbole.

Une opération de greffe de deux arbres pondérés est possible&nbsp;: l’arbre résultant est un arbre binaire dont&nbsp;:

* la racine est un nœud sans étiquette&nbsp;;
* les sous-arbres gauches et droits sont les deux arbres greffés&nbsp;;
* le poids est la somme des poids de ces deux sous-arbres.

La file à priorité, qui contient tous les arbres considérés, est une structure permettant&nbsp;:

* l’extraction&nbsp;: le premier arbre disponible est un arbre de priorité maximale parmi tous les arbres&nbsp;;
* l’insertion&nbsp;: tout nouvel arbre pondéré est inséré
    * après tous ceux qui ont une priorité strictement plus grande que la sienne&nbsp;;
    * avant tous ceux qui ont une priorité inférieure ou égale à la sienne.

Pour construire l’arbre de Huffman, tant que la forêt compte au moins deux arbres,

* les deux arbres prioritaires sont extraits de la file&nbsp;;
* ils sont greffés en un nouvel arbre pondéré&nbsp;;
* et celui-ci est inséré dans la file à priorité.

Une fois l’arbre construit, on pondère les arêtes en partant de la racine&nbsp;: 0 pour les arêtes menant aux enfants gauches, 1 pour les arêtes menant aux enfants droits.

Le schéma de la figure ci-dessous indique comment on construit un arbre de Huffman en fonction du tableau d’occurrences.

Pour plus de clarté, les étiquettes de tous les nœuds ont été remplacées par le poids de l’arbre dont ils sont la racine.

![](assets/25-NSIJ1JA1-2.1.svg){ .center-img }
/// caption
Figure 2. Construction de l’arbre de Huffman
///

<div class="sl-steps" start="6" markdown>

1. Construire l’arbre de Huffman associé à la chaîne de caractères `txt`.

    //// html | div.reponse
    Les arbres les plus prioritaires sont ceux de plus petit poids. On part de la file I(1), X(1), SP(1), S(2), N(2), A(3)&nbsp;:

    * on greffe I et X → arbre de poids 2, inséré avant S et N&nbsp;: SP(1), [2], S(2), N(2), A(3)&nbsp;;
    * on greffe SP et [2] → arbre de poids 3, inséré avant A&nbsp;: S(2), N(2), [3], A(3)&nbsp;;
    * on greffe S et N → arbre de poids 4&nbsp;: [3], A(3), [4]&nbsp;;
    * on greffe [3] et A → arbre de poids 6&nbsp;: [4], [6]&nbsp;;
    * on greffe [4] et [6] → arbre de poids 10.

    ![](assets/25-NSIJ1JA1-2.1C.svg){ .center-img }
    /// caption
    Arbre de Huffman de « SIX ANANAS »
    ///

    D’autres arbres sont possibles selon l’ordre initial des symboles de même poids&nbsp;; ils conduisent tous à la même taille de texte codé.
    ////

1. Préciser à quoi correspond le poids de la racine de cet arbre.

    //// html | div.reponse
    Le poids de la racine (10) est la somme de tous les nombres d’occurrences, c’est-à-dire le nombre total de caractères du texte.
    ////

</div>

**Codage et compression à l’aide de l’arbre de Huffman**

À l’aide de l’arbre de Huffman, on peut créer une table de codage où chaque symbole est codé par les bits lus sur le chemin entre la racine de l’arbre et la feuille correspondant au symbole. Dans l’exemple ci-dessus, la lettre `'F'` serait codée par `0110` et la lettre `'E'` par `11`.

<div class="sl-steps" start="8" markdown>

1. Indiquer le type de parcours à utiliser sur l’arbre de Huffman pour réaliser cette table de codage.

    //// html | div.reponse
    Un **parcours en profondeur** (par exemple préfixe) depuis la racine&nbsp;: on descend en ajoutant `0` au code courant vers la gauche et `1` vers la droite, et on enregistre le code lorsqu’on atteint une feuille.
    ////

1. Donner la table de codage pour la chaîne de caractères `txt`.

    //// html | div.reponse
    /// html | div.center-table

    | Symbole | S | N | SP | I | X | A |
    |:-:|:-:|:-:|:-:|:-:|:-:|:-:|
    | Code | `00` | `01` | `100` | `1010` | `1011` | `11` |

    ///
    ////

1. Justifier le fait que le code de Huffman est un code de longueur variable.

    //// html | div.reponse
    Les codes n’ont pas tous le même nombre de bits&nbsp;: la longueur du code d’un symbole est la profondeur de sa feuille dans l’arbre (ici de 2 à 4 bits). Les symboles fréquents sont proches de la racine et ont des codes courts, les symboles rares ont des codes plus longs.
    ////

</div>

Le codage du texte se fait ensuite caractère par caractère en utilisant la table de codage.

<div class="sl-steps" start="11" markdown>

1. Coder la chaîne de caractères `txt` à l’aide du code de Huffman et de l’arbre construit à la question 6.

    //// html | div.reponse
    S I X SP A N A N A S&nbsp;:

    `00 1010 1011 100 11 01 11 01 11 00`

    soit `0010101011100110111011100`, c’est-à-dire 25 bits.
    ////

1. En reprenant le résultat déterminé dans la partie A, en déduire le taux de compression en % pour la variable `txt` et vérifier l’assertion du texte d’introduction&nbsp;: «&nbsp;On observe ainsi des réductions de taille de l’ordre de 20&nbsp;% à 90&nbsp;%.&nbsp;»

    Le taux de compression est le ratio $\dfrac{\mathrm{encombrement\ initial} - \mathrm{encombrement\ final}}{\mathrm{encombrement\ initial}}$.

    //// html | div.reponse
    $$\dfrac{80 - 25}{80} = \dfrac{55}{80} \approx 0{,}69$$

    Le taux de compression est d’environ **69&nbsp;%**, qui est bien compris entre 20&nbsp;% et 90&nbsp;%. (En pratique il faudrait aussi transmettre la table de codage, ce qui réduit le gain sur un texte aussi court.)
    ////

</div>


## Exercice 3 – Club de judo

*Cet exercice porte sur les dictionnaires et leurs algorithmes associés, le traitement de données en table, la sécurisation des communications et la programmation en général.*

Lorsque l’énoncé demande la manipulation de la structure de données abstraite liste, on utilisera les `list` en Python avec la méthode `append`.

Un club de judo souhaite développer un système d’informations pour faciliter les traitements administratifs en cours d’année (inscriptions, communication, compétitions…).

Cet exercice comporte 2 parties indépendantes.

### Partie A

On pourra utiliser les mots du langage SQL suivants&nbsp;: `SELECT`, `FROM`, `WHERE`, `JOIN ON`, `INSERT INTO`, `VALUES`, `COUNT`, `DELETE`.

Le club de Judo souhaite proposer à ses adhérents une location de kimonos. Pour cela, il décide de mettre en place une base de données contenant les relations `adherent`, `kimono` et `location`.

Le schéma relationnel, où les clés primaires sont soulignées et les clés étrangères sont précédées du symbole #, est le suivant&nbsp;:

* adherent(<u>numero-licence</u>, taille-adherent, nom, prenom)
* kimono(<u>id-kimono</u>, taille-kimono)
* location(<u>#numero-licence</u>, <u>#id-kimono</u>, debut, fin)

L’attribut `id-kimono` est un nombre entier. Les attributs `taille-adherent` et `taille-kimono` sont des nombres entiers dont l’unité est le centimètre et qui sont tous multiples de 10 (100, 110, 120, 130,…).

Les attributs `debut` et `fin` sont des dates au format chaîne de caractères `'AAAA-MM-JJ'`. Tous les attributs doivent être renseignés et valides mais l’attribut `fin` peut éventuellement être égal à la chaîne de caractères vide `''` pour les kimonos en cours de location.

On rappelle qu’en langage SQL la fonction d’agrégation `COUNT` permet de compter un nombre d’enregistrements. Par exemple, pour déterminer le nombre d’adhérents du club, on peut utiliser la requête suivante&nbsp;:

```sql
SELECT COUNT(numero-licence) FROM adherent
```

<div class="sl-steps" markdown>

1. Écrire une requête SQL permettant de connaître le numéro des kimonos en cours de location.

    //// html | div.reponse
    ```sql
    SELECT id-kimono
    FROM location
    WHERE fin = '';
    ```
    ////

1. Écrire une requête SQL permettant de connaître le nombre de kimonos de taille 130&nbsp;cm possédés par le club.

    //// html | div.reponse
    ```sql
    SELECT COUNT(id-kimono)
    FROM kimono
    WHERE taille-kimono = 130;
    ```
    ////

1. Écrire la requête SQL permettant de connaître le nom et le prénom de l’adhérent qui possède le kimono 42 uniquement si ce kimono est en cours de location. Cette requête ne doit renvoyer que le nom et le prénom de l’adhérent à qui il est actuellement loué et pas celui de tous ceux qui l’ont éventuellement loué par le passé.

    //// html | div.reponse
    ```sql
    SELECT adherent.nom, adherent.prenom
    FROM adherent
    JOIN location ON adherent.numero-licence = location.numero-licence
    WHERE location.id-kimono = 42 AND location.fin = '';
    ```
    ////

</div>

Dans une requête SQL, il est possible de modifier un attribut entier avec une expression du type `a = a + 5`.

<div class="sl-steps" start="4" markdown>

1. À la fin de l’année, pour anticiper les locations de l’année à venir, le club de judo modifie arbitrairement la taille de tous ses adhérents mesurant strictement moins de 160&nbsp;cm en leur rajoutant 10&nbsp;cm. Écrire une requête SQL permettant de réaliser cette opération.

    //// html | div.reponse
    ```sql
    UPDATE adherent
    SET taille-adherent = taille-adherent + 10
    WHERE taille-adherent < 160;
    ```
    ////

1. Le kimono numéro 25 a été déchiré lors d’un combat. Écrire les requêtes SQL permettant de le supprimer de la base de données.

    //// html | div.reponse
    Il faut d’abord supprimer les locations qui font référence à ce kimono (clé étrangère), puis le kimono lui-même&nbsp;:

    ```sql
    DELETE FROM location WHERE id-kimono = 25;
    DELETE FROM kimono WHERE id-kimono = 25;
    ```

    Dans l’ordre inverse, la première suppression serait refusée par la contrainte de clé étrangère.
    ////

</div>

### Partie B

Un adhérent du club de judo est décrit par les descripteurs&nbsp;:

* `nom`&nbsp;: nom de famille de l’adhérent, la donnée est une chaîne de caractères (on supposera dans l’exercice que tous les noms de famille font plus de cinq caractères)&nbsp;;
* `prenom`&nbsp;: prénom de l’adhérent, la donnée est une chaîne de caractères&nbsp;;
* `annee`&nbsp;: année de naissance de l’adhérent, la donnée est une chaîne composée de 4 caractères&nbsp;;
* `mois`&nbsp;: mois de naissance de l’adhérent, la donnée est une chaîne de deux caractères parmi `'0123456789'`&nbsp;: `'01'` (pour janvier) et `'12'` (pour décembre)&nbsp;;
* `jour`&nbsp;: jour de naissance de l’adhérent, la donnée est une chaîne de deux caractères parmi `'0123456789'`&nbsp;: `'01'` (si l’adhérent est né le premier jour du mois) et `'31'` (si l’adhérent est né le 31 du mois)&nbsp;;
* `sexe`&nbsp;: sexe de l’adhérent, la donnée est un caractère valant soit `'F'` si l’adhérent est de sexe féminin, soit `'M'` s’il est de sexe masculin.

Pour différencier les pratiquants du judo en France, la fédération française de judo attribue à chaque pratiquant un «&nbsp;numéro de licence&nbsp;». Il s’agit d’une chaîne de 16 caractères dont&nbsp;:

* le premier caractère vaut soit `'F'` soit `'M'` selon le sexe de l’adhérent&nbsp;;
* les huit caractères suivants correspondent à la date de naissance au format `'JJMMAAAA'`&nbsp;;
* les cinq caractères suivants correspondent aux cinq premières lettres du nom de famille de l’adhérent en majuscules&nbsp;;
* les deux derniers caractères correspondent à un nombre entre 01 et 99. Ils permettent à la fédération française de judo de différencier des pratiquants, dans le cas rare où ils ont le même sexe, la même date de naissance et les cinq premières lettres de leur nom identiques.

Exemple&nbsp;: Clémence et Stéphanie Dupond, sœurs jumelles nées le 03/07/1997, se voient attribuer les numéros de licence respectifs `'F03071997DUPON01'` et `'F03071997DUPON02'`.

<div class="sl-steps" start="6" markdown>

1. Déterminer un numéro de licence possible pour Eddie Nirrer né le 12/10/2021.

    //// html | div.reponse
    `'M12102021NIRRE01'`
    ////

1. Un adhérent a le numéro de licence `'M23091974MARTI01'`. Donner sa date de naissance et un nom de famille possible.

    //// html | div.reponse
    Il est né le **23/09/1974**&nbsp;; son nom commence par MARTI, par exemple **MARTIN** (ou MARTINEZ, MARTINET…).
    ////

</div>

Pour manipuler efficacement sa base d’adhérents, le club de judo implémente une table par un tableau nommé `tab_adherents` contenant des dictionnaires en langage Python. Chaque dictionnaire correspond à un adhérent du club.

Les clés des dictionnaires, communes à tous les dictionnaires, correspondent aux descripteurs utilisés pour cette table et sont `nom`, `prenom`, `annee`, `mois`, `jour`, `sexe`, `numero-licence`.

On donne en illustration les deux premiers éléments de ce tableau de dictionnaires&nbsp;:

```python linenums="1"
tab_adherents= [
{'nom': 'DUPOND', 'prenom' : 'CLEMENCE', 'annee' : '1997',
'mois' : '07', 'jour' : '03', 'sexe' : 'F',
'numero-licence' : 'F03071997DUPON01'},
{'nom': 'DUPOND', 'prenom' : 'STEPHANIE', 'annee' : '1997',
'mois' : '07', 'jour' : '03', 'sexe' : 'F',
'numero-licence' : 'F03071997DUPON02'},
...]
```

<div class="sl-steps" start="8" markdown>

1. Donner, sans justifier, la valeur à laquelle on accède avec l’instruction `tab_adherents[1]['prenom']`.

    //// html | div.reponse
    `'STEPHANIE'`
    ////

1. Écrire l’instruction permettant d’obtenir la valeur `'F03071997DUPON01'`.

    //// html | div.reponse
    ```python
    tab_adherents[0]['numero-licence']
    ```
    ////

</div>

La direction du club souhaite connaître le nombre de ses adhérents nés une année donnée. Elle demande d’écrire une fonction `nombre_adherents` qui prend en entrée un tableau de dictionnaires `table` correspondant aux adhérents et une chaîne de 4 caractères `annee` correspondant à une année et qui renvoie en sortie l’entier correspondant au nombre d’adhérents nés cette année.

<div class="sl-steps" start="10" markdown>

1. Recopier et compléter la fonction suivante pour permettre de répondre à cette problématique.

    ```python linenums="1"
    def nombre_adherents(table, annee):
        compteur = ...
        for adherent in table:
            if ...:
                ...
        ...
    ```

    //// html | div.reponse
    ```python linenums="1"
    def nombre_adherents(table, annee):
        compteur = 0
        for adherent in table:
            if adherent['annee'] == annee:
                compteur = compteur + 1
        return compteur
    ```
    ////

</div>

La direction souhaite également connaître les adhérents les plus âgés du club. Elle nous demande d’écrire une fonction `adherent_plus_age` qui prend en entrée un tableau de dictionnaires `table` correspondant aux adhérents et qui renvoie en sortie une liste de dictionnaires correspondant aux adhérents les plus âgés du club. La comparaison se restreindra uniquement à l’année de naissance. Il peut donc y avoir un ou plusieurs adhérents qui sont nés la même année et qui sont donc les adhérents les plus âgés. On pourra supposer qu’aucun adhérent n’est né après l’année `'2024'` et qu’il y a toujours au moins un adhérent dans le club. On admet que l’on peut comparer en Python deux chaînes de caractères représentant deux années et que le résultat est le même que si ces années étaient des entiers. Par exemple, on a `#!py tab_adherents[0]['annee'] < '2025'`, car la première adhérente est née en 1997.

<div class="sl-steps" start="11" markdown>

1. Écrire en Python cette fonction `adherent_plus_age`.

    //// html | div.reponse
    On cherche d’abord la plus petite année de naissance, puis on garde les adhérents nés cette année-là&nbsp;:

    ```python linenums="1"
    def adherent_plus_age(table):
        annee_min = '2025'
        for adherent in table:
            if adherent['annee'] < annee_min:
                annee_min = adherent['annee']
        plus_ages = []
        for adherent in table:
            if adherent['annee'] == annee_min:
                plus_ages.append(adherent)
        return plus_ages
    ```
    ////

</div>

Pour tester la cohérence de sa base et des erreurs causées par un mauvais enregistrement de numéro de licence, le club souhaite programmer une fonction `verification_licence`. Cette fonction prend en paramètre un dictionnaire `adherent` correspondant à un adhérent du club et renvoie `True` si le numéro de licence de l’adhérent est conforme à son sexe, sa date de naissance et son nom de famille et `False` sinon. On pourra supposer que l’on dispose d’une fonction `extraire` qui prend en paramètre une chaîne de caractères `s` et deux indices `i` et `j` avec `0 <= i <= j <= len(s)` et qui renvoie la sous-chaîne de `s` entre les indices `i` inclus et `j` exclu. Par exemple&nbsp;:

```pycon
>>> no = 'F03071997DUPON01'
>>> extraire(no, 0, len(no))
'F03071997DUPON01'
>>> extraire(no, 5, 9)
'1997'
```

<div class="sl-steps" start="12" markdown>

1. Écrire la fonction `verification_licence` en Python.

    //// html | div.reponse
    On reconstruit les 14 premiers caractères attendus (sexe, jour, mois, année, cinq premières lettres du nom, déjà en majuscules dans la table) et on les compare au numéro enregistré&nbsp;; on vérifie aussi la longueur et les deux derniers caractères.

    ```python linenums="1"
    def verification_licence(adherent):
        no = adherent['numero-licence']
        if len(no) != 16:
            return False
        attendu = adherent['sexe'] + adherent['jour'] + adherent['mois'] \
                  + adherent['annee'] + extraire(adherent['nom'], 0, 5)
        if extraire(no, 0, 14) != attendu:
            return False
        fin = extraire(no, 14, 16)
        return fin.isdigit() and fin != '00'
    ```
    ////

</div>
