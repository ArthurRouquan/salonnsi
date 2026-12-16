---
hide:
  - navigation
---

[:lucide-arrow-left: Retour aux sujets](../index.md#sujets-2025){ .retour }

# Sujet 2025 Métropole Jour 2

/// html | div.pdf-links
[:lucide-file-down: Sujet complet](../pdfs/25-NSIJ2ME1.pdf){ download="25-NSIJ2ME1.pdf" }
[:lucide-file-down: Exercice 1](../pdfs/25-NSIJ2ME1-1.pdf){ download="25-NSIJ2ME1-1.pdf" }
[:lucide-file-down: Exercice 2](../pdfs/25-NSIJ2ME1-2.pdf){ download="25-NSIJ2ME1-2.pdf" }
[:lucide-file-down: Exercice 3](../pdfs/25-NSIJ2ME1-3.pdf){ download="25-NSIJ2ME1-3.pdf" }
///


## Exercice 1 – Codage de Shannon-Fano

*Cet exercice porte sur les arbres binaires et la programmation Python.*

Le codage de Shannon-Fano est un système de codage utilisé pour la compression sans pertes de données. Il a été mis au point par Robert Fano d’après une idée de Claude Shannon.

### Partie A

Dans cette partie, on va étudier l’utilisation des arbres de codage.

Un arbre de codage est un arbre binaire où chaque feuille contient un symbole du texte que l’on souhaite coder. Le code binaire d’un symbole s’obtient alors en concaténant les 0 et les 1 sur les branches qui mènent de la racine à la feuille contenant ce symbole. Par exemple, pour l’arbre de codage donné en figure 1, le symbole `c` est codé par le mot binaire `1101`, tandis que `d` est codé par le mot binaire `11000`. Les codes binaires des symboles ne sont donc pas tous de la même taille. Pour décoder un mot binaire, il suffit de descendre dans l’arbre, depuis la racine, selon les 0 et les 1 qu’on lit jusqu’à trouver une feuille (et donc un symbole), puis de recommencer avec la suite du mot binaire pour décoder les symboles suivants.

![](assets/25-NSIJ2ME1-1.1.svg){ .center-img }
/// caption
Figure 1. Exemple d’arbre de codage.
///

<div class="sl-steps" markdown>

1. Écrire le mot binaire qui sera utilisé pour encoder le caractère espace, représenté par le symbole `_` dans l’arbre.

    //// html | div.reponse
    `010`
    ////

2. Déterminer le texte codé par le mot binaire `0001110101111110011001`.

    //// html | div.reponse
    On découpe le mot en descendant dans l’arbre&nbsp;: `00` | `011` | `1010` | `1111` | `11001` | `1001`, soit e, s, p, i, o, n&nbsp;: le texte est **espion**.
    ////

3. Citer le type de parcours de l’arbre qui permettrait d’obtenir les symboles classés par taille d’encodage croissante.

    //// html | div.reponse
    Le **parcours en largeur**&nbsp;: il visite les nœuds niveau par niveau, donc les feuilles par profondeur croissante, et la profondeur d’une feuille est la longueur de son code.
    ////

</div>

### Partie B

Dans cette partie, on va utiliser le codage de Shannon-Fano pour encoder le texte&nbsp;:

```text
je pense, donc je suis
```

Dans la méthode de Shannon-Fano, l’arbre de codage est calculé pour un texte donné par l’algorithme suivant.

* Étape 1&nbsp;: classer les symboles du texte par nombre d’occurrences croissant&nbsp;;
* Étape 2&nbsp;: en gardant le classement obtenu, séparer les symboles en deux sous-groupes de sorte que les totaux des nombres d’occurrences soient les plus proches possibles dans les deux sous-groupes&nbsp;;
* Étape 3&nbsp;: placer tous les symboles du premier groupe dans le fils gauche (côté étiqueté par `1`), et ceux du second groupe dans le fils droit (côté étiqueté par `0`)&nbsp;;
* Étape 4&nbsp;: recommencer récursivement pour chacun des sous-groupes jusqu’à ce qu’ils n’aient plus qu’un seul symbole&nbsp;; on a alors une feuille étiquetée par ce symbole.

Après avoir classé les symboles par nombre d’occurrences croissant (étape 1), on obtient le tableau suivant&nbsp;:

<div class="center-table" markdown>
| symbole | i | u | c | o | d | , | p | n | j | s | _ | e |
|:---|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| nombre d’occurrences | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 2 | 2 | 3 | 4 | 4 |
</div>

<div class="sl-steps" start="4" markdown>

4. Justifier par le calcul que l’étape 2 mène à la situation illustrée par la figure 2.

    ![](assets/25-NSIJ2ME1-1.2.svg){ .center-img }
    /// caption
    Figure 2. Le résultat de l’étape 2.
    ///

    //// html | div.reponse
    Le total des occurrences est $7 \times 1 + 2 \times 2 + 3 + 4 + 4 = 22$, la moitié est 11. En cumulant dans l’ordre&nbsp;: 1, 2, 3, 4, 5, 6, 7 (jusqu’à p), 9 (n), 11 (j). Le groupe i, u, c, o, d, ‘,’, p, n, j totalise exactement 11 et le groupe s, _, e aussi (3 + 4 + 4 = 11)&nbsp;: c’est la séparation la plus équilibrée possible.
    ////

</div>

En appliquant l’algorithme de Shannon-Fano, on peut obtenir l’arbre de la figure 3.

![](assets/25-NSIJ2ME1-1.3.svg){ .center-img }
/// caption
Figure 3. Arbre de codage obtenu par l’algorithme de Shannon-Fano.
///

On rappelle qu’un arbre réduit à un seul nœud, c’est-à-dire réduit à une feuille, est de hauteur 0.

<div class="sl-steps" start="5" markdown>

5. Donner la hauteur de l’arbre de la figure 3 et préciser dans le contexte de l’exercice ce qu’elle représente.

    //// html | div.reponse
    La hauteur est **5** (feuilles o et d). C’est la longueur, en bits, du code le plus long.
    ////

</div>

On rappelle que dans le code ASCII, chaque symbole est codé sur un octet.

<div class="sl-steps" start="6" markdown>

6. Justifier, en comparant le codage ASCII et le codage de Shannon-Fano, que ce second codage permet d’utiliser environ deux fois moins d’octets pour le texte&nbsp;:

    ```text
    je pense, donc je suis
    ```

    //// html | div.reponse
    * En ASCII&nbsp;: 22 symboles, donc 22 octets (176 bits).
    * Avec Shannon-Fano, on multiplie chaque nombre d’occurrences par la longueur du code&nbsp;:
        * i, u, c, ‘,’, p&nbsp;: 5 × 4 = 20 bits&nbsp;;
        * o, d&nbsp;: 2 × 5 = 10 bits&nbsp;;
        * n, j&nbsp;: 2 × 2 × 4 = 16 bits&nbsp;;
        * s&nbsp;: 3 × 3 = 9 bits, _&nbsp;: 4 × 3 = 12 bits, e&nbsp;: 4 × 2 = 8 bits.

    Soit 75 bits, c’est-à-dire 10 octets environ, au lieu de 22&nbsp;: un peu plus de deux fois moins.
    ////

7. Dessiner, en vous inspirant de l’arbre de la figure 1, un arbre de codage qui permettrait d’encoder le mot «&nbsp;chiffrer&nbsp;» en utilisant l’algorithme de Shannon-Fano.

    //// html | div.reponse
    Occurrences&nbsp;: c, h, i, e une fois, f et r deux fois (total 8). On classe c, h, i, e, f, r, puis on sépare en {c, h, i, e} (4) et {f, r} (4), puis {c, h} et {i, e}, etc.&nbsp;:

    ![](assets/25-NSIJ2ME1-1.7C.svg){ .center-img }

    Codes&nbsp;: c = 111, h = 110, i = 101, e = 100, f = 01, r = 00 (l’ordre des symboles de même effectif peut varier).
    ////

</div>

### Partie C

Dans cette partie, on souhaite écrire une fonction Python qui donnera le mot binaire obtenu pour coder un texte avec l’algorithme de Shannon-Fano. On commence par la fonction `creer_dico_occ`&nbsp;:

```python linenums="1"
def creer_dico_occ(texte):
    """renvoie un dictionnaire dont les clés sont les
    symboles de texte et les valeurs associées leur
    nombre d'occurences dans texte"""
    dico = {}
    for symbole in texte:
        if symbole in dico:
            dico[symbole] = ...
        else:
            dico[symbole] = ...
    return dico
```

<div class="sl-steps" start="8" markdown>

8. Recopier et compléter les lignes 8 et 10 du code de la fonction `creer_dico_occ`.

    //// html | div.reponse
    ```python linenums="8"
                dico[symbole] = dico[symbole] + 1
            else:
                dico[symbole] = 1
    ```
    ////

</div>

On dispose d’une fonction `creer_tab_trie` qui prend en paramètre un dictionnaire construit avec la fonction `creer_dico_occ` et qui renvoie une liste de tuples classés dans l’ordre croissant d’occurrences des symboles.

Par exemple&nbsp;:

```pycon
>>> texte = 'je pense, donc je suis'
>>> dico = creer_dico_occ(texte)
>>> creer_tab_trie(dico)
[('i', 1), ('u', 1), ('c', 1), ('o', 1), ('d', 1), (',', 1),
('p', 1), ('n', 2), ('j', 2), ('s', 3), (' ', 4), ('e', 4)]
```

<div class="sl-steps" start="9" markdown>

9. Écrire une fonction `somme_occ` qui prend en paramètres un tableau `tab` de tuples `(symbole, nb_occ)` et qui renvoie la somme des nombres d’occurrences des symboles du tableau. Les tuples utilisés sont de même structure que l’élément renvoyé dans l’exemple précédent.

    //// html | div.reponse
    ```python
    def somme_occ(tab):
        total = 0
        for symbole, nb_occ in tab:
            total = total + nb_occ
        return total
    ```
    ////

</div>

On suppose pour la suite qu’on dispose d’une fonction `separe` qui sépare un tableau trié en deux sous-tableaux de manière à ce que les sommes de ces derniers soient les plus proches possible&nbsp;:

```python linenums="1"
def separe(tab):
    moitie = somme_occ(tab) // 2
    somme = 0
    i = 0
    while moitie > somme:
        somme = somme + tab[i][1]
        i = i + 1
    tab1 = [tab[k] for k in range(0, i)]
    tab2 = [tab[k] for k in range(i, len(tab))]
    return tab1, tab2
```

<div class="sl-steps" start="10" markdown>

10. Recopier et compléter les lignes 9 et 11 du code de la fonction récursive `shannon` qui prend en paramètres un caractère `symbole` et un tableau trié `tab` et qui renvoie l’écriture binaire associée à `symbole` dans le tableau `tab`.

    ```python linenums="1"
    def shannon(symbole, tab):
        """renvoie l'écriture binaire associée à symbole
        dans le tableau trié tab"""
        if len(tab) == 1:
            return ""
        else:
            t1, t2 = separe(tab)
            if symbole in [elt[0] for elt in t1]:
                return "1" + ...
            else:
                return "0" + ...
    ```

    //// html | div.reponse
    ```python linenums="9"
                return "1" + shannon(symbole, t1)
            else:
                return "0" + shannon(symbole, t2)
    ```
    ////

11. Décrire ce qui garantit la terminaison de la fonction récursive `shannon`.

    //// html | div.reponse
    Chaque appel récursif porte sur `t1` ou `t2`, qui sont des parties de `tab` strictement plus petites que lui (tant que `separe` donne deux groupes non vides). La taille du tableau diminue donc à chaque appel et finit par valoir 1, cas de base où la fonction renvoie `""` sans appel récursif.

    (Remarque&nbsp;: avec la fonction `separe` fournie, le second groupe peut être vide si le dernier symbole est très fréquent, par exemple pour `[('a', 1), ('b', 3)]`&nbsp;; la terminaison suppose donc que ce cas ne se présente pas.)
    ////

12. Écrire une fonction `encode_shannon` qui prend en paramètre un texte de type `str` et renvoie un mot binaire de type `str` obtenu après encodage par l’algorithme de Shannon-Fano. On pourra utiliser les fonctions vues précédemment qui sont recensées ci-après.

    * `creer_dico_occ(texte)`&nbsp;: renvoie un dictionnaire dont les clés sont les symboles du texte et les valeurs associées leur nombre d’occurrences&nbsp;;
    * `creer_tab_trie(dico)`&nbsp;: renvoie la liste créée à partir d’un dictionnaire de couples `(symbole, nb_occ)`&nbsp;;
    * `separe(tab)`&nbsp;: renvoie le tuple composé des 2 sous-tableaux triés avec des sommes d’occurrences proches&nbsp;;
    * `shannon(symbole, tab)`&nbsp;: renvoie l’écriture binaire associée au symbole dans le tableau trié `tab`.

    //// html | div.reponse
    ```python
    def encode_shannon(texte):
        tab = creer_tab_trie(creer_dico_occ(texte))
        mot = ""
        for symbole in texte:
            mot = mot + shannon(symbole, tab)
        return mot
    ```
    ////

</div>

## Exercice 2 – Ludothèque municipale

*Cet exercice porte sur les bases de données relationnelles, le langage SQL et la programmation.*

Une ludothèque municipale a décidé de moderniser sa gestion en créant une base de données informatique. Cette base de données permettra de suivre les jeux disponibles, les emprunts effectués par les adhérents, ainsi que les avis laissés sur les différents jeux. Pour commencer, quatre tables principales ont été identifiées&nbsp;: `jeu`, `adherent`, `emprunt` et `avis`. Ces tables et leurs relations vont permettre de stocker toutes les informations essentielles au bon fonctionnement de la ludothèque. On va considérer que la ludothèque n’a **qu’un exemplaire** de chaque jeu (deux jeux de la ludothèque ne peuvent donc pas avoir le même nom).

![](assets/25-NSIJ2ME1-2.1.svg){ .center-img }
/// caption
Figure 1. La base de données de la ludothèque.
///

Dans la figure ci-dessus, les clés primaires de chacune des tables sont soulignées et les clés étrangères sont précédées du symbole #.

Dans cet exercice, on pourra utiliser les clauses du langage SQL pour&nbsp;:

* construire des requêtes d’interrogation à l’aide de `#!sql SELECT`, `#!sql FROM`, `#!sql WHERE` (avec les opérateurs logiques `#!sql AND`, `#!sql OR`) et `#!sql JOIN ... ON`&nbsp;;
* construire des requêtes d’insertion et de mise à jour à l’aide de `#!sql UPDATE`, `#!sql INSERT` et `#!sql DELETE`&nbsp;;
* affiner les recherches à l’aide de `#!sql DISTINCT` et `#!sql ORDER BY`&nbsp;;
* réaliser des agrégations à l’aide de `#!sql COUNT`.

Par exemple, l’instruction SQL&nbsp;:

```sql
SELECT COUNT(nomJeu) FROM jeu;
```

donne le nombre de jeux présents dans la table `jeu`.

<div class="sl-steps" markdown>

1. Expliquer pourquoi on ne peut pas prendre l’attribut `nom` comme clé primaire pour la relation `adherent`.

    //// html | div.reponse
    Plusieurs adhérents peuvent porter le même nom (des membres d’une même famille, par exemple). Or une clé primaire doit avoir une valeur différente pour chaque enregistrement.
    ////

2. Décrire ce que donne la requête SQL suivante&nbsp;:

    ```sql
    SELECT nomJeu, editeur
    FROM jeu
    ORDER BY nomJeu;
    ```

    //// html | div.reponse
    Elle affiche le nom et l’éditeur de tous les jeux de la ludothèque, classés par ordre alphabétique du nom du jeu.
    ////

</div>

Lorsque qu’un jeu est emprunté et n’a pas encore été rendu, la valeur de l’attribut `dateRendu` de la table `emprunt` est à `#!sql NULL`.

<div class="sl-steps" start="3" markdown>

3. Écrire une requête permettant de connaître le nom de tous les jeux qui sont en cours d’emprunt.

    //// html | div.reponse
    ```sql
    SELECT nomJeu FROM emprunt WHERE dateRendu IS NULL;
    ```

    On teste une valeur `#!sql NULL` avec `#!sql IS NULL` (et non avec `=`).
    ////

4. Écrire une requête SQL pour afficher le nom et le prénom de tous les adhérents qui ont emprunté le jeu «&nbsp;Catan&nbsp;».

    //// html | div.reponse
    ```sql
    SELECT DISTINCT adherent.nom, adherent.prenom
    FROM adherent
    JOIN emprunt ON emprunt.idAdherent = adherent.idAdherent
    WHERE emprunt.nomJeu = 'Catan';
    ```
    ////

5. Claire VOYANT, adhérente de longue date à cette ludothèque, a emprunté le jeu «&nbsp;Catan&nbsp;» et l’a rendu le 3 juin 2025. Lors de l’emprunt, la valeur de `id_emprunt` était 1538.

    Écrire une requête SQL qui a permis de mettre à jour la base de données afin qu’elle prenne en compte que ce jeu a été rendu. Toutes les dates de la base de données sont écrites sous le format `'AAAA-MM-JJ'`.

    //// html | div.reponse
    ```sql
    UPDATE emprunt SET dateRendu = '2025-06-03' WHERE idEmprunt = 1538;
    ```
    ////

6. Écrire une requête SQL qui permet de trouver le nom et la catégorie de tous les jeux de la ludothèque sortis à partir de 2010 et dont l’âge minimum est strictement inférieur à 10 ans.

    //// html | div.reponse
    ```sql
    SELECT nomJeu, categorie FROM jeu
    WHERE anneeSortie >= 2010 AND ageMinimum < 10;
    ```
    ////

</div>

La ludothèque décide d’organiser des événements. Pour cela, elle ajoute une relation `evenement` à sa base de données. En outre, pour chaque événement, elle souhaite garder en mémoire une trace des adhérents qui y ont participé. À cette fin, elle complète sa base avec une relation `participation`.

![](assets/25-NSIJ2ME1-2.2.svg){ .center-img }
/// caption
Figure 2. La base de données de la ludothèque actualisée.
///

<div class="sl-steps" start="7" markdown>

7. Proposer les clés étrangères de la table `participation` en précisant le nom des attributs auxquels elles font référence.

    //// html | div.reponse
    * `#nomEvenement`, qui fait référence à l’attribut `nom` de la table `evenement`&nbsp;;
    * `#idAdherent`, qui fait référence à l’attribut `idAdherent` de la table `adherent`.

    Chaque ligne de `participation` indique ainsi qu’un adhérent a participé à un événement.
    ////

</div>

Le programme Python suivant permet de créer la liste de tous les jeux empruntés, sachant que, dans celle-ci, un jeu va apparaître autant de fois qu’il a été emprunté.

```python linenums="1"
import sqlite3

# Connexion à la base de données
connection = sqlite3.connect("ludotheque.db")
curseur = connection.cursor()

# Exécution de la requête
curseur.execute("SELECT nomJeu FROM emprunt")

# Récupération des résultats
jeux = curseur.fetchall()

liste = []
# Création de la liste des jeux empruntés
for jeu in jeux:
    liste.append(jeu[0])

# Fermeture de la connexion
curseur.close()
connection.close()
```

<div class="sl-steps" start="8" markdown>

8. Écrire un script Python permettant de créer le dictionnaire `dict_emprunts` qui, à chaque jeu emprunté, associe le nombre de fois où il a été emprunté.

    //// html | div.reponse
    ```python
    dict_emprunts = {}
    for jeu in liste:
        if jeu in dict_emprunts:
            dict_emprunts[jeu] = dict_emprunts[jeu] + 1
        else:
            dict_emprunts[jeu] = 1
    ```
    ////

</div>

On veut créer un podium des jeux les plus souvent empruntés. Comme il peut y avoir des égalités à la première, deuxième ou troisième place, il peut y avoir plus de trois jeux sélectionnés sur le podium.

Par exemple, si le dictionnaire des emprunts est&nbsp;:

```python linenums="1"
dict_emprunts = {
    "Terraforming Mars": 25,
    "Codenames": 22,
    "Agricola": 18,
    "Puerto Rico": 18,
    "Caylus": 18,
    "Dominion": 22,
    "Dixit": 12
}
```

il y aura sur le podium les jeux «&nbsp;Agricola&nbsp;», «&nbsp;Puerto Rico&nbsp;» et «&nbsp;Caylus&nbsp;» puis les jeux «&nbsp;Dominion&nbsp;» et «&nbsp;Codenames&nbsp;» et enfin le jeu «&nbsp;Terraforming Mars&nbsp;».

Pour modéliser ce podium en Python, on va utiliser une liste de trois listes. Pour l’exemple précédent, cette liste sera&nbsp;:

```python
[["Agricola", "Puerto Rico", "Caylus"], ["Dominion", "Codenames"], ["Terraforming Mars"]]
```

<div class="sl-steps" start="9" markdown>

9. Proposer un script Python permettant de générer ce podium.

    //// html | div.reponse
    On cherche les trois plus grandes valeurs distinctes du nombre d’emprunts, puis, pour chacune, les jeux qui l’atteignent. Comme dans l’exemple, on range les marches de la troisième à la première&nbsp;:

    ```python
    # les trois plus grands nombres d'emprunts distincts
    scores = []
    for nb in dict_emprunts.values():
        if nb not in scores:
            scores.append(nb)
    scores.sort(reverse=True)   # [25, 22, 18, 12]
    scores = scores[:3]         # [25, 22, 18]
    scores.reverse()            # [18, 22, 25]

    podium = []
    for score in scores:
        marche = []
        for jeu in dict_emprunts:
            if dict_emprunts[jeu] == score:
                marche.append(jeu)
        podium.append(marche)
    ```

    On obtient `#!py [['Agricola', 'Puerto Rico', 'Caylus'], ['Codenames', 'Dominion'], ['Terraforming Mars']]`&nbsp;: l’ordre des jeux sur une même marche n’a pas d’importance.
    ////

</div>

## Exercice 3 – Masque jetable et HTTPS

*Cet exercice porte sur la programmation de base en Python, la sécurisation des communications et les réseaux.*

### Partie A&nbsp;: la méthode du masque jetable

Dans cette partie, on s’intéresse à une méthode de chiffrement dite du masque jetable. Voici ce que l’on peut lire sur le site Wikipédia&nbsp;:

> *Le chiffrement par la méthode du masque jetable consiste à combiner le message en clair avec une clé présentant les caractéristiques très particulières suivantes&nbsp;:*
>
> * *la clé doit être une suite de caractères au moins aussi longue que le message à chiffrer&nbsp;;*
> * *les caractères composant la clé doivent être choisis de façon totalement aléatoire&nbsp;;*
> * *chaque clé, ou «&nbsp;masque&nbsp;», ne doit être utilisée qu’une seule fois (d’où le nom de masque jetable).*
>
> *Illustrons cette méthode par un exemple&nbsp;: on souhaite chiffrer le message **HELLO** avec la clé aléatoire, ou «&nbsp;masque&nbsp;», **WMCKL**.*
>
> *Pour cela, on attribue un nombre à chaque lettre, par exemple le rang dans l’alphabet, de 0 à 25.*

<div class="center-table" markdown>
| Lettre | A | B | C | D | E | F | G | H | I | J | K | L | M |
|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| **Rang** | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
</div>

<div class="center-table" markdown>
| Lettre | N | O | P | Q | R | S | T | U | V | W | X | Y | Z |
|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| **Rang** | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 | 21 | 22 | 23 | 24 | 25 |
</div>
/// caption
Tableau de correspondance
///

> *Ensuite, on additionne la valeur du rang de chaque lettre du message avec la valeur du rang correspondante dans le masque.*
>
> *Enfin, si le résultat est supérieur à 25 on soustrait 26 (calcul dit «&nbsp;modulo 26&nbsp;»).*
>
> *Ainsi, le chiffrement du message **HELLO** avec la clé **WMCKL** donne le message chiffré **DQNVZ** comme le montre l’illustration suivante.*

```text
   7 (H)   4 (E)  11 (L)  11 (L)  14 (O) message
+ 22 (W)  12 (M)   2 (C)  10 (K)  11 (L) masque
= 29      16      13      21      25     masque + message
=  3 (D)  16 (Q)  13 (N)  21 (V)  25 (Z) masque + message  modulo 26
```
/// caption
Figure 1. Exemple de chiffrement par la méthode du masque jetable (d’après l’article [Masque jetable](https://fr.wikipedia.org/wiki/Masque_jetable) de Wikipédia en français).
///

Dans cet exercice, on ne travaillera que sur des chaînes de caractères écrites en majuscules non accentuées (les 26 caractères allant de `'A'` à `'Z'`).

<div class="sl-steps" markdown>

1. Chiffrer, par la méthode du *masque jetable*, le message **LIBRE** à l’aide de la clé **EYQMT**.

    //// html | div.reponse
    ```text
       11 (L)   8 (I)   1 (B)  17 (R)   4 (E)
    +   4 (E)  24 (Y)  16 (Q)  12 (M)  19 (T)
    =  15      32      17      29      23
    =  15 (P)   6 (G)  17 (R)   3 (D)  23 (X)   modulo 26
    ```

    Le message chiffré est **PGRDX**.
    ////

</div>

En Python, on crée une fois pour toute la variable `alphabet` qui sera accessible et utilisable dans toutes les fonctions. Celle-ci contient la liste des 26 lettres de l’alphabet rangées dans l’ordre alphabétique&nbsp;:

```python
alphabet = ['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J',
'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V',
'W', 'X', 'Y', 'Z']
```

<div class="sl-steps" start="2" markdown>

2. Écrire une fonction Python `indice` qui prend pour paramètre une liste `L` et renvoie l’indice de `element` dans la liste `L`.

    On supposera que chaque élément de la liste `L` n’y apparaît qu’une seule fois et que `element` est bien présent dans la liste `L`.

    Par exemple, l’appel `indice(alphabet, 'K')` renvoie l’entier 10.

    //// html | div.reponse
    ```python
    def indice(L, element):
        for i in range(len(L)):
            if L[i] == element:
                return i
    ```
    ////

3. Écrire une fonction Python `lettres_vers_indices` qui prend pour paramètre une chaîne de caractères et renvoie, dans l’ordre, la liste des indices de ces caractères dans l’alphabet.

    Par exemple, l’appel `lettres_vers_indices('HELLO')` renvoie la liste d’entiers `#!py [7, 4, 11, 11, 14]`.

    //// html | div.reponse
    ```python
    def lettres_vers_indices(chaine):
        indices = []
        for lettre in chaine:
            indices.append(indice(alphabet, lettre))
        return indices
    ```
    ////

</div>

On dispose également d’une fonction `indices_vers_lettres`, qu’on ne demande pas d’écrire, permettant de convertir une liste d’entiers, compris entre 0 et 25, en une chaîne de caractères.

Par exemple, l’appel `indices_vers_lettres([3, 16, 13, 21, 25])` renvoie la chaîne de caractères `'DQNVZ'`.

Ci-après, on donne une fonction Python `chiffrement` incomplète, qui, à partir d’un message `msg` et d’une clé `cle` entrés en paramètres, renvoie la chaîne de caractères représentant le message chiffré par la méthode du masque jetable.

```python linenums="1"
def chiffrement(msg, cle):
    assert len(cle) >= len(msg), 'impossible'
    indices_msg = lettres_vers_indices(msg)
    indices_cle = lettres_vers_indices(cle)
    n = len(msg)
    indices_msg_chiffre = []
    for k in range(n):
        ind = ...
        if ind >= 26:
            ind = ...
        indices_msg_chiffre.append(ind)
    msg_chiffre = indices_vers_lettres(...)
    return msg_chiffre
```

<div class="sl-steps" start="4" markdown>

4. Recopier et compléter les lignes 7 à 13 de la fonction `chiffrement`.

    //// html | div.reponse
    ```python linenums="7"
        for k in range(n):
            ind = indices_msg[k] + indices_cle[k]
            if ind >= 26:
                ind = ind - 26
            indices_msg_chiffre.append(ind)
        msg_chiffre = indices_vers_lettres(indices_msg_chiffre)
        return msg_chiffre
    ```
    ////

5. Indiquer, en justifiant, ce que l’on observe lors de l’appel `chiffrement('RESEAU', 'GFTZ')`.

    //// html | div.reponse
    La clé (4 lettres) est plus courte que le message (6 lettres)&nbsp;: l’assertion de la ligne 2 échoue et le programme s’arrête avec l’erreur `AssertionError: impossible`.
    ////

</div>

On s’intéresse maintenant au déchiffrement d’un message chiffré par la méthode du masque jetable.

Par exemple, le déchiffrement du message DQNVZ avec la clé WMCKL donne le message HELLO.

<div class="sl-steps" start="6" markdown>

6. Déchiffrer le message **GMEDH** avec la clé **FVEIT**.

    //// html | div.reponse
    ```text
        6 (G)  12 (M)   4 (E)   3 (D)   7 (H)
    -   5 (F)  21 (V)   4 (E)   8 (I)  19 (T)
    =   1      -9       0      -5     -12
    =   1 (B)  17 (R)   0 (A)  21 (V)  14 (O)   modulo 26
    ```

    Le message clair est **BRAVO**.
    ////

7. Expliquer comment procéder pour déchiffrer un message lorsqu’on connaît la clé.

    //// html | div.reponse
    Pour chaque lettre, on soustrait au rang de la lettre chiffrée le rang de la lettre correspondante de la clé&nbsp;; si le résultat est négatif, on ajoute 26. On convertit ensuite les rangs obtenus en lettres.
    ////

</div>

On souhaite maintenant écrire, en Python, une fonction `dechiffrement` qui permet de déchiffrer un message chiffré par la méthode du masque jetable.

Pour cela, on s’inspire de la fonction `chiffrement` dans laquelle les paramètres ainsi que les lignes 2 à 5 sont inchangées. On décide cependant de remplacer, ligne 6, le nom de la variable `indices_msg_chiffre` par le nom plus explicite `indices_msg_dechiffre`.

<div class="sl-steps" start="8" markdown>

8. Adapter les lignes 6 à 13 de la fonction `chiffrement` pour obtenir la nouvelle fonction `dechiffrement`.

    //// html | div.reponse
    ```python linenums="6"
        indices_msg_dechiffre = []
        for k in range(n):
            ind = indices_msg[k] - indices_cle[k]
            if ind < 0:
                ind = ind + 26
            indices_msg_dechiffre.append(ind)
        msg_dechiffre = indices_vers_lettres(indices_msg_dechiffre)
        return msg_dechiffre
    ```
    ////

</div>

### Partie B&nbsp;: sécurisation des communications

<div class="sl-steps" start="9" markdown>

9. Expliquer la différence entre un algorithme de chiffrement symétrique et un algorithme de chiffrement asymétrique.

    //// html | div.reponse
    * **Symétrique&nbsp;:** la même clé, secrète et partagée par les deux interlocuteurs, sert à chiffrer et à déchiffrer.
    * **Asymétrique&nbsp;:** chaque personne possède une paire de clés&nbsp;: une clé publique, diffusée, qui sert à chiffrer, et une clé privée, gardée secrète, qui seule permet de déchiffrer.
    ////

</div>

Alice souhaite envoyer un message à Bob par l’intermédiaire d’un réseau informatique en utilisant un algorithme de chiffrement asymétrique.

Pour cela, Bob envoie à Alice sa clé publique. Alice chiffre ensuite le message à l’aide de la clé publique de Bob qu’elle vient de recevoir, puis elle envoie ce message chiffré à Bob.

<div class="sl-steps" start="10" markdown>

10. Indiquer comment Bob peut déchiffrer le message que lui envoie Alice.

    //// html | div.reponse
    Bob déchiffre le message avec sa **clé privée**, la seule qui corresponde à la clé publique utilisée par Alice.
    ////

11. Expliquer comment une tierce personne pourrait se faire passer pour Alice sans que Bob ne s’en aperçoive.

    //// html | div.reponse
    La clé publique de Bob est connue de tous&nbsp;: n’importe qui peut chiffrer un message avec elle et l’envoyer à Bob en prétendant être Alice. Rien dans le message chiffré ne prouve l’identité de l’expéditeur. (Un attaquant placé entre Alice et Bob peut aussi intercepter les messages et les remplacer&nbsp;: attaque de l’homme du milieu.) Il faudrait une signature, ou un certificat, pour authentifier Alice.
    ////

12. Expliquer brièvement le fonctionnement du protocole HTTPS.

    //// html | div.reponse
    HTTPS est le protocole HTTP sécurisé par TLS&nbsp;:

    * le serveur envoie au navigateur un **certificat**, signé par une autorité de certification, qui contient sa clé publique et garantit son identité&nbsp;;
    * le navigateur vérifie le certificat, puis les deux parties s’entendent sur une **clé de session symétrique**, échangée grâce au chiffrement asymétrique&nbsp;;
    * toutes les données échangées ensuite sont chiffrées avec cette clé symétrique.
    ////

13. Expliquer pourquoi, pour sécuriser intégralement les communications sur Internet, on utilise le protocole HTTPS plutôt qu’un chiffrement asymétrique.

    //// html | div.reponse
    Le chiffrement asymétrique est beaucoup plus lent et coûteux en calculs que le chiffrement symétrique&nbsp;: il n’est pas adapté à de gros volumes de données. HTTPS ne l’utilise que pour échanger la clé de session, puis chiffre les données en symétrique, ce qui est rapide. En outre, HTTPS authentifie le serveur grâce aux certificats, ce que ne fait pas un simple chiffrement asymétrique.
    ////

</div>

### Partie C&nbsp;: réseaux

Bob et Marc travaillent pour une petite compagnie d’assurances.

Leurs postes de travail font partie d’un même réseau local géré par l’administratrice système qui dispose du bloc d’adresses IPv4 192.168.110.0/24.

La notation /24 située à la suite de l’adresse 192.168.110.0 signifie que le masque de sous-réseau du réseau de cette entreprise est 255.255.255.0&nbsp;: les trois premiers octets d’une adresse IP sur ce réseau permettent donc d’identifier la partie réseau de l’adresse, alors que le dernier octet permet d’identifier la partie hôte et est propre à chaque machine sur le réseau. Ce sous-réseau permet donc d’attribuer 256 adresses IPv4 différentes.

L’administratrice choisit alors d’attribuer, en représentation décimale, l’identifiant 115 pour la partie hôte du poste de travail de Bob et l’identifiant 153 pour celui de Marc.

Depuis son poste de travail, Marc souhaite tester la communication avec celui de Bob. Pour cela, il exécute la commande `ping 192.168.100.115` et obtient l’affichage suivant&nbsp;:

```console
--- 192.168.100.115 ping statistics ---
4 packets transmitted, 0 received, 100% packet loss, time 3060ms
```

<div class="sl-steps" start="14" markdown>

14. Expliquer l’affichage obtenu et corriger l’erreur de Marc.

    //// html | div.reponse
    Aucun des 4 paquets envoyés n’a reçu de réponse (100&nbsp;% de perte)&nbsp;: Marc s’est trompé d’adresse, il a tapé 192.168.**100**.115 au lieu de 192.168.**110**.115, adresse qui n’appartient pas au réseau de l’entreprise. Il doit exécuter `ping 192.168.110.115`.
    ////

</div>

Afin d’améliorer les performances et la sécurité du réseau de l’entreprise, l’administratrice système décide de séparer le réseau local en plusieurs sous-réseaux et de les relier entre eux par des routeurs. Pour cela, elle modifie le masque de sous-réseau qui devient `11111111.11111111.11111111.11100000`, donné ici en représentation binaire.

<div class="sl-steps" start="15" markdown>

15. Donner la représentation décimale de ce masque de sous-réseau.

    //// html | div.reponse
    11100000 vaut 128 + 64 + 32 = 224&nbsp;: le masque est **255.255.255.224**.
    ////

</div>

Pour obtenir l’adresse IPv4 du sous-réseau auquel appartient une machine, il suffit d’appliquer l’opérateur binaire ET, bit à bit, entre le masque de sous-réseau et l’adresse IPv4 de la machine.

Par exemple, prenons le dernier octet de l’adresse IPv4 de Bob dont la représentation binaire est `01110011`&nbsp;: en appliquant bit à bit l’opérateur binaire ET entre cet octet et l’octet correspondant dans le masque, on obtient le dernier octet de l’adresse du sous-réseau, soit `01100000`.

```text
   1 1 1 0 0 0 0 0 (224)
ET 0 1 1 1 0 0 1 1 (115)
------------------
   0 1 1 0 0 0 0 0 (96)
```

Le poste de travail de Bob est donc sur le sous-réseau d’adresse 192.168.110.96.

<div class="sl-steps" start="16" markdown>

16. Indiquer le nombre total d’adresses IPv4 pouvant être attribuées sur le sous-réseau d’adresse 192.168.110.96 sur lequel se trouve Bob.

    //// html | div.reponse
    Il reste 5 bits pour la partie hôte, soit $2^5 = 32$ adresses (de 192.168.110.96 à 192.168.110.127). On retire l’adresse du sous-réseau et celle de diffusion&nbsp;: **30** adresses attribuables.
    ////

</div>

L’administratrice système attribue maintenant l’adresse IPv4 192.168.110.134 au poste de travail de Zoé, nouvelle employée de la compagnie d’assurances.

<div class="sl-steps" start="17" markdown>

17. Donner la représentation binaire du nombre 134.

    //// html | div.reponse
    134 = 128 + 4 + 2, soit `10000110`.
    ////

</div>

Depuis son poste de travail, Zoé exécute les deux commandes suivantes&nbsp;:

* commande n°1&nbsp;: `ping 192.168.110.115`&nbsp;;
* commande n°2&nbsp;: `ping 192.168.110.153`.

<div class="sl-steps" start="18" markdown>

18. Indiquer, en justifiant, laquelle de ces deux commandes a produit l’affichage&nbsp;:

    ```console
    4 packets transmitted, 4 received, 0% packet loss, time 3002ms
    ```

    //// html | div.reponse
    * Zoé&nbsp;: `10000110` ET `11100000` = `10000000` = 128, sous-réseau 192.168.110.128&nbsp;;
    * Bob&nbsp;: sous-réseau 192.168.110.96&nbsp;;
    * Marc&nbsp;: 153 = `10011001`, ET `11100000` = `10000000` = 128, sous-réseau 192.168.110.128.

    Zoé et Marc sont sur le même sous-réseau, contrairement à Bob&nbsp;: c’est la **commande n°2** (`ping 192.168.110.153`) qui a reçu toutes les réponses.
    ////

</div>
