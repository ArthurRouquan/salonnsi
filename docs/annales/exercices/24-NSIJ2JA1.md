---
hide:
  - navigation
---

[:lucide-arrow-left: Retour aux sujets](../index.md#sujets-2024){ .retour }

# Sujet 2024 Asie Jour 2

/// html | div.pdf-links
[:lucide-file-down: Sujet complet](../pdfs/24-NSIJ2JA1.pdf){ download="24-NSIJ2JA1.pdf" }
[:lucide-file-down: Exercice 1](../pdfs/24-NSIJ2JA1-1.pdf){ download="24-NSIJ2JA1-1.pdf" }
[:lucide-file-down: Exercice 2](../pdfs/24-NSIJ2JA1-2.pdf){ download="24-NSIJ2JA1-2.pdf" }
[:lucide-file-down: Exercice 3](../pdfs/24-NSIJ2JA1-3.pdf){ download="24-NSIJ2JA1-3.pdf" }
///


## Exercice 1 – Élément majoritaire

*Cet exercice porte sur la programmation Python (listes, dictionnaires) et la méthode «&nbsp;diviser pour régner&nbsp;».*

*Cet exercice est composé de trois parties indépendantes.*

Dans cet exercice, on s’intéresse à des algorithmes pour déterminer, s’il existe, l’élément absolument majoritaire d’une liste.

On dit qu’un élément est absolument majoritaire s’il apparaît dans strictement plus de la moitié des emplacements de la liste.

Par exemple, la liste `[1, 4, 1, 6, 1, 7, 2, 1, 1]` admet 1 comme élément absolument majoritaire, car il apparaît 5 fois sur 9 éléments. Par ailleurs, la liste `[1, 4, 6, 1, 7, 2, 1, 1]` n’admet pas d’élément absolument majoritaire, car celui qui est le plus fréquent est 1, mais il n’apparaît que 4 fois sur 8, ce qui ne fait pas plus que la moitié.

<div class="sl-steps" markdown>

1. Déterminer les effectifs possibles d’un élément absolument majoritaire dans une liste de taille 10.

    //// html | div.reponse
    Il doit apparaître strictement plus de 10 / 2 = 5 fois&nbsp;: son effectif peut être **6, 7, 8, 9 ou 10**.
    ////

</div>

### Partie A&nbsp;: Calcul des effectifs de chaque élément sans dictionnaire

On peut déterminer l’éventuel élément absolument majoritaire d’une liste en calculant l’effectif de chacun de ses éléments.

<div class="sl-steps" start="2" markdown>

1. Écrire une fonction `effectif` qui prend en paramètres une valeur `val` et une liste `lst` et qui renvoie le nombre d’apparitions de `val` dans `lst`. Il ne faut pas utiliser la méthode `count`.

    //// html | div.reponse
    ```python linenums="1"
    def effectif(val, lst):
        nb = 0
        for elt in lst:
            if elt == val:
                nb = nb + 1
        return nb
    ```
    ////

1. Déterminer le nombre de comparaisons effectuées par l’appel `effectif(1, [1, 4, 1, 6, 1, 7, 2, 1, 1])`.

    //// html | div.reponse
    La fonction compare `val` à chaque élément de la liste, une seule fois&nbsp;: **9 comparaisons**.
    ////

1. En utilisant la fonction `effectif` précédente, écrire une fonction `majo_abs1` qui prend en paramètre une liste `lst`, et qui renvoie son élément absolument majoritaire s’il existe et renvoie `None` sinon.

    //// html | div.reponse
    ```python linenums="1"
    def majo_abs1(lst):
        n = len(lst)
        for elt in lst:
            if effectif(elt, lst) > n / 2:
                return elt
        return None
    ```
    ////

1. Déterminer le nombre de comparaisons effectuées par l’appel à `majo_abs1([1, 4, 1, 6, 1, 7, 2, 1, 1])`.

    //// html | div.reponse
    Avec la fonction ci-dessus, le premier élément est 1&nbsp;: `effectif(1, lst)` fait 9 comparaisons et renvoie 5, puis la comparaison `5 > 4.5` est vraie et la fonction renvoie 1. Cela fait **10 comparaisons** (9 + 1).

    Dans le pire cas (pas d’élément majoritaire), on calcule l’effectif de chacun des `n` éléments&nbsp;: $n \times (n + 1)$ comparaisons, soit un coût quadratique.
    ////

</div>

### Partie B&nbsp;: Calcul des effectifs de chaque élément dans un dictionnaire

Un autre algorithme consiste à déterminer l’élément absolument majoritaire éventuel d’une liste en calculant l’effectif de tous ses éléments en stockant l’effectif partiel de chaque élément déjà rencontré dans un dictionnaire.

<div class="sl-steps" start="6" markdown>

1. Recopier et compléter les lignes 3, 4, 5 et 7 de la fonction `eff_dico` suivante qui prend en paramètre une liste `lst` et qui renvoie un dictionnaire dont les clés sont les éléments de `lst` et les valeurs les effectifs de chacun de ces éléments dans `lst`.

    ```python linenums="1"
    def eff_dico(lst):
       dico_sortie = {}
       for ......... :
           if ... in dico_sortie:
               ...
           else:
               ...
       return dico_sortie
    ```

    //// html | div.reponse
    ```python linenums="1"
    def eff_dico(lst):
       dico_sortie = {}
       for elt in lst:
           if elt in dico_sortie:
               dico_sortie[elt] = dico_sortie[elt] + 1
           else:
               dico_sortie[elt] = 1
       return dico_sortie
    ```
    ////

1. En utilisant la fonction `eff_dico` précédente, écrire une fonction `majo_abs2` qui prend en paramètre une liste `lst`, et qui renvoie son élément absolument majoritaire s’il existe et renvoie `None` sinon.

    //// html | div.reponse
    ```python linenums="1"
    def majo_abs2(lst):
        effectifs = eff_dico(lst)
        for cle in effectifs:
            if effectifs[cle] > len(lst) / 2:
                return cle
        return None
    ```

    La liste n’est parcourue qu’une fois (puis le dictionnaire)&nbsp;: le coût est linéaire.
    ////

</div>

### Partie C&nbsp;: par la méthode «&nbsp;diviser pour régner&nbsp;»

Un dernier algorithme consiste à partager la liste en deux listes. Ensuite, il s’agit de déterminer les éventuels éléments absolument majoritaires de chacune des deux listes. Il suffit ensuite de combiner les résultats sur les deux listes afin d’obtenir, s’il existe, l’élément majoritaire de la liste initiale.

Les questions suivantes vont permettre de concevoir précisément l’algorithme.

On considère `lst` une liste de taille `n`.

<div class="sl-steps" start="8" markdown>

1. Déterminer l’élément absolument majoritaire de `lst` si `n = 1`. C’est le cas de base.

    //// html | div.reponse
    L’unique élément `lst[0]` apparaît 1 fois sur 1, soit plus de la moitié&nbsp;: c’est l’élément absolument majoritaire.
    ////

</div>

On suppose que l’on a partagé `lst` en deux listes&nbsp;:

* `lst1 = lst[:n//2]` (`lst1` contient les `n//2` premiers éléments de `lst`)&nbsp;;
* `lst2 = lst[n//2:]` (`lst2` contient les autres éléments de `lst`).

<div class="sl-steps" start="9" markdown>

1. Si ni `lst1` ni `lst2` n’admet d’élément absolument majoritaire, expliquer pourquoi `lst` n’admet pas d’élément absolument majoritaire.

    //// html | div.reponse
    Notons $n_1$ et $n_2$ les tailles de `lst1` et `lst2` ($n_1 + n_2 = n$). Pour tout élément `x`, comme `x` n’est majoritaire ni dans `lst1` ni dans `lst2`, il y apparaît au plus $n_1 / 2$ fois et au plus $n_2 / 2$ fois. Dans `lst`, il apparaît donc au plus $n_1 / 2 + n_2 / 2 = n / 2$ fois, ce qui n’est pas **strictement** plus de la moitié. Aucun élément n’est absolument majoritaire dans `lst`.

    Autrement dit, l’élément majoritaire de `lst`, s’il existe, est forcément majoritaire dans `lst1` ou dans `lst2`.
    ////

1. Si `lst1` admet un élément absolument majoritaire `maj1`, donner un algorithme pour vérifier si `maj1` est l’élément absolument majoritaire de `lst`.

    //// html | div.reponse
    On compte le nombre d’apparitions de `maj1` dans toute la liste `lst` (avec `effectif(maj1, lst)`)&nbsp;: `maj1` est l’élément absolument majoritaire de `lst` si et seulement si cet effectif est strictement supérieur à `n / 2`.
    ////

1. Recopier et compléter les lignes 4, 11, 13, 15 et 17 pour la fonction récursive `majo_abs3` qui implémente l’algorithme précédent. Vous pourrez utiliser la fonction `effectif` de la question 2.

    ```python linenums="1"
    def majo_abs3(lst):
        n = len(lst)
        if n == 1:
            return ...
        else:
            lst_g = lst[:n//2]
            lst_d = lst[n//2:]
            maj_g = majo_abs3(lst_g)
            maj_d = majo_abs3(lst_d)
            if maj_g is not None:
                eff = ......
                if eff > n/2:
                    return ...
            if maj_d is not None:
                eff = ......
                if eff > n/2:
                    return ...
    ```

    //// html | div.reponse
    ```python linenums="1" hl_lines="4 11 13 15 17"
    def majo_abs3(lst):
        n = len(lst)
        if n == 1:
            return lst[0]
        else:
            lst_g = lst[:n//2]
            lst_d = lst[n//2:]
            maj_g = majo_abs3(lst_g)
            maj_d = majo_abs3(lst_d)
            if maj_g is not None:
                eff = effectif(maj_g, lst)
                if eff > n/2:
                    return maj_g
            if maj_d is not None:
                eff = effectif(maj_d, lst)
                if eff > n/2:
                    return maj_d
    ```

    Si aucun des deux tests ne réussit, la fonction se termine sans `return` et renvoie donc `None`, comme attendu (on peut ajouter un `return None` explicite en fin de fonction).
    ////

</div>


## Exercice 2 – Parenthésage

*Cet exercice porte sur la programmation, la programmation orientée objet et les structures de données linéaires.*

*Cet exercice est composé de 2 parties indépendantes.*

Dans cet exercice, on appelle parenthèses les couples de caractères `()`, `{}` et `[]`. Pour chaque couple de parenthèses, la première parenthèse est appelée la parenthèse ouvrante du couple et la seconde est appelée la parenthèse fermante du couple.

On dit qu’une expression (chaine de caractères) est bien parenthésée si&nbsp;:

* chaque parenthèse ouvrante correspond à une parenthèse fermante de même type&nbsp;;
* les expressions comprises entre parenthèses sont des expressions bien parenthésées.

Par exemple, l’expression `'tab[2*(i + 4)] - tab[3]'` est bien parenthésée.

En revanche, l’expression `'tab[2*(i + 4] - tab[3)'` n’est pas bien parenthésée, car la première parenthèse fermante `]` devrait correspondre à la dernière parenthèse ouvrante `(`.

<div class="sl-steps" markdown>

1. Déterminer si l’expression `'[2*(i+1)-3) for i in range(3, 10)]'` est bien parenthésée. Justifier votre réponse.

    //// html | div.reponse
    **Non.** La parenthèse `(` de `(i+1` est fermée par le premier `)`. La parenthèse fermante `)` qui suit `-3` doit alors correspondre à la dernière parenthèse ouvrante encore ouverte, qui est `[`&nbsp;: les types ne correspondent pas.

    On peut aussi remarquer qu’il y a 3 parenthèses ouvrantes pour 4 fermantes.
    ////

</div>

### Partie A

On peut observer que, si les parenthèses vont par couple, une expression bien parenthésée contient autant de parenthèses ouvrantes que de parenthèses fermantes.

On se propose d’écrire une fonction qui vérifie si une chaine de caractères est bien parenthésée.

<div class="sl-steps" start="2" markdown>

1. Écrire une fonction `compte_ouvrante` qui prend en paramètre une chaine de caractères `txt` et qui renvoie le nombre de parenthèses ouvrantes qu’elle contient.

    //// html | div.reponse
    ```python linenums="1"
    def compte_ouvrante(txt):
        nb = 0
        for c in txt:
            if c == '(' or c == '[' or c == '{':
                nb = nb + 1
        return nb
    ```
    ////

1. Écrire une fonction `compte_fermante` qui prend en paramètre une chaine de caractères `txt` et qui renvoie le nombre de parenthèses fermantes qu’elle contient.

    //// html | div.reponse
    ```python linenums="1"
    def compte_fermante(txt):
        nb = 0
        for c in txt:
            if c == ')' or c == ']' or c == '}':
                nb = nb + 1
        return nb
    ```
    ////

1. En utilisant les deux fonctions précédentes, écrire une fonction `bon_compte` qui prend en paramètre une chaine de caractères `txt` et qui renvoie `True` si `txt` a autant de parenthèses ouvrantes que de parenthèses fermantes et `False` sinon.

    //// html | div.reponse
    ```python linenums="1"
    def bon_compte(txt):
        return compte_ouvrante(txt) == compte_fermante(txt)
    ```
    ////

1. Donner un exemple de chaine de caractères pour laquelle `bon_compte` renvoie `True` alors qu’elle n’est pas bien parenthésée.

    //// html | div.reponse
    Par exemple `')('`, `'(]'` ou encore l’exemple de l’énoncé `'tab[2*(i + 4] - tab[3)'`&nbsp;: une ouvrante et une fermante de chaque côté, mais mal appariées.
    ////

</div>

### Partie B

Comme l’algorithme précédent n’est pas suffisant, on se propose d’implémenter un algorithme utilisant une structure linéaire de pile.

On se propose d’écrire une classe `Pile` qui implémente la structure de pile.

```python linenums="1"
class Pile:
    def __init__(self):
        self.contenu = []

    def est_vide(self):
        return len(self.contenu) == 0

    def empiler(self, elt):
        ...

    def depiler(self):
        if self.est_vide():
            return "La pile est vide."
        return ...
```

<div class="sl-steps" start="6" markdown>

1. Compléter les lignes 9 et 14 du code précédent pour que la méthode `empiler` permette d’empiler un élément `elt` dans une pile et que la méthode `depiler` permette de dépiler une pile en renvoyant l’élément dépilé. Vous n’écrirez que le code des deux méthodes.

    //// html | div.reponse
    Le sommet de la pile est la fin de la liste `contenu`.

    ```python linenums="8"
        def empiler(self, elt):
            self.contenu.append(elt)

        def depiler(self):
            if self.est_vide():
                return "La pile est vide."
            return self.contenu.pop()
    ```
    ////

</div>

Un algorithme permettant de vérifier si une expression est bien parenthésée consiste à&nbsp;:

* créer une pile vide `p`&nbsp;;
* parcourir l’expression en testant chaque caractère&nbsp;:
    * si c’est une parenthèse ouvrante, on l’empile dans `p`&nbsp;;
    * si c’est une parenthèse fermante, on dépile `p`&nbsp;;
        * si les deux caractères correspondent à un couple de parenthèses, on continue le parcours,
        * sinon l’expression n’est pas bien parenthésée&nbsp;;
    * sinon on continue le parcours.

Si l’expression a été entièrement parcourue, on teste la pile&nbsp;; l’expression est bien parenthésée si la pile est vide.

<div class="sl-steps" start="7" markdown>

1. Déterminer le nombre de comparaisons effectuées si on applique l’algorithme précédent à la chaine de caractères `'tab[2*(i + 4)] - tab[3]'`. En déduire le nombre maximum de comparaisons effectuées si on applique l’algorithme précédent à une chaine de caractères de taille `n` (attention aux comparaisons de la classe pile).

    //// html | div.reponse
    Le résultat dépend de la façon de compter. On compte ici un test «&nbsp;est-ce une ouvrante&nbsp;?&nbsp;» (`c in '([{'`) et un test «&nbsp;est-ce une fermante&nbsp;?&nbsp;» comme une comparaison chacun. La chaîne compte 23 caractères&nbsp;: 3 ouvrantes, 3 fermantes et 17 autres caractères.

    * Ouvrante&nbsp;: 1 comparaison (le test d’ouvrante)&nbsp;;
    * autre caractère&nbsp;: 2 comparaisons (ouvrante&nbsp;? fermante&nbsp;?)&nbsp;;
    * fermante&nbsp;: 2 tests, plus 1 comparaison dans `depiler` (appel à `est_vide`), plus 1 comparaison pour vérifier que les deux parenthèses forment un couple, soit 4 comparaisons&nbsp;;
    * à la fin, 1 comparaison pour tester si la pile est vide.

    Total&nbsp;: 3 × 1 + 17 × 2 + 3 × 4 + 1 = **50 comparaisons**.

    Chaque caractère coûte au plus 4 comparaisons (cas d’une fermante)&nbsp;: pour une chaîne de taille `n`, on effectue au plus **4n + 1** comparaisons. Le coût est linéaire.
    ////

1. Écrire une fonction `est_bien_parenthesee` qui prend en paramètre une chaine de caractères et qui implémente l’algorithme précédent.

    //// html | div.reponse
    ```python linenums="1"
    def est_bien_parenthesee(txt):
        couples = {')': '(', ']': '[', '}': '{'}
        p = Pile()
        for c in txt:
            if c in '([{':
                p.empiler(c)
            elif c in ')]}':
                if p.est_vide():
                    return False
                if p.depiler() != couples[c]:
                    return False
        return p.est_vide()
    ```

    Le test `p.est_vide()` avant de dépiler est nécessaire&nbsp;: sinon `depiler` renverrait la chaîne `"La pile est vide."`. La comparaison échouerait de toute façon, mais ce serait par hasard.
    ////

</div>


## Exercice 3 – Base de chansons

*Cet exercice porte sur les bases de données relationnelles, les requêtes SQL et la programmation en Python.*

L’énoncé de cet exercice utilise des mots-clés du langage SQL suivants&nbsp;: `SELECT`, `FROM`, `WHERE`, `JOIN... ON`, `UPDATE... SET`, `INSERT INTO... VALUES...`, `COUNT`, `ORDER BY`.

La clause `ORDER BY` suivie d’un attribut permet de trier les résultats par ordre croissant de l’attribut précisé. `SELECT COUNT(*)` renvoie le nombre de lignes d’une requête.

Amélie souhaite organiser sa collection de CD. Elle a commencé par enregistrer toutes les informations sur un fichier CSV mais elle trouve que la recherche d’informations est longue et fastidieuse. Elle repense à son cours sur les bases de données et elle se dit qu’elle doit pouvoir utiliser une base de données relationnelle pour organiser sa collection.

### Partie A

Dans cette partie on utilise une seule table.

Voici un extrait de la table `Chanson`.

<div class="center-table" markdown>

| id | titre                  | album                    | groupe        |
|:--:|:-----------------------|:-------------------------|:--------------|
| 1  | Sunburn                | Showbiz                  | Muse          |
| 2  | Muscle Museum          | Showbiz                  | Muse          |
| 3  | Showbiz                | Showbiz                  | Muse          |
| 4  | New Born               | Origin of Symmetry       | Muse          |
| 5  | Sing for Absolution    | Absolution               | Muse          |
| 6  | Hysteria               | Absolution               | Muse          |
| 7  | Welcome too the Jungle | Appetite for Destruction | Guns N’ Roses |
| 8  | Muscle Museum          | Hullabaloo               | Muse          |
| 9  | Showbiz                | Hullabaloo               | Muse          |

</div>
/// caption
Chanson
///

<div class="sl-steps" markdown>

1. L’attribut `titre` peut-il être une clé primaire pour la table `Chanson`&nbsp;? Justifier.

    //// html | div.reponse
    **Non.** Une clé primaire doit prendre une valeur différente pour chaque ligne. Or plusieurs chansons ont le même titre&nbsp;: «&nbsp;Muscle Museum&nbsp;» (id 2 et 8) et «&nbsp;Showbiz&nbsp;» (id 3 et 9).
    ////

1. Donner le résultat de la requête suivante&nbsp;:

    ```sql
    SELECT titre, album
    FROM Chanson
    WHERE groupe = 'Guns N’Roses';
    ```

    //// html | div.reponse
    /// html | div.center-table
    | titre                  | album                    |
    |:----------------------:|:------------------------:|
    | Welcome too the Jungle | Appetite for Destruction |
    ///

    Remarque&nbsp;: dans l’énoncé, la requête écrit `'Guns N’Roses'` sans espace, alors que la table contient `Guns N’ Roses`. Rigoureusement, les deux chaînes sont différentes et la requête ne renverrait aucune ligne.
    ////

1. Écrire une requête SQL permettant d’obtenir tous les titres des chansons de l’album Showbiz dans l’ordre croissant.

    //// html | div.reponse
    ```sql
    SELECT titre
    FROM Chanson
    WHERE album = 'Showbiz'
    ORDER BY titre;
    ```
    ////

1. Écrire une requête SQL permettant d’ajouter la chanson dont le titre est Megalomania de l’album Hullabaloo du groupe Muse.

    //// html | div.reponse
    ```sql
    INSERT INTO Chanson
    VALUES (10, 'Megalomania', 'Hullabaloo', 'Muse');
    ```

    (On choisit un identifiant qui n’est pas encore utilisé, ici 10.)
    ////

</div>

Amélie a remarqué une faute de frappe dans la chanson Welcome too the Jungle qui s’écrit normalement Welcome to the Jungle.

<div class="sl-steps" start="5" markdown>

1. Écrire une requête SQL permettant de corriger cette erreur.

    //// html | div.reponse
    ```sql
    UPDATE Chanson
    SET titre = 'Welcome to the Jungle'
    WHERE id = 7;
    ```

    (ou `WHERE titre = 'Welcome too the Jungle'`)
    ////

</div>

### Partie B

Dans cette partie on utilise trois tables.

Voici des extraits des trois tables `Chanson`, `Album` et `Groupe`.

<div class="center-table" markdown>

| id | titre                 | id_album |
|:--:|:----------------------|:--------:|
| 1  | Sunburn               | 1        |
| 2  | Muscle Museum         | 1        |
| 3  | Showbiz               | 1        |
| 4  | New Born              | 2        |
| 5  | Sing for Absolution   | 4        |
| 6  | Hysteria              | 4        |
| 7  | Welcome to the Jungle | 5        |
| 8  | Muscle Museum         | 3        |
| 9  | Showbiz               | 3        |

</div>
/// caption
Chanson
///

<div class="center-table" markdown>

| id | titre                    | année | id_groupe |
|:--:|:-------------------------|:-----:|:---------:|
| 1  | Showbiz                  | 1999  | 1         |
| 2  | Origin of Symmetry       | 2001  | 1         |
| 3  | Hullabaloo               | 2002  | 1         |
| 4  | Absolution               | 2003  | 1         |
| 5  | Appetite for Destruction | 1987  | 2         |

</div>
/// caption
Album
///

<div class="center-table" markdown>

| id | nom           |
|:--:|:--------------|
| 1  | Muse          |
| 2  | Guns N’ Roses |

</div>
/// caption
Groupe
///

<div class="sl-steps" start="6" markdown>

1. Expliquer l’intérêt d’utiliser trois tables `Chanson`, `Album` et `Groupe` au lieu de regrouper toutes les informations dans une seule table.

    //// html | div.reponse
    On évite la **redondance**&nbsp;: dans une table unique, le titre de l’album, son année et le nom du groupe seraient répétés pour chaque chanson. On réduit ainsi la place occupée et on évite les **incohérences** (fautes de frappe différentes d’une ligne à l’autre, comme «&nbsp;Guns N’Roses&nbsp;» et «&nbsp;Guns N’ Roses&nbsp;»). Une modification (par exemple le nom d’un groupe) ne se fait qu’à un seul endroit.
    ////

1. Expliquer le rôle de l’attribut `id_album` de la table `Chanson`.

    //// html | div.reponse
    C’est une **clé étrangère**&nbsp;: elle fait référence à la clé primaire `id` de la table `Album` et indique à quel album appartient chaque chanson. Elle permet de faire une jointure entre les deux tables.
    ////

1. Proposer alors un schéma relationnel pour cette version de la base de données. On pensera à bien spécifier les clés primaires en les soulignant et les clés étrangères en les faisant précéder par le symbole #.

    //// html | div.reponse
    * Chanson(<u>id</u>, titre, #id_album)
    * Album(<u>id</u>, titre, année, #id_groupe)
    * Groupe(<u>id</u>, nom)

    avec `Chanson.id_album` qui référence `Album.id` et `Album.id_groupe` qui référence `Groupe.id`.
    ////

1. Écrire une requête SQL permettant d’obtenir tous les noms des albums contenant la chanson Showbiz.

    //// html | div.reponse
    ```sql
    SELECT Album.titre
    FROM Album
    JOIN Chanson ON Chanson.id_album = Album.id
    WHERE Chanson.titre = 'Showbiz';
    ```

    Sur l’extrait&nbsp;: Showbiz et Hullabaloo.
    ////

1. Écrire une requête SQL permettant d’obtenir tous les titres avec le nom de l’album des chansons du groupe Muse.

    //// html | div.reponse
    ```sql
    SELECT Chanson.titre, Album.titre
    FROM Chanson
    JOIN Album ON Chanson.id_album = Album.id
    JOIN Groupe ON Album.id_groupe = Groupe.id
    WHERE Groupe.nom = 'Muse';
    ```
    ////

1. Décrire par une phrase ce qu’effectue la requête SQL suivante&nbsp;:

    ```sql
    SELECT COUNT(*) AS tot
    FROM Album AS a
    JOIN Groupe AS g ON a.id_groupe = g.id
    WHERE g.nom = 'Muse';
    ```

    //// html | div.reponse
    Elle compte le nombre d’albums du groupe Muse, et affiche ce nombre dans une colonne nommée `tot` (ici 4).
    ////

</div>

### Partie C

Dans cette partie, on utilise Python.

Amélie a remarqué que son professeur ne parle jamais d’ordre alphabétique mais d’ordre lexicographique lorsqu’il fait une requête avec `ORDER BY`.

Elle a compris qu’il s’agissait de l’ordre du dictionnaire mais elle se demande comment elle pourrait elle-même écrire une fonction `ordre_lex(mot1, mot2)` de comparaison entre deux chaînes de caractères en utilisant l’ordre lexicographique. La fonction `ordre_lex(mot1, mot2)` prend en arguments deux chaines de caractères et renvoie un booléen. Une rapide recherche lui permet de trouver le résultat suivant&nbsp;:

> Lorsque l’on compare deux chaînes de caractères suivant l’ordre lexicographique, on commence par comparer les deux premiers caractères de chacune des deux chaînes, puis en cas d’égalité on s’intéresse au second, et ainsi de suite. Le classement est donc le même que celui d’un dictionnaire. Si lors de ce procédé on dépasse la longueur d’une seule des deux chaînes, elle est considérée plus petite que l’autre. Lorsqu’on dépasse la longueur des deux chaînes au même moment, elles sont nécessairement égales.

Amélie commence par écrire quelques assertions que sa fonction devra vérifier.

<div class="sl-steps" start="12" markdown>

1. Compléter les assertions suivantes&nbsp;:

    ```python linenums="1"
    assert ordre_lex("", "a") == True
    assert ordre_lex("b", "a") == ...
    assert ordre_lex("aaa", "aaba") == ...
    ```

    //// html | div.reponse
    ```python linenums="1"
    assert ordre_lex("", "a") == True
    assert ordre_lex("b", "a") == False
    assert ordre_lex("aaa", "aaba") == True
    ```

    Pour la dernière, les deux premiers caractères sont égaux, puis `'a' < 'b'` au troisième&nbsp;: `"aaa"` précède `"aaba"`.
    ////

</div>

On suppose que les chaînes de caractères `mot1` et `mot2` ne sont composées que des lettres de l’alphabet, en minuscule, et la comparaison entre deux lettres peut se faire avec les opérateurs classiques `==` et `<`. Par exemple&nbsp;:

```pycon
>>> "" < "a"
True
>>> "b" == "a"
False
```

Enfin, le slice `mot1[1:]` renvoie la chaîne de caractère de `mot1` privée de son premier caractère. Par exemple&nbsp;:

```pycon
>>> mot1 = "abcde"
>>> mot2 = mot1[1:]
>>> mot2
"bcde"
```

<div class="sl-steps" start="13" markdown>

1. Recopier et compléter la fonction récursive `ordre_lex` ci-dessous qui prend pour paramètre deux chaînes de caractères `mot1` et `mot2` et qui renvoie `True` si `mot1` précède `mot2` dans l’ordre lexicographique.

    ```python linenums="1"
    def ordre_lex(mot1, mot2):
        if mot1 == "":
            return True
        elif mot2 == "":
            return False
        else:
            c1 = mot1[0]
            c2 = mot2[0]
            if c1 < c2:
                return ...
            elif c1 > c2:
                return ...
            else:
                return ...
    ```

    //// html | div.reponse
    ```python linenums="9"
            if c1 < c2:
                return True
            elif c1 > c2:
                return False
            else:
                return ordre_lex(mot1[1:], mot2[1:])
    ```

    En cas d’égalité des premiers caractères, on compare les deux mots privés de leur première lettre. (Avec cette fonction, deux mots égaux donnent `True`.)
    ////

1. Proposer une version itérative de la fonction `ordre_lex`.

    //// html | div.reponse
    ```python linenums="1"
    def ordre_lex(mot1, mot2):
        i = 0
        while i < len(mot1) and i < len(mot2):
            if mot1[i] < mot2[i]:
                return True
            elif mot1[i] > mot2[i]:
                return False
            i = i + 1
        # on a dépassé la longueur d'au moins un des deux mots
        return len(mot1) <= len(mot2)
    ```

    Si toutes les lettres comparées sont égales, le plus court précède l’autre (et deux mots égaux donnent `True`, comme dans la version récursive).
    ////

</div>
