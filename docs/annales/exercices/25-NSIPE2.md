---
hide:
  - navigation
---

[:lucide-arrow-left: Retour aux sujets](../index.md#sujets-2025){ .retour }

# Sujet 2025 Amérique du Nord (bis)

/// html | div.pdf-links
[:lucide-file-down: Sujet complet](../pdfs/25-NSIPE2.pdf){ download="25-NSIPE2.pdf" }
[:lucide-file-down: Exercice 1](../pdfs/25-NSIPE2-1.pdf){ download="25-NSIPE2-1.pdf" }
[:lucide-file-down: Exercice 2](../pdfs/25-NSIPE2-2.pdf){ download="25-NSIPE2-2.pdf" }
[:lucide-file-down: Exercice 3](../pdfs/25-NSIPE2-3.pdf){ download="25-NSIPE2-3.pdf" }
///


## Exercice 1 – Justification de texte

*Cet exercice porte sur la programmation en Python et la programmation dynamique.*

Dans cet exercice, on se réfère à la citation suivante de Donald Knuth&nbsp;:

`« An algorithm must be seen to be believed. »`

En typographie, il existe plusieurs manières d’aligner un texte&nbsp;: aligner à gauche, centrer, aligner à droite et justifier.

![](assets/25-NSIPE2-1.1.svg){ .center-img }
/// caption
Figure 1. Justification d’un texte à l’aide d’un traitement de texte.
///

L’alignement justifié permet d’obtenir que chaque ligne ait la même longueur appelée *justification*. Pour cela et pour chacune des lignes, on ajoute si nécessaire des espaces supplémentaires. Dans tout cet exercice, on désigne par *une espace* exactement un caractère d’espacement, tel que contenu dans la chaine Python `' '`.

On répartit ces espaces supplémentaires ainsi&nbsp;:

* s’il n’y a qu’un mot on insère les espaces à droite de celui-ci&nbsp;;
* sinon
    * on effectue la division euclidienne du nombre total d’espaces nécessaires pour compléter la ligne par le nombre d’emplacements inter-mots (entre les mots)&nbsp;;
    * on répartit le quotient d’espaces entre chaque emplacement inter-mot&nbsp;;
    * puis, s’il reste des espaces à distribuer, on les répartit une par une de gauche à droite.

Dans toute la suite, pour simplifier, on considère que tous les caractères, espaces comprises, ont la même largeur. Les mots ne sont ni coupés, ni décorés (gras, italique, etc.).

### Partie A

<div class="sl-steps" markdown>

1. On considère les quatre premiers mots `'An'`, `'algorithm'`, `'must'`, `'be'` de la citation de Donald Knuth avec un alignement justifié de 25 caractères, c’est-à-dire que la ligne contient 25 caractères au total, en comptant les lettres et les espaces.

    Montrer que, pour cette justification, le nombre d’espaces nécessaires est de 8.

    //// html | div.reponse
    Les quatre mots totalisent 2 + 9 + 4 + 2 = 17 lettres. Pour atteindre 25 caractères, il faut donc 25 − 17 = 8 espaces.
    ////

1. On souhaite répartir ces 8 espaces entre ces quatre mots.

    Déterminer la seule proposition, parmi les quatre propositions ci-après, respectant les règles de l’alignement justifié définies précédemment, pour une justification de 25 caractères. Le caractère `-` représente ici une espace.

    * `An--algorithm---must---be`
    * `An----algorithm--must--be`
    * `An---algorithm---must--be`
    * `An---algorithm--must---be`

    //// html | div.reponse
    Il y a 3 emplacements inter-mots et 8 = 3 × 2 + 2&nbsp;: chaque emplacement reçoit 2 espaces, et les 2 restantes vont aux deux premiers emplacements. On obtient 3, 3 puis 2 espaces&nbsp;: c’est la troisième proposition, `An---algorithm---must--be`.
    ////

</div>

On considère le code de la fonction `ajout_espace`, donnée ci-après, qui prend en paramètres une liste `liste_mots` non vide de chaînes de caractères représentant un ensemble de mots et un entier `justification` représentant la justification. La fonction renvoie une chaîne de caractères constituée des mots de `liste_mots` à laquelle on ajoute des espaces pour la justifier selon `justification`.

La fonction `sum` en Python est utilisée pour calculer la somme des éléments contenus dans une liste.

On rappelle qu’en Python, le caractère `\` placé en fin de ligne permet de continuer l’expression Python sur la ligne suivante, comme si on n’avait en fait pas sauté de ligne. Cela sert uniquement à améliorer la présentation du code en évitant d’avoir des lignes trop longues. Par exemple les lignes&nbsp;:

```python
reponse = reponse + " " * ... \
                 + liste_mots[i]
```

signifient exactement la même chose que la ligne&nbsp;:

```python
reponse = reponse + " " * ... + liste_mots[i]
```

```python linenums="1"
def ajout_espace(liste_mots: list[str],
                 justification: int) -> str:
    nb_caracteres = sum([len(mot) for mot in liste_mots])
    nb_mots = len(liste_mots)
    assert nb_caracteres + ...
    nb_espace_total = justification - nb_caracteres
    if nb_mots == 1:
        return ... + " " * nb_espace_total
    else:
        q = nb_espace_total // (nb_mots - 1)
        r = nb_espace_total % (nb_mots - 1)
        reponse = liste_mots[0]
        for i in range(1, r + 1):
            reponse = reponse + " " * ... \
                + liste_mots[i]
        for i in range(r + 1, nb_mots):
            reponse = reponse + " " * ... \
                + liste_mots[i]
        return reponse
```

<div class="sl-steps" start="3" markdown>

1. Dans la fonction `ajout_espace` ci-dessus, il peut arriver que la liste de mots `liste_mots` soit trop longue pour tenir sur une seule ligne de justification donnée. Compléter la précondition de cette fonction à la ligne 5 avec un critère que doit vérifier la liste `liste_mots`, pour être justifiable sur une seule ligne.

    //// html | div.reponse
    Il faut au moins une espace entre deux mots consécutifs, soit `nb_mots - 1` espaces&nbsp;:

    ```python linenums="5"
        assert nb_caracteres + nb_mots - 1 <= justification
    ```
    ////

</div>

Dans le cas d’une liste d’au moins deux mots, si on a `nb_espace_total` espaces à répartir entre `nb_mots - 1` emplacements inter-mots selon les règles de l’alignement justifié, avec `q` et `r` respectivement le quotient et le reste de la division euclidienne de `nb_espace_total` par `nb_mots - 1`, il suffit de&nbsp;:

* placer `q + 1` espaces pour les `r` premiers emplacements inter-mots&nbsp;;
* placer `q` espaces pour les emplacements inter-mots suivants allant de `r+1` à `nb_mots - 1`.

<div class="sl-steps" start="4" markdown>

1. Recopier et compléter les lignes 8, 14 et 17 du code de la fonction `ajout_espace`.

    //// html | div.reponse
    ```python linenums="8"
            return liste_mots[0] + " " * nb_espace_total
    ```

    ```python linenums="14"
                reponse = reponse + " " * (q + 1) \
    ```

    ```python linenums="17"
                reponse = reponse + " " * q \
    ```
    ////

</div>

### Partie B

Dans cette partie on cherche à déterminer après quel mot revenir à la ligne. On admet que la justification est supérieure à la longueur des mots considérés, ainsi chaque mot peut tenir sur une ligne.

<div class="sl-steps" start="5" markdown>

1. Proposer un algorithme en langage naturel permettant de déterminer après quel mot d’un texte revenir à la ligne, étant donné une certaine justification. On attend uniquement une explication précise de l’algorithme, pas sa programmation en Python.

    //// html | div.reponse
    On parcourt les mots dans l’ordre en remplissant la ligne courante&nbsp;:

    * on place le premier mot sur la ligne et on note sa longueur `L`&nbsp;;
    * pour chaque mot suivant, de longueur `m`&nbsp;: si `L + 1 + m` ne dépasse pas la justification, on l’ajoute à la ligne courante et `L` devient `L + 1 + m`&nbsp;; sinon, on revient à la ligne après le mot précédent, et ce mot commence une nouvelle ligne avec `L = m`&nbsp;;
    * on s’arrête quand tous les mots ont été placés.

    C’est un algorithme glouton&nbsp;: chaque ligne contient le plus de mots possible.
    ////

</div>

On utilise une liste de tuples pour modéliser le découpage d’un texte en différentes lignes. Par exemple, pour la liste de mots `['An', 'algorithm', 'must', 'be', 'seen', 'to', 'be', 'believed']` la liste de découpage `[(0, 2), (2, 5), (5, 7), (7, 8)]` signifie que&nbsp;:

* la première ligne sera constituée des mots d’indice de 0 à 2 (2 exclu), soit `An algorithm`&nbsp;;
* la seconde ligne des mots de 2 à 5 (5 exclu), soit `must be seen`&nbsp;;
* la troisième ligne des mots de 5 à 7 (7 exclu), soit `to be`&nbsp;;
* et la dernière ligne des mots de 7 à 8 (8 exclu), soit `believed`.

<div class="sl-steps" start="6" markdown>

1. Recopier et compléter les lignes 5 à 8 du code de la fonction `affiche_justifie`, donné ci-après, qui prend en paramètres une liste de mots, une liste de découpage et une justification puis affiche dans la console Python les lignes justifiées correspondantes.

    Remarque&nbsp;: `liste_mots[a:b]` est une tranche (ou *slice* en anglais). Elle désigne la liste extraite de la liste `liste_mots` constituée des éléments dont l’indice est compris entre `a` et `b-1` inclus.

    ```python linenums="1"
    def affiche_justifie(liste_mots: list[str],
                         decoupage: list[(int, int)],
                         justification: int) -> None:
        # début de la boucle d'affichage justifié
        for ... in decoupage:
            ligne_justifiee = \
                ajout_espace(liste_mots[ ... : ... ], ...)
            ...
    ```

    //// html | div.reponse
    ```python linenums="5"
        for (debut, fin) in decoupage:
            ligne_justifiee = \
                ajout_espace(liste_mots[debut : fin], justification)
            print(ligne_justifiee)
    ```
    ////

</div>

### Partie C

À l’usage, on se rend compte que la méthode précédente ne produit pas toujours un alignement justifié «&nbsp;esthétique&nbsp;». Pour remédier à ce problème, les typographes utilisent une formule mathématique qui mesure la qualité esthétique d’une ligne en fonction du nombre d’espaces supplémentaires ajoutées. Entre deux mots d’une même ligne il y a forcément une espace. Sont donc considérées comme espaces supplémentaires celles que l’on doit ajouter en plus.

Dans cette partie, on utilise une fonction qui mesure le défaut d’esthétique, appelé *coût inesthétique*, que l’on cherche à minimiser.

* Le coût inesthétique d’une ligne est le carré du nombre d’espaces supplémentaires nécessaires à la justification de cette ligne.
* Le coût inesthétique d’un texte pour un découpage donné est la somme du coût inesthétique de chaque ligne.

L’objectif de cette partie est, pour un texte donné, de proposer un découpage minimisant ce coût.

<div class="sl-steps" start="7" markdown>

1. Étant donné une justification de 15 caractères, la liste de mots `['An', 'algorithm', 'must', 'be', 'seen', 'to', 'be', 'believed']` et la liste de découpage `[(0, 2), (2, 4), (4, 7), (7, 8)]`, reproduire et compléter les trois dernières lignes du tableau ci-après (chaque ligne du tableau correspond à une ligne du texte découpé).

    /// html | div.center-table

    | Indice du mot de début | Indice du mot de fin + 1 | Nombre de mots | Nombre de caractères | Nombre d’espaces supplémentaires pour atteindre 15 caractères | coût |
    |:-:|:-:|:-:|:-:|:-:|:-:|
    | 0 | 2 | 2 | 11 | 3 | 9 |
    | 2 | 4 | | | | |
    | 4 | 7 | | | | |
    | 7 | 8 | | | | |

    ///
    /// caption
    Coût total du découpage&nbsp;: 147
    ///

    //// html | div.reponse
    Le nombre d’espaces supplémentaires est 15 − (nombre de caractères) − (nombre de mots − 1)&nbsp;:

    /// html | div.center-table

    | Indice du mot de début | Indice du mot de fin + 1 | Nombre de mots | Nombre de caractères | Nombre d’espaces supplémentaires pour atteindre 15 caractères | coût |
    |:-:|:-:|:-:|:-:|:-:|:-:|
    | 0 | 2 | 2 | 11 | 3 | 9 |
    | 2 | 4 | 2 | 6 | 8 | 64 |
    | 4 | 7 | 3 | 8 | 5 | 25 |
    | 7 | 8 | 1 | 8 | 7 | 49 |

    ///

    On retrouve bien le coût total 9 + 64 + 25 + 49 = 147.
    ////

1. Écrire le code d’une fonction `cout` qui prend en paramètres deux indices `i` et `j`, une liste de chaînes de caractères `liste_mots` et un entier `justification` représentant le nombre total de caractères souhaités par ligne. Elle renvoie le coût inesthétique de la ligne commençant au mot `liste_mots[i]` et finissant au mot `liste_mots[j-1]` si le nombre de caractères (espaces inter-mots comprises) de l’ensemble de ces mots est inférieur ou égal à `justification` et un million sinon.

    Exemples&nbsp;:

    ```pycon
    >>> liste_mots = ['An', 'algorithm', 'must', 'be', 'seen',
    'to', 'be', 'believed']
    >>> cout(0, 2, liste_mots, 15)
    9
    >>> cout(0, 4, liste_mots, 15)
    1000000
    >>> cout(5, 8, liste_mots, 15)
    1
    ```

    //// html | div.reponse
    ```python
    def cout(i, j, liste_mots, justification):
        nb = sum([len(mot) for mot in liste_mots[i:j]]) + (j - i - 1)
        if nb > justification:
            return 1000000
        return (justification - nb) ** 2
    ```
    ////

1. Étant donnée une liste de `n` mots (avec `n` ≥ 50), en remarquant qu’on peut revenir à la ligne ou non après chaque mot sauf le dernier, indiquer s’il est raisonnable de déterminer une solution minimisant le coût inesthétique en testant toutes ces possibilités.

    //// html | div.reponse
    Il y a 2 choix possibles après chacun des `n − 1` premiers mots, soit 2^n−1^ découpages, c’est-à-dire au moins 2^49^ ≈ 5,6 × 10^14^ possibilités pour 50 mots. Ce nombre croît exponentiellement&nbsp;: il n’est **pas raisonnable** de toutes les tester.
    ////

</div>

On pose la question à une IA générative, qui propose deux méthodes dont voici un extrait dans la capture d’écran donnée ci-après.

> **Algorithmes pour l’alignement justifié du texte**
>
> Voici deux approches courantes&nbsp;:
>
> **1. Heuristique gloutonne&nbsp;:**
>
> Les heuristiques sont des algorithmes qui ne garantissent pas de trouver la solution optimale, mais […]
>
> **2. Programmation dynamique&nbsp;:**
>
> Dans le cas de l’alignement justifié, on peut décomposer le problème en sous-problèmes correspondant à l’alignement des phrases successives.
>
> L’algorithme fonctionne en construisant une table qui stocke les coûts optimaux d’alignement pour chaque sous-problème. Pour chaque sous-problème, on considère toutes les façons possibles de découper la phrase correspondante et on calcule le coût d’alignement pour chaque découpage. Le coût optimal du sous-problème est ensuite défini comme le minimum des coûts calculés pour tous les découpages possibles.

La première méthode consiste en un algorithme glouton, la seconde utilise la programmation dynamique.

On demande alors à l’IA de générer un code en Python d’une fonction `justifie_dynamique` qui prend en paramètres une liste de chaînes de caractères `liste_mots` et un entier `justification` représentant le nombre total de caractères souhaités par ligne, en utilisant la programmation dynamique. L’IA propose alors le code ci-après.

```python linenums="1"
def justifie_dynamique(liste_mots: list[str],
                       justification: int)->list[(int,
                                                  int)]:
    """Renvoie une liste contenant un découpage de
      'liste_mots' justifiée selon 'justification'."""
    n = len(liste_mots)
    # génération de deux listes de n éléments
    cout_mini = [0] * n
    indice_retour_ligne_mini = [0] * n
    # parcours à rebours de la liste des mots
    for i in range(n-1, -1, -1):
        # initialisation du coût du découpage du ième
        # au dernier mot
        cout_mini[i] = cout(i, n, liste_mots,
                            justification)
        indice_mini = n
        # recherche d'un indice j minimisant le coût
        # total menant à la justification de i à j
        for j in range(i+1,n):
            best = cout_mini[j]\
                 + cout(i, j, liste_mots, justification)
            if best < cout_mini[i]:
                 cout_mini[i] = best
                 indice_mini = j
        indice_retour_ligne_mini[i] = indice_mini
    # reconstruction de la liste decoupage en partant
    # du premier mot indice k=0
    decoupage = []
    k = 0
    while k < n:
        decoupage.append((k,
                          indice_retour_ligne_mini[k]))
        k = indice_retour_ligne_mini[k]
    return decoupage
```

<div class="sl-steps" start="10" markdown>

1. Donner l’ordre de grandeur du nombre d’appels à la fonction `cout` lorsqu’on exécute la fonction `justifie_dynamique` en fonction de `n` le nombre de mots dans la liste.

    //// html | div.reponse
    Pour chaque `i`, on fait 1 appel (ligne 14) plus `n − 1 − i` appels dans la boucle sur `j`. Au total&nbsp;: n + (n − 1) + … + 1 = n(n + 1)/2 appels&nbsp;: l’ordre de grandeur est **quadratique**, en n².
    ////

1. Établir à partir du code de la fonction `justifie_dynamique` la relation qui existe entre les éléments de la liste `cout_mini`.

    //// html | div.reponse
    `cout_mini[i]` est le coût minimal d’un découpage des mots d’indices `i` à `n − 1`. Le code calcule, pour `i` allant de `n − 1` à 0&nbsp;:

    $$\mathrm{cout\_mini}[i] = \min\Big(\mathrm{cout}(i, n),\ \min_{i < j < n}\big(\mathrm{cout}(i, j) + \mathrm{cout\_mini}[j]\big)\Big)$$

    soit&nbsp;: on met sur la première ligne les mots `i` à `j − 1`, et on découpe au mieux la suite à partir du mot `j` (ou tous les mots restants tiennent sur une seule ligne).
    ////

1. Proposer une modification de la fonction `justifie_dynamique` pour qu’elle renvoie, en plus du découpage, le coût inesthétique de celui-ci.

    //// html | div.reponse
    Le coût du découpage optimal de tout le texte est `cout_mini[0]`&nbsp;; il suffit de remplacer la dernière ligne par&nbsp;:

    ```python linenums="34"
        return decoupage, cout_mini[0]
    ```

    (en adaptant l’annotation du type renvoyé, `tuple[list[(int, int)], int]`).
    ////

</div>


## Exercice 2 – Compression de Huffman

*Cet exercice porte sur les arbres binaires et la représentation binaire.*

L’échange de données sur les réseaux devient de plus en plus important. Il s’avère que la compression est un élément essentiel dans cet échange. On étudie ici un algorithme de compression, reposant sur le codage de Huffman.

![](assets/25-NSIPE2-2.1.svg){ .center-img }
/// caption
Figure 1. `arb_julie`, un arbre de compression.
///

Le codage de Huffman est adapté au texte à compresser car on se sert du nombre d’occurrences des caractères dans le texte. Par exemple, l’arbre de la Figure 1 a été construit pour compresser la phrase `"julie fuit la pluie"`. Le nombre associé à un ensemble de caractères correspond à la somme de leur nombre d’occurrences dans la phrase. Chaque chemin parcouru de haut en bas dans l’arbre définit le code associé au caractère présent en bas&nbsp;: ce code est constitué d’un 0 à chaque fois qu’on est allé à gauche et d’un 1 à chaque fois qu’on est allé à droite, mis bout à bout.

La compression de `"julie"` donne donc&nbsp;: `j` → `0100` (gauche, droite, gauche, gauche), `u` → `111`, `l` → `100`, `i` → `101`, `e` → `011`, soit `0100111100101011`. La compression de `" "` (caractère espace) donne `00`.

<div class="sl-steps" markdown>

1. Donner un exemple de feuille et la racine de l’arbre de la Figure 1.

    //// html | div.reponse
    * Une feuille&nbsp;: par exemple `(j,1)` (ou `(e,2)`, `(u,3)`…)&nbsp;;
    * la racine&nbsp;: `( -j-f-e-l-i-p-t-a-u,19)`.
    ////

</div>

On rappelle que la profondeur d’un nœud est égale à la distance en nombre d’arêtes entre ce nœud et la racine.

<div class="sl-steps" start="2" markdown>

1. Donner la profondeur du nœud correspondant au caractère `p` et son code binaire associé.

    //// html | div.reponse
    Depuis la racine, on va à droite, à droite, à gauche puis à gauche&nbsp;: la profondeur de `(p,1)` est **4** et son code est **`1100`**.
    ////

1. On remarque que sur la Figure 1, les nœuds associés aux caractères les plus fréquents (avec un nombre d’occurrence plus élevé) ont une profondeur plus petite. Expliquer l’intérêt de cette propriété pour le codage binaire de la phrase.

    //// html | div.reponse
    La longueur du code d’un caractère est égale à la profondeur de sa feuille. Les caractères les plus fréquents ont donc les codes les plus courts&nbsp;: comme ils apparaissent souvent, cela réduit la longueur totale du texte compressé.
    ////

</div>

On définit ci-dessous de façon incomplète la classe `Noeud`, où l’attribut `nom` est une chaîne de caractères représentant un ensemble de caractères séparés par des tirets (`-`) et où l’attribut `nb_occu` désigne la somme des nombres d’occurrences de ces caractères&nbsp;:

```python linenums="1"
class Noeud:
    def __init__(self, nom, nb_occu, fils_g, fils_d):
        ....nom = nom
        ....nb_occu = nb_occu
        ....fils_g = fils_g
        ....fils_d = fils_d

    def __str__(self):
        """
        Renvoie une chaine contenant les donnees
        du noeud (nom et nombre d'occurrences)
        """
        return '(' + ... .nom + ',' + str(...) + ')'
```

<div class="sl-steps" start="4" markdown>

1. Recopier et compléter les lignes 3, 4, 5, 6 et 13 de la classe `Noeud` ci-dessus.

    //// html | div.reponse
    ```python linenums="1" hl_lines="3 4 5 6 13"
    class Noeud:
        def __init__(self, nom, nb_occu, fils_g, fils_d):
            self.nom = nom
            self.nb_occu = nb_occu
            self.fils_g = fils_g
            self.fils_d = fils_d

        def __str__(self):
            """
            Renvoie une chaine contenant les donnees
            du noeud (nom et nombre d'occurrences)
            """
            return '(' + self.nom + ',' + str(self.nb_occu) + ')'
    ```
    ////

</div>

On souhaite créer une fonction `liste_occurrences` qui à partir d’une chaîne de caractères `chaine` renvoie la liste des tuples `(c, nb_occu)` où `c` est un caractère apparaissant dans `chaine` et `nb_occu` est son nombre d’occurrences. Cette liste permettra par la suite de construire l’arbre qui codera chaque caractère comme en Figure 1.

Exemple&nbsp;:

```pycon
>>> liste_occurrences('julie fuit la pluie')
[('j', 1), ('u', 3), ('l', 3), ('i', 3), ('e', 2),
 (' ', 3), ('f', 1), ('t', 1), ('a', 1), ('p', 1)]
```

```python linenums="1"
def liste_occurrences(chaine):
    dico = ...
    for c in chaine:
        if c in ...:
            dico[c] = dico[c] + 1
        else:
            ...
    liste_res = ...
    for cle in dico:
        liste_res....
    return ...
```

<div class="sl-steps" start="5" markdown>

1. Recopier et compléter le code de la fonction `liste_occurrences` ci-dessus.

    //// html | div.reponse
    ```python linenums="1"
    def liste_occurrences(chaine):
        dico = {}
        for c in chaine:
            if c in dico:
                dico[c] = dico[c] + 1
            else:
                dico[c] = 1
        liste_res = []
        for cle in dico:
            liste_res.append((cle, dico[cle]))
        return liste_res
    ```
    ////

</div>

Pour élaborer l’arbre du codage de Huffman, on doit regrouper les nœuds en prenant toujours les deux nœuds de plus faible nombre d’occurrences. On va donc dans un premier temps faire un tri par insertion de la liste des tuples `(c, nb_occu)`, par ordre croissant de nombre d’occurrences.

On rappelle que la méthode `insert` de la classe `list`, utilisable avec la syntaxe&nbsp;: `l.insert(i, ele)`, permet d’insérer à la position `i` l’élément `ele` dans la liste `l`.

Par exemple&nbsp;:

```pycon
>>> l = [0, 2, 4]
>>> l.insert(1, 8)
>>> l
[0, 8, 2, 4]
```

Le début de la fonction `tri_liste` est donné ci-dessous&nbsp;:

```python linenums="1"
def tri_liste(liste_a_trier):
    liste_triee = []
    for i in range(0, ...):
        element = liste_a_trier[i]
        ...
        while (j < len(liste_triee) and
                element[1] >= liste_triee[j][1]):
            ...
        liste_triee.insert(..., ...)
    return liste_triee
```

<div class="sl-steps" start="6" markdown>

1. Recopier et compléter le code de la fonction `tri_liste` ci-dessus.

    //// html | div.reponse
    ```python linenums="1"
    def tri_liste(liste_a_trier):
        liste_triee = []
        for i in range(0, len(liste_a_trier)):
            element = liste_a_trier[i]
            j = 0
            while (j < len(liste_triee) and
                    element[1] >= liste_triee[j][1]):
                j = j + 1
            liste_triee.insert(j, element)
        return liste_triee
    ```
    ////

1. Une fois la liste triée, il faut ensuite transformer la liste de tuples en liste de nœuds. Écrire la fonction `conversion_en_noeuds` qui convertit une liste de tuples en liste de nœuds.

    //// html | div.reponse
    Chaque caractère devient une feuille (sans fils)&nbsp;:

    ```python
    def conversion_en_noeuds(liste):
        return [Noeud(c, nb_occu, None, None) for (c, nb_occu) in liste]
    ```
    ////

</div>

Afin de simplifier l’élaboration de l’arbre du codage de Huffman, on doit créer une fonction qui insère un nouveau nœud dans une liste de nœuds déjà triée par ordre croissant sur le nombre d’occurrences (attribut `nb_occu`).

```python linenums="1"
def insere_noeud(noeud, liste_noeud):
    j = 0
    while j < len(liste_noeud) and ... > ...:
        ...
    liste_noeud.insert(..., ...)
```

<div class="sl-steps" start="8" markdown>

1. Recopier et compléter le code de la fonction `insere_noeud` qui modifie la liste `liste_noeud` passée en paramètre.

    //// html | div.reponse
    ```python linenums="1"
    def insere_noeud(noeud, liste_noeud):
        j = 0
        while j < len(liste_noeud) and noeud.nb_occu > liste_noeud[j].nb_occu:
            j = j + 1
        liste_noeud.insert(j, noeud)
    ```
    ////

</div>

On va à présent créer l’arbre du codage de Huffman à partir de la liste des nœuds triée par nombre d’occurrences croissant, avec la méthode décrite ci-dessous.

Répéter les trois opérations suivantes jusqu’à ce que la liste ne soit plus composée que d’un seul nœud (la racine)&nbsp;:

* extraire de la liste les deux nœuds dont le nombre d’occurrences est le plus faible&nbsp;;
* créer un nœud père permettant de regrouper ces deux nœuds&nbsp;;
* insérer ce nœud père dans la liste.

Par exemple, la Figure 1 a été obtenue en commençant par créer le nœud `'j-f'`, les nœuds `j` et `f` ayant pour nombre d’occurrences 1.

```python linenums="1"
def construit_arbre(liste):
    while ... > 1:
        noeud1 = liste.pop(0)
        noeud2 = liste.pop(0)
        nom_noeud_pere = noeud1.nom + "-" + noeud2.nom
        nb_occu_noeud_pere = ...
        noeud_pere = Noeud(...)
        insere_noeud(..., liste)
    return ...
```

On rappelle que la méthode `pop` de la classe `list`, utilisable avec la syntaxe&nbsp;: `l.pop(i)`, permet de retirer et renvoyer l’élément à la position `i` dans la liste `l`.

Par exemple&nbsp;:

```pycon
>>> l = [0, 8, 2, 4]
>>> l.pop(1)
8
>>> l
[0, 2, 4]
```

<div class="sl-steps" start="9" markdown>

1. Recopier et compléter le code de la fonction `construit_arbre`, qui renvoie le nœud correspondant à la racine de l’arbre.

    //// html | div.reponse
    ```python linenums="1"
    def construit_arbre(liste):
        while len(liste) > 1:
            noeud1 = liste.pop(0)
            noeud2 = liste.pop(0)
            nom_noeud_pere = noeud1.nom + "-" + noeud2.nom
            nb_occu_noeud_pere = noeud1.nb_occu + noeud2.nb_occu
            noeud_pere = Noeud(nom_noeud_pere, nb_occu_noeud_pere, noeud1, noeud2)
            insere_noeud(noeud_pere, liste)
        return liste[0]
    ```
    ////

</div>

On considère que l’on dispose d’une fonction `codage_arbre`, qui à partir d’un arbre donné en paramètre renvoie une structure telle que dans l’exemple suivant qui utilise `arb_julie`, l’arbre de la Figure 1.

Exemple&nbsp;:

```pycon
>>> codage_arbre(arb_julie)
{' ': '00', 'j': '0100', 'f': '0101', 'e': '011', 'l': '100',
 'i': '101', 'p': '1100', 't': '11010', 'a': '11011',
 'u': '111'}
```

<div class="sl-steps" start="10" markdown>

1. Indiquer la structure de données dont il s’agit.

    //// html | div.reponse
    C’est un **dictionnaire**, qui associe à chaque caractère (clé) son code binaire (valeur).
    ////

1. Écrire une fonction `compresse` qui, à partir du texte et de la structure renvoyée par `codage_arbre`, renvoie la suite binaire sous forme d’une chaîne de caractères représentant le texte compressé.

    Par exemple on devrait obtenir&nbsp;:

    ```pycon
    >>> compresse('julie', {' ': '00', 'j': '0100', 'f':
    '0101', 'e': '011', 'l': '100', 'i': '101', 'p': '1100',
    't': '11010', 'a': '11011', 'u': '111'})
    '0100111100101011'
    ```

    //// html | div.reponse
    ```python
    def compresse(texte, codage):
        resultat = ''
        for c in texte:
            resultat = resultat + codage[c]
        return resultat
    ```
    ////

</div>


## Exercice 3 – Parc d’attractions

*Cet exercice porte sur la programmation objet en langage Python, les graphes et les bases de données.*

### Partie A

Nous avons représenté un parc d’attractions par un graphe. Les sommets de ce graphe sont des attractions. Chaque attraction a une durée (en minutes). Les arêtes de ce graphe représentent la durée (en minutes) pour aller d’une attraction à une autre. Dans ce parc d’attractions, toutes les attractions ont des noms uniques.

![](assets/25-NSIPE2-3.1.svg){ .center-img }
/// caption
Figure 1. Parc d’attractions.
///

Les attractions sont représentées par des objets de la classe `Attraction` dont le code est donné ci-dessous.

```python linenums="1"
class Attraction:
    def __init__(self, nom, duree):
        self.nom = nom
        self.duree = duree
        self.voisines = []
```

Le graphe précédent peut être représenté, d’une façon incomplète, en langage Python ainsi&nbsp;:

```python linenums="1"
a1 = Attraction("Grand huit", 11)
a2 = Attraction("Petits chevaux", 6)
a3 = Attraction("Train fantôme", 9)
a4 = Attraction("Grande roue", 10)
a1.voisines = [(a2,7), (a3,5)]
a2.voisines = [(a1,7), (a3,3), (a4,4)]
a3.voisines = [(a1,5), (a2,3), (a4,6)]
a4.voisines = ...
```

Par mesure de sécurité, les gérants du parc d’attractions ont ralenti la vitesse de rotation de la grande roue. Sa durée est maintenant de 12 minutes.

<div class="sl-steps" markdown>

1. En considérant la modélisation du parc d’attractions ci-dessus, écrire une ligne de code permettant de faire cette modification.

    //// html | div.reponse
    ```python
    a4.duree = 12
    ```
    ////

1. Donner et expliquer la valeur de l’expression `a2.voisines[2][1]`.

    //// html | div.reponse
    `a2.voisines[2]` est le tuple `(a4, 4)` (troisième voisine des Petits chevaux)&nbsp;; son élément d’indice 1 est **4**&nbsp;: c’est la durée, en minutes, du trajet entre les Petits chevaux et la Grande roue.
    ////

1. Expliquer la ligne 7 de ce code.

    //// html | div.reponse
    Elle définit les voisines du Train fantôme (`a3`)&nbsp;: le Grand huit à 5&nbsp;minutes, les Petits chevaux à 3&nbsp;minutes et la Grande roue à 6&nbsp;minutes.
    ////

1. Recopier et compléter la ligne 8 de ce code.

    //// html | div.reponse
    ```python linenums="8"
    a4.voisines = [(a2,4), (a3,6)]
    ```
    ////

1. Expliquer pourquoi cette modélisation du parc d’attractions est réalisée avec un graphe non orienté.

    //// html | div.reponse
    Les allées du parc peuvent être parcourues dans les deux sens, avec la même durée&nbsp;: si on peut aller de A à B en un certain temps, on peut aller de B à A dans le même temps. Il n’est donc pas utile d’orienter les arêtes.
    ////

</div>

Pour faciliter la gestion du parc d’attractions, ses dirigeants proposent aux usagers des balades dans le parc. Une balade est un chemin du graphe représentant le parc d’attractions. Les usagers choisissant une balade doivent faire les attractions dans l’ordre de parcours du chemin. La durée d’une balade est la durée totale pour parcourir la balade, c’est-à-dire la somme des durées de ses sommets et de ses arêtes.

En langage Python, on modélise une balade par un tableau de sommets du graphe. Par exemple, le tableau `[a1, a2, a3, a1, a3]` est une balade du graphe précédent.

<div class="sl-steps" start="6" markdown>

1. Calculer la durée en minutes de la balade représentée par le tableau `[a1, a2, a3]` et expliquer le calcul effectué en une phrase.

    //// html | div.reponse
    On additionne les durées des trois attractions et des deux trajets&nbsp;: 11 + 6 + 9 (attractions) + 7 + 3 (trajets Grand huit → Petits chevaux → Train fantôme) = **36 minutes**.
    ////

1. Expliquer pourquoi le tableau `[a2, a1, a4, a3]` n’est pas une balade du parc d’attractions.

    //// html | div.reponse
    Le Grand huit (`a1`) et la Grande roue (`a4`) ne sont pas reliés par une arête&nbsp;: on ne peut pas passer directement de l’un à l’autre, ce n’est donc pas un chemin du graphe.
    ////

</div>

On considère qu’il est possible de comparer des objets de la classe `Attraction` entre eux à l’aide de l’opérateur `==`.

<div class="sl-steps" start="8" markdown>

1. Écrire une fonction `sont_voisines` qui prend comme arguments deux attractions de la classe `Attraction` et qui renvoie `True` si ces deux attractions sont voisines et `False` sinon.

    //// html | div.reponse
    ```python
    def sont_voisines(attr1, attr2):
        for (voisine, duree) in attr1.voisines:
            if voisine == attr2:
                return True
        return False
    ```
    ////

1. Écrire une fonction `est_balade` qui prend comme argument un tableau de sommets de type `Attraction` et qui renvoie `True` si ce tableau est une balade et `False` sinon.

    //// html | div.reponse
    Deux attractions consécutives doivent toujours être voisines&nbsp;:

    ```python
    def est_balade(tab):
        for i in range(len(tab) - 1):
            if not sont_voisines(tab[i], tab[i+1]):
                return False
        return True
    ```
    ////

</div>

Les gérants du parc d’attractions souhaitent automatiser la création de balades, de telle sorte que désormais chaque attraction apparaisse au maximum une fois dans la balade. Pour cela, ils proposent de faire un parcours de graphe à partir d’une des attractions du parc, avec un tableau pouvant représenter une balade en paramètre. Pendant le parcours du graphe, si une attraction est atteignable depuis la dernière attraction placée dans la balade, alors elle est ajoutée à la balade.

Le code suivant est proposé&nbsp;:

```python linenums="1"
def parcours(attr, deja_vues, balade, nb):
    if not attr.nom in deja_vues:
        deja_vues[attr.nom] = True
        if nb == 0 or sont_voisines(attr, balade[nb-1]):
            balade[nb] = attr
            nb = nb + 1
        for voisine in attr.voisines:
            nb = parcours(voisine[0], deja_vues, balade, nb)
    return nb
```

<div class="sl-steps" start="10" markdown>

1. Donner le type de parcours effectué par la fonction `parcours` ci-dessus.

    //// html | div.reponse
    C’est un **parcours en profondeur** (récursif)&nbsp;: on explore entièrement depuis une voisine avant de passer à la suivante.
    ////

</div>

Chaque attraction apparaît au maximum une fois dans une balade. Ainsi, un tableau représentant la balade peut être initialisé à `[None, None, None, None]` si le parc d’attractions n’a que 4 attractions. Si à l’issue du parcours, les attractions n’ont pas été toutes utilisées, il sera possible de créer une copie partielle du tableau contenant uniquement les éléments différents de `None`.

<div class="sl-steps" start="11" markdown>

1. Déterminer ce que contient le tableau `balade` après l’exécution du code ci-dessous, en utilisant les variables `a1`, `a2`, `a3` et `a4`&nbsp;:

    ```pycon
    >>> balade = [ None for _ in range(4) ]
    >>> parcours(a4, {}, balade, 0)
    ```

    //// html | div.reponse
    On place `a4`, puis on visite sa première voisine `a2` (voisine de `a4`, ajoutée), puis la première voisine de `a2`, `a1` (ajoutée), puis la voisine non vue de `a1`, `a3` (voisine de `a1`, ajoutée)&nbsp;:

    `balade` contient `[a4, a2, a1, a3]`.
    ////

1. Déterminer maintenant ce que contient le tableau `tableau` après l’exécution du code ci-dessous&nbsp;:

    ```pycon
    >>> a2.voisines = [(a1,7), (a3,3)]
    >>> a4.voisines = [(a3,6)]
    >>> tableau = [ None for _ in range(4) ]
    >>> parcours(a3, {}, tableau, 0)
    ```

    //// html | div.reponse
    On place `a3`, puis on visite `a1` (voisine de `a3`, ajoutée), puis `a2` (voisine de `a1`, ajoutée). On revient ensuite en `a3` et on visite `a4`&nbsp;: mais `#!py sont_voisines(a4, a2)` vaut maintenant `False` (`a2` n’est plus dans `a4.voisines`), donc `a4` n’est pas ajoutée.

    `tableau` contient `[a3, a1, a2, None]`.
    ////

1. Déduire des appels à la fonction `parcours` le nom de la structure de données utilisée pour la variable `deja_vues` et expliquer en une phrase son rôle.

    //// html | div.reponse
    `deja_vues` est un **dictionnaire** (initialisé à `{}`)&nbsp;: il mémorise les noms des attractions déjà visitées pour ne pas les traiter deux fois (et éviter un parcours infini dans un graphe comportant des cycles).
    ////

</div>

### Partie B

Dans cette partie de l’exercice, on pourra utiliser les clauses du langage SQL pour&nbsp;:

* construire des requêtes d’interrogation à l’aide de `SELECT`, `FROM`, `WHERE` (avec les opérateurs logiques `AND`, `OR`), `JOIN ... ON`&nbsp;;
* construire des requêtes d’insertion et de mise à jour à l’aide de `UPDATE`, `INSERT`, `DELETE`&nbsp;;
* affiner les recherches à l’aide de `DISTINCT`, `ORDER BY`.

Les visiteurs qui sont d’accord reçoivent un bracelet magnétique à l’entrée du parc d’attractions. Ce bracelet permet de les identifier et de les prendre en photos à différents points clés des attractions. Ces photos leur sont ensuite proposées à la vente. Le système est calibré pour ne pas prendre de photos des personnes ne le souhaitant pas. Les données personnelles associées sont stockées en France et les utilisateurs disposent, conformément à la loi, d’un droit de consultation, de retrait et de rectification.

Pour gérer ces photos et leur vente, le parc d’attractions utilise une base de données. La Figure 2 présente une représentation des trois relations de cette base dont les clés primaires sont les attributs soulignés, appelés `id` dans chaque relation et dont les clés étrangères sont précédées d’un caractère `#`. Pour chaque attribut est indiqué le nom de l’attribut, et son type après le symbole `:`&nbsp;: le type `int` représente des entiers, le type `text` des chaînes de caractères et le type `float` des nombres flottants.

![](assets/25-NSIPE2-3.2.svg){ .center-img }
/// caption
Figure 2. Représentation des relations de la base de données utilisée.
///

L’attribut `date` de la relation `visiteur` est une chaîne de caractères au format `'année-mois-jour'`, l’année étant écrite sur 4 chiffres, le mois sur 2 chiffres et le jour sur 2 chiffres. Par exemple, le 1^er^ février 2025 sera représenté par la chaîne de caractères `'2025-02-01'`. L’attribut `heure` de la relation `photo` est une chaîne de caractères au format `'heures:minutes'`, en utilisant 2 chiffres pour les heures et 2 chiffres pour les minutes. Par exemple, l’heure 5 heures 49 minutes sera représentée par `'05:49'`.

<div class="sl-steps" start="14" markdown>

1. Expliquer ce qu’est une clé primaire, puis ce qu’est une clé étrangère.

    //// html | div.reponse
    * Une **clé primaire** est un attribut (ou un ensemble d’attributs) qui identifie de manière unique chaque enregistrement d’une relation&nbsp;: deux lignes ne peuvent pas avoir la même valeur de clé primaire.
    * Une **clé étrangère** est un attribut d’une relation qui fait référence à la clé primaire d’une autre relation&nbsp;; ses valeurs doivent correspondre à des enregistrements existants de cette autre relation (par exemple `id_visiteur` dans `photo` fait référence à `id` dans `visiteur`).
    ////

1. Écrire une requête en langage SQL qui permet d’obtenir les noms et prénoms des visiteurs présents le 11 janvier 2025 sans doublons.

    //// html | div.reponse
    ```sql
    SELECT DISTINCT nom, prenom
    FROM visiteur
    WHERE date = '2025-01-11';
    ```
    ////

</div>

En langage SQL, les opérateurs de comparaison classiques peuvent être utilisés pour comparer des chaînes de caractères entre elles. Par exemple, la condition `'2025-01-01' > '2024-01-01'` serait évaluée à vrai.

La fonction d’agrégation `SUM` permet de renvoyer la somme des valeurs d’un attribut. Par exemple, le code ci-dessous permet de déterminer le prix total des photos de la relation `photo`&nbsp;:

```sql
SELECT SUM(prix)
FROM photo;
```

Un visiteur, Alan TURING, est venu plusieurs fois dans le parc d’attractions en 2024. À chaque visite, il a acheté toutes les photos proposées.

<div class="sl-steps" start="16" markdown>

1. Écrire une requête en langage SQL qui permet d’obtenir la somme totale de ce qu’Alan TURING a payé pour des photos au parc d’attractions en 2024.

    //// html | div.reponse
    ```sql
    SELECT SUM(photo.prix)
    FROM photo
    JOIN visiteur ON visiteur.id = photo.id_visiteur
    WHERE visiteur.nom = 'TURING' AND visiteur.prenom = 'Alan'
      AND visiteur.date >= '2024-01-01' AND visiteur.date <= '2024-12-31';
    ```
    ////

</div>

Suite à un problème technique, les gérants ont utilisé la requête suivante&nbsp;:

```sql
SELECT visiteur.nom, prenom
FROM visiteur JOIN photo
  ON visiteur.id = photo.id_visiteur
JOIN attraction
  ON attraction.id = photo.id_attraction
WHERE attraction.nom = 'Grande roue'
  AND heure = '12:34'
  AND date = '2024-07-26';
```

<div class="sl-steps" start="17" markdown>

1. Expliquer ce qu’ils voulaient savoir.

    //// html | div.reponse
    Ils voulaient connaître les noms et prénoms des visiteurs photographiés sur la Grande roue le 26 juillet 2024 à 12&nbsp;h&nbsp;34, c’est-à-dire les personnes qui se trouvaient dans la Grande roue au moment du problème technique (pour les contacter, par exemple).
    ////

</div>

Les gérants du parc d’attractions décident d’étoffer leur offre d’achat de photos en proposant pour un cliché plusieurs formats et supports (A5, A6, poster, porte-clé, …).

<div class="sl-steps" start="18" markdown>

1. Proposer des modifications de la base de données précédente pour qu’elle puisse prendre en charge cette nouvelle offre.

    //// html | div.reponse
    Le prix ne dépend plus seulement de la photo mais aussi du support choisi. On peut&nbsp;:

    * créer une relation <b>support</b>(<u>id</u>&nbsp;: int, libelle&nbsp;: text, prix&nbsp;: float) qui liste les formats proposés (A5, A6, poster, porte-clé…) avec leur prix&nbsp;;
    * créer une relation <b>achat</b>(<u>id</u>&nbsp;: int, #id_photo&nbsp;: int, #id_support&nbsp;: int, quantite&nbsp;: int) qui enregistre, pour chaque photo, les supports commandés&nbsp;;
    * retirer l’attribut `prix` de la relation `photo` (le prix d’un achat se déduit du support et de la quantité).
    ////

</div>
