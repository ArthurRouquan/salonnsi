---
hide:
  - navigation
---

[:lucide-arrow-left: Retour aux sujets](../index.md#sujets-2024){ .retour }

# Sujet 2024 Métropole Jour 2

/// html | div.pdf-links
[:lucide-file-down: Sujet complet](../pdfs/24-NSIJ2ME1.pdf){ download="24-NSIJ2ME1.pdf" }
[:lucide-file-down: Exercice 1](../pdfs/24-NSIJ2ME1-1.pdf){ download="24-NSIJ2ME1-1.pdf" }
[:lucide-file-down: Exercice 2](../pdfs/24-NSIJ2ME1-2.pdf){ download="24-NSIJ2ME1-2.pdf" }
[:lucide-file-down: Exercice 3](../pdfs/24-NSIJ2ME1-3.pdf){ download="24-NSIJ2ME1-3.pdf" }
///


## Exercice 1 – Base de données de Bob

*Cet exercice porte sur la notion de bases de données relationnelles, le langage SQL et les protocoles de sécurisation.*

### Partie A – Bases de données

L’énoncé de cette partie utilise les mots du langage SQL suivants&nbsp;: `SELECT`, `FROM`, `WHERE`, `JOIN`, `UPDATE`, `SET`, `DELETE`. L’attribut `AUTO_INCREMENT` permet d’incrémenter automatiquement un entier dans une table à l’insertion d’un nouvel élément.

Bob, qui dispose d’une très grande collection de CDs rangés sur plusieurs étagères numérotées, a mis en place une base de données. Voici la description des trois relations de cette base dont les clés primaires ont été soulignées et les clés étrangères indiquées par un #&nbsp;:

![](assets/24-NSIJ2ME1-1.1.svg){ .center-img }

<div class="sl-steps" markdown>

1. Indiquer, avec justification, s’il aurait été possible de choisir l’attribut `Nom_artiste` comme clé primaire dans la relation `CD`.

    //// html | div.reponse
    Non. Une clé primaire doit prendre une valeur différente pour chaque enregistrement. Or un même artiste peut avoir sorti plusieurs albums que Bob possède&nbsp;: plusieurs lignes de `CD` auraient alors le même `Nom_artiste`, ce que la contrainte de clé primaire interdit.
    ////

</div>

Dans la suite, on considère les clés étrangères suivantes&nbsp;:

* `CD.Nom_artiste` qui référence l’attribut `Artiste.Nom_artiste`&nbsp;;
* `Rangement.id_album` qui référence l’attribut `CD.id_album`.

Voici un extrait des enregistrements des relations `CD`, `Artiste` et `Rangement` définies plus haut&nbsp;:

<div class="center-table" markdown>

| id_album | Titre_album               | Nom_artiste    | Annee |
|:--------:|:--------------------------|:---------------|:-----:|
| 1        | 'Master of Puppets'       | 'Metallica'    | 1986  |
| 2        | 'The Marshall Mathers LP' | 'Eminem'       | 2000  |
| 3        | 'Wasting Light'           | 'Foo Fighters' | 2011  |
| 4        | 'Wishmaster'              | 'Nightwish'    | 2001  |
| 5        | 'Dead Letters'            | 'The Rasmus'   | 2003  |
| 6        | 'Somewhere in Time'       | 'Iron Maiden'  | 1986  |

</div>
/// caption
CD
///

<div class="center-table" markdown>

| Nom_artiste    | Pays          | Style   |
|:---------------|:--------------|:--------|
| 'Nightwish'    | 'Finlande'    | 'Metal' |
| 'Foo Fighters' | 'Etats-Unis'  | 'Rock'  |
| 'Metallica'    | 'Etats-Unis'  | 'Metal' |
| 'Iron Maiden'  | 'Royaume-Uni' | 'Metal' |
| 'Eminem'       | 'Etats-Unis'  | 'Rap'   |
| 'The Rasmus'   | 'Finlande'    | 'Rock'  |

</div>
/// caption
Artiste
///

<div class="center-table" markdown>

| id_album | Numero_etagere |
|:--------:|:--------------:|
| 1        | 2              |
| 2        | 1              |
| 3        | 1              |
| 4        | 3              |
| 5        | 3              |
| 6        | 2              |

</div>
/// caption
Rangement
///

<div class="sl-steps" start="2" markdown>

1. Écrire ce que renvoie la requête suivante lorsqu’on l’applique aux extraits ci-dessus.

    ```sql
    SELECT Nom_artiste
    FROM Artiste
    WHERE Pays = "Finlande";
    ```

    //// html | div.reponse
    /// html | div.center-table
    | Nom_artiste  |
    |:-------------|
    | 'Nightwish'  |
    | 'The Rasmus' |
    ///
    ////

1. Écrire à présent ce que renvoie la requête suivante.

    ```sql
    SELECT CD.Annee
    FROM CD
    JOIN Artiste
    ON CD.Nom_artiste = Artiste.Nom_artiste
    WHERE Artiste.Style = "Metal";
    ```

    //// html | div.reponse
    Les albums d’artistes de style Metal sont ceux de Metallica, Nightwish et Iron Maiden&nbsp;:

    /// html | div.center-table
    | Annee |
    |:-----:|
    | 1986  |
    | 2001  |
    | 1986  |
    ///

    Sans `DISTINCT`, l’année 1986 apparaît deux fois.
    ////

</div>

Bob se rend compte que l’album Wishmaster est en réalité sorti en 2000.

<div class="sl-steps" start="4" markdown>

1. Donner la requête qu’il doit écrire pour mettre à jour sa base de données.

    //// html | div.reponse
    ```sql
    UPDATE CD
    SET Annee = 2000
    WHERE Titre_album = 'Wishmaster';
    ```

    (ou `WHERE id_album = 4`).
    ////

1. Donner la requête qu’il doit écrire pour afficher les titres de tous les albums de “Metal” rangés sur l’étagère dont le numéro est 1.

    //// html | div.reponse
    ```sql
    SELECT CD.Titre_album
    FROM CD
    JOIN Artiste ON CD.Nom_artiste = Artiste.Nom_artiste
    JOIN Rangement ON CD.id_album = Rangement.id_album
    WHERE Artiste.Style = 'Metal' AND Rangement.Numero_etagere = 1;
    ```

    (Sur l’extrait, la requête ne renvoie aucun album.)
    ////

</div>

Bob a vendu l’album Dead Letters du groupe The Rasmus. Puisqu’il s’agissait du seul album de ce groupe qu’il possédait, il veut supprimer tous les enregistrements qui sont à présent inutiles dans les trois relations.

<div class="sl-steps" start="6" markdown>

1. Donner l’ordre dans lequel il doit les supprimer en expliquant pourquoi, puis écrire la requête correspondant à la suppression de l’album dans la relation `CD`.

    //// html | div.reponse
    On ne peut pas supprimer un enregistrement encore référencé par une clé étrangère, sinon la contrainte d’intégrité référentielle serait violée. Il faut donc supprimer&nbsp;:

    1. d’abord la ligne de `Rangement` (qui référence l’album 5)&nbsp;;
    2. puis la ligne de `CD` (qui référence l’artiste The Rasmus)&nbsp;;
    3. enfin la ligne de `Artiste`, qui n’est alors plus référencée.

    ```sql
    DELETE FROM CD
    WHERE id_album = 5;
    ```

    (ou `WHERE Titre_album = 'Dead Letters'`).
    ////

</div>

### Partie B – Sécurisation

La base de données de Bob est hébergée sur un serveur auquel il accède depuis un client sur son ordinateur personnel. Pour sécuriser la connexion, un algorithme de chiffrement symétrique est utilisé.

<div class="sl-steps" start="7" markdown>

1. Expliquer brièvement ce qu’est un algorithme de chiffrement symétrique.

    //// html | div.reponse
    Dans un chiffrement symétrique, la **même clé** sert à chiffrer et à déchiffrer les messages. Elle doit donc être partagée entre les deux interlocuteurs et rester secrète (exemples&nbsp;: AES, chiffrement XOR).
    ////

</div>

La clé de chiffrement, notée C dans la suite, est choisie aléatoirement par le serveur à chaque connexion depuis un client. Afin que le chiffrement et le déchiffrement puisse se faire sans problème, le serveur doit envoyer au client la clé C de façon sécurisée.

<div class="sl-steps" start="8" markdown>

1. Rappeler brièvement ce qu’est un algorithme de chiffrement asymétrique.

    //// html | div.reponse
    Dans un chiffrement asymétrique, chaque personne possède une **paire de clés**&nbsp;: une clé publique, diffusée à tous, et une clé privée, gardée secrète. Un message chiffré avec la clé publique ne peut être déchiffré qu’avec la clé privée associée (exemple&nbsp;: RSA).
    ////

</div>

On suppose à présent que Bob possède une clé publique et une clé privée. La clé publique de Bob est supposée connue par le serveur.

<div class="sl-steps" start="9" markdown>

1. Proposer alors une solution pour que le serveur puisse envoyer la clé C à l’ordinateur de Bob de façon sécurisée, c’est-à-dire pour que seul Bob puisse déchiffrer la clé envoyée.

    //// html | div.reponse
    * Le serveur chiffre la clé symétrique C avec la **clé publique** de Bob et envoie le résultat.
    * Seul Bob possède la clé privée associée&nbsp;: lui seul peut déchiffrer le message et obtenir C.
    * Les échanges suivants sont ensuite chiffrés de façon symétrique avec C, ce qui est plus rapide.

    C’est le principe utilisé par exemple dans TLS (HTTPS).
    ////

</div>

## Exercice 2 – Transport de marchandises

*Cet exercice porte sur la programmation orientée objets, les tris, les algorithmes gloutons, la récursivité et les assertions.*

Cet exercice est composé de trois parties dont les deux dernières sont indépendantes entre elles.

Dans cet exercice, l’entête des fonctions est décrit avec le type des objets en paramètre et le type de l’objet renvoyé. Ainsi la fonction `puissance` qui prend un paramètre flottant `x` et un entier `n` puis qui renvoie le flottant `x**n`, a pour entête `puissance(x: float, n: int) -> float`

Une entreprise transporte des marchandises. Elle souhaite maximiser son profit en optimisant le remplissage de ses moyens de transport. On considère qu’un moyen de transport est limité par son volume (exprimé en litres). Chaque marchandise est caractérisée par son prix (en euros) et son volume indivisible (en litres).

Supposons qu’on ait trois marchandises caractérisées par les couples (prix, volume) suivants&nbsp;: $m_1 = (100, 10)$, $m_2 = (100, 10)$ et $m_3 = (250, 20)$. Si le moyen de transport peut encore charger 25 litres, il vaut mieux charger la marchandise numéro 3 qui rapporte 250&nbsp;€ à l’entreprise plutôt que charger les marchandises numéros 2 et 3 qui rapportent 200&nbsp;€ au total pour le même espace utilisé.

### Partie A – Quelques outils

Nous souhaitons définir une classe `Marchandise` dont chaque instance définit une marchandise possédant deux attributs entiers `prix` et `volume`.

<div class="sl-steps" markdown>

1. Compléter le constructeur qui renvoie un objet `Marchandise`. Utiliser le mot-clé `assert` afin qu’une exception soit levée si le paramètre `v` n’est pas strictement positif.

    On rappelle que si `condition` est une expression Python booléenne s’évaluant à `True` ou `False`, l’instruction `assert condition` déclenche une exception quand la condition s’évalue à `False`.

    ```python
    class Marchandise:
        def __init__(self, p: int, v: int) -> 'Marchandise':
            ...
    ```

    //// html | div.reponse
    ```python
    class Marchandise:
        def __init__(self, p: int, v: int) -> 'Marchandise':
            assert v > 0, "le volume doit être strictement positif"
            self.prix = p
            self.volume = v
    ```
    ////

1. Donner une instruction qui permet de créer une variable `m1` représentant une marchandise d’un volume de 7 litres coûtant 20&nbsp;€.

    //// html | div.reponse
    ```python
    m1 = Marchandise(20, 7)
    ```

    Attention à l’ordre des paramètres&nbsp;: d’abord le prix, puis le volume.
    ////

1. Proposer une méthode `ratio(self) -> float` qui renvoie le ratio prix/volume d’une marchandise.

    //// html | div.reponse
    ```python
        def ratio(self) -> float:
            return self.prix / self.volume
    ```

    Il n’y a pas de risque de division par zéro, grâce à l’assertion du constructeur.
    ////

1. Proposer une fonction `prixListe(tab: list) -> int` qui renvoie le prix cumulé de l’ensemble des marchandises formant le tableau `tab`.

    //// html | div.reponse
    ```python
    def prixListe(tab: list) -> int:
        total = 0
        for m in tab:
            total = total + m.prix
        return total
    ```
    ////

</div>

### Partie B – Première approche de rangement

Le transporteur souhaite maximiser son profit. On considère que nous avons les quatre marchandises définies par les couples (prix, volume) suivants&nbsp;:

$$m_1 = (40, 20),\ m_2 = (210, 70),\ m_3 = (160, 40) \text{ et } m_4 = (50, 50).$$

<div class="sl-steps" start="5" markdown>

1. Préciser toutes les combinaisons de marchandises possibles si on ne dépasse pas un volume de 100 litres et le prix associé. En déduire la combinaison de marchandises qui maximise le prix.

    //// html | div.reponse
    /// html | div.center-table
    | combinaison      | volume (L) | prix (€) |
    |:-----------------|:----------:|:--------:|
    | aucune           | 0          | 0        |
    | $m_1$            | 20         | 40       |
    | $m_2$            | 70         | 210      |
    | $m_3$            | 40         | 160      |
    | $m_4$            | 50         | 50       |
    | $m_1, m_2$       | 90         | **250**  |
    | $m_1, m_3$       | 60         | 200      |
    | $m_1, m_4$       | 70         | 90       |
    | $m_3, m_4$       | 90         | 210      |
    ///

    Les autres combinaisons dépassent 100 L&nbsp;: $m_2, m_3$ (110 L), $m_2, m_4$ (120 L), $m_1, m_3, m_4$ (110 L), etc. La combinaison qui maximise le prix est **$m_1$ et $m_2$**, pour 250&nbsp;€.

    Remarque&nbsp;: dans l’introduction de l’exercice, il faut lire «&nbsp;les marchandises numéros 1 et 2&nbsp;» (20 litres pour 200&nbsp;€), et non 2 et 3.
    ////

</div>

Une première méthode appelée `ChargementGlouton` consiste à trier les marchandises dans l’ordre décroissant de leur prix volumique (ratio prix/volume), puis transporter en priorité les marchandises avec le plus grand prix volumique. Si une marchandise est trop volumineuse pour être transportée, on essaie avec la marchandise ayant le prix volumique juste inférieur, ce jusqu’à ce qu’aucune marchandise ne puisse rentrer. Ainsi, en notant `v_restant` le volume disponible et `m_i` la $(i + 1)$^e^ marchandise une fois les marchandises triées, l’algorithme peut s’écrire&nbsp;:

```text
ChargementGlouton
n = nombre de marchandises
POUR i ALLANT de 0 à n-1 FAIRE
| SI volume de m_i <= v_restant ALORS
| | charger m_i
| | v_restant = v_restant - volume de m_i
TRANSPORTER le chargement prévu
```

Le tri dans l’ordre décroissant des prix volumiques donne $m_3$, $m_2$, $m_1$, $m_4$. Si le moyen de transport accepte 100 litres de chargement, l’algorithme charge $m_3$ et $m_1$ pour un prix de 200&nbsp;€ (à comparer avec la combinaison trouvée précédemment pour maximiser le prix).

Par la suite, on rappelle que dans l’implémentation Python, les marchandises sont définies par des instances de la classe `Marchandise`.

On donne quelques qualificatifs&nbsp;: dichotomique, glouton, graphique, insertion, maximum, récursif, tri.

<div class="sl-steps" start="6" markdown>

1. Indiquer, sans justification, le qualificatif qui s’applique le mieux à l’algorithme précédent.

    //// html | div.reponse
    **Glouton**.
    ////

1. Recopier et compléter la fonction `tri(tab: list) -> None` ci-dessous afin qu’elle trie en place un tableau contenant des objets de type `Marchandise` selon l’ordre décroissant des ratios. Ainsi, `tab[0]` doit contenir la marchandise avec le plus haut ratio prix/volume après l’appel `tri(tab)`.

    ```python
    def tri(tab: list) -> None:
        n = len(tab)
        for i in range(1, n):
            marchandise = tab[i]
            j = i-1
            while ... and ... > ... :
                tab[j+1] = ...
                j = ...
            tab[j+1] = marchandise
    ```

    //// html | div.reponse
    On décale vers la droite les marchandises de ratio strictement plus petit que celle à insérer&nbsp;:

    ```python hl_lines="6-8"
    def tri(tab: list) -> None:
        n = len(tab)
        for i in range(1, n):
            marchandise = tab[i]
            j = i-1
            while j >= 0 and marchandise.ratio() > tab[j].ratio():
                tab[j+1] = tab[j]
                j = j - 1
            tab[j+1] = marchandise
    ```

    Le test `j >= 0` doit être placé en premier&nbsp;: grâce à l’évaluation paresseuse du `and`, on n’accède jamais à `tab[-1]`.
    ////

1. Sans justifier, préciser le nom de ce tri, ainsi que son coût temporel dans le pire des cas (constant, logarithmique, linéaire, quasi-linéaire ($n \log_2 n$), quadratique, cubique ou exponentiel).

    //// html | div.reponse
    C’est le **tri par insertion**, de coût **quadratique** dans le pire des cas.
    ////

1. Recopier et compléter la fonction `charge` suivante qui applique l’algorithme `ChargementGlouton` décrit plus haut.

    ```python
    def charge(tab: list, volume: int) -> list:
        tri(tab)
        chargement = []
        n = len(tab)
        for ...
            if ...
               ...
               ...
        return ...
    ```

    //// html | div.reponse
    ```python
    def charge(tab: list, volume: int) -> list:
        tri(tab)
        chargement = []
        n = len(tab)
        for i in range(n):
            if tab[i].volume <= volume:
                chargement.append(tab[i])
                volume = volume - tab[i].volume
        return chargement
    ```
    ////

</div>

### Partie C – Rangement optimisé par récursivité

L’algorithme précédent ne renvoie pas toujours une solution optimale. On peut donc suivre un algorithme récursif. On note `n` le nombre de marchandises et on souhaite implémenter la fonction récursive `chargeOptimale` d’entête&nbsp;:

```python
chargeOptimale(tab: list, v_restant: int, i: int) -> list
```

Un appel à cette fonction doit permettre de calculer la charge optimale pour un transport de volume `v_restant` utilisant les marchandises à partir de l’indice `i`&nbsp;:

* si `i >= n`, toutes les marchandises ont été essayées et il n’en reste plus d’autres disponibles. L’appel récursif renvoie la liste vide&nbsp;;
* si `i < n` et la marchandise d’indice `i` est de volume strictement supérieur au volume restant, l’appel récursif renvoie le résultat de l’appel effectué avec le même volume restant mais avec la marchandise suivante, c’est-à-dire `chargeOptimale(tab, v_restant, i+1)`&nbsp;;
* si `i < n` et la marchandise d’indice `i` est de volume inférieur ou égal au volume restant, il existe deux options possibles&nbsp;:
    * Option 1 soit on utilise la marchandise `i`, auquel cas le chargement contiendra cette marchandise et celles du résultat de l’appel récursif à partir de la prochaine marchandise et d’un volume restant strictement inférieur,
    * Option 2 soit on n’utilise pas la marchandise `i`, auquel cas le chargement sera le résultat de l’appel récursif avec le même volume restant mais à partir de la marchandise suivante.

    On garde l’option de chargement qui maximise le prix transporté.

<div class="sl-steps" start="10" markdown>

1. Compléter le code de la fonction `chargeOptimale` dont le principe a été décrit ci-avant.

    ```python
    def chargeOptimale(tab: list, v_restant: int, i: int) -> list:
        if i>=...:
            return ...
        else:
            if tab[i].volume > v_restant:
                return chargeOptimale(tab, v_restant, i+1)
            else:
                option1 = chargeOptimale(tab, ..., ...)
                option2 = [tab[i]] + chargeOptimale(tab, ..., ...)
                if prixListe(option1) > prixListe(option2):
                    return ...
                else:
                    return ...
    ```

    //// html | div.reponse
    Dans le code, `option1` correspond au cas où l’on **n’utilise pas** la marchandise `i`, et `option2` à celui où on l’utilise (l’ordre est inversé par rapport au texte).

    ```python
    def chargeOptimale(tab: list, v_restant: int, i: int) -> list:
        if i >= len(tab):
            return []
        else:
            if tab[i].volume > v_restant:
                return chargeOptimale(tab, v_restant, i+1)
            else:
                option1 = chargeOptimale(tab, v_restant, i+1)
                option2 = [tab[i]] + chargeOptimale(tab, v_restant - tab[i].volume, i+1)
                if prixListe(option1) > prixListe(option2):
                    return option1
                else:
                    return option2
    ```

    L’appel initial est `chargeOptimale(tab, 100, 0)`. Avec les marchandises de la partie B, il renvoie bien $[m_1, m_2]$, pour 250&nbsp;€.
    ////

</div>

## Exercice 3 – Station de ski de fond

*Cet exercice porte sur la programmation orientée objet, les graphes et utilise la structure de données dictionnaire.*

La direction de la station de ski *Le Lièvre Blanc*, spécialisée dans la pratique du ski de fond, souhaite disposer d’un logiciel lui permettant de gérer au mieux son domaine skiable. Elle confie à un développeur informatique la mission de concevoir ce logiciel. Celui-ci décide de caractériser les pistes de ski à l’aide d’une classe `Piste` et le domaine de ski par une classe `Domaine`.

Le code Python de ces deux classes est donné en [Annexe](#annexe).

### Partie A – Analyse des classes `Piste` et `Domaine`

<div class="sl-steps" markdown>

1. Lister les attributs de la classe `Piste` en précisant leur type.

    //// html | div.reponse
    * `nom`&nbsp;: chaîne de caractères (`str`)&nbsp;;
    * `denivele`&nbsp;: entier (`int`), en mètres&nbsp;;
    * `longueur`&nbsp;: nombre (`float`, éventuellement `int` comme pour `'Vincendières'`), en kilomètres&nbsp;;
    * `couleur`&nbsp;: chaîne de caractères (`str`)&nbsp;;
    * `ouverte`&nbsp;: booléen (`bool`).
    ////

</div>

La difficulté des pistes de ski de fond est représentée par 4 couleurs&nbsp;: verte, bleue, rouge et noire. La piste verte est considérée comme très facile, la piste bleue comme facile, la piste rouge de difficulté moyenne et la piste noire difficile. Dans la station de ski *Le Lièvre blanc*, l’équipe de direction décide de s’appuyer uniquement sur le dénivelé pour attribuer la couleur d’une piste de ski.

Ainsi, une piste de ski sera de couleur&nbsp;:

* `'noire'` si son dénivelé est supérieur ou égal à 100 mètres&nbsp;;
* `'rouge'` si son dénivelé est strictement inférieur à 100 mètres, mais supérieur ou égal à 70 mètres&nbsp;;
* `'bleue'` si son dénivelé est strictement inférieur à 70 mètres, mais supérieur ou égal à 40 mètres&nbsp;;
* `'verte'` si son dénivelé est strictement inférieur à 40 mètres.

<div class="sl-steps" start="2" markdown>

1. Écrire la méthode `set_couleur` de la classe `Piste` qui permet d’affecter à l’attribut `couleur` la chaîne de caractères correspondant à la couleur de la piste.

    //// html | div.reponse
    ```python
        def set_couleur(self):
            if self.denivele >= 100:
                self.couleur = 'noire'
            elif self.denivele >= 70:
                self.couleur = 'rouge'
            elif self.denivele >= 40:
                self.couleur = 'bleue'
            else:
                self.couleur = 'verte'
    ```
    ////

</div>

On exécute à présent le programme suivant afin d’attribuer la couleur adéquate à chacune des pistes du domaine skiable *Le Lièvre Blanc*.

```python linenums="1"
for piste in lievre_blanc.get_pistes():
    piste.set_couleur()
```

<div class="sl-steps" start="3" markdown>

1. Indiquer, parmi les 4 propositions ci-dessous, le type de l’élément renvoyé par l’instruction Python `lievre_blanc.get_pistes()`.

    * Proposition A&nbsp;: une chaîne de caractères&nbsp;;
    * Proposition B&nbsp;: un objet de type `Piste`&nbsp;;
    * Proposition C&nbsp;: une liste de chaînes de caractères&nbsp;;
    * Proposition D&nbsp;: une liste d’objets de type `Piste`.

    //// html | div.reponse
    **Proposition D**&nbsp;: `get_pistes` renvoie l’attribut `pistes`, une liste à laquelle `ajouter_piste` ajoute des objets `Piste(...)`.
    ////

</div>

En raison d’un manque d’enneigement, la direction de la station est souvent contrainte de fermer toutes les pistes vertes car elles sont situées généralement en bas du domaine.

<div class="sl-steps" start="4" markdown>

1. Écrire un programme Python dont l’exécution permet de procéder à la fermeture de toutes les pistes vertes en affectant la valeur `False` à l’attribut `ouverte` des pistes concernées.

    //// html | div.reponse
    ```python
    for piste in lievre_blanc.get_pistes():
        if piste.get_couleur() == 'verte':
            piste.ouverte = False
    ```
    ////

1. Écrire une fonction `pistes_de_couleur` prenant pour paramètres une chaîne de caractères `couleur` représentant la difficulté d’une piste et une liste `lst` de pistes de ski de fond. Cette fonction renvoie la liste des noms des pistes dont `couleur` est le niveau de difficulté.

    Exemple&nbsp;: l’instruction `pistes_de_couleur(lievre_blanc.get_pistes(), 'noire')` renvoie la liste `['Petit Bonheur', 'Forêt', 'Duvallon']`.

    //// html | div.reponse
    L’exemple passe la liste en premier, puis la couleur&nbsp;; on suit cet ordre&nbsp;:

    ```python
    def pistes_de_couleur(lst, couleur):
        noms = []
        for piste in lst:
            if piste.get_couleur() == couleur:
                noms.append(piste.get_nom())
        return noms
    ```
    ////

</div>

Un skieur de bon niveau se prépare assidûment pour le prochain semi-marathon, d’une distance de 21,1 kilomètres. À chaque entraînement, il note la liste des noms des pistes qu’il a parcourues et il souhaite disposer d’un outil lui indiquant si la distance totale parcourue est au moins égale à la distance qu’il devra parcourir le jour du semi-marathon.

La fonction `semi_marathon` donnée ci-dessous répond aux attentes du skieur&nbsp;: cette fonction prend en paramètre une liste `L` de noms de pistes et renvoie un booléen égal à `True` si la distance totale parcourue est strictement supérieure à 21,1 kilomètres, `False` sinon.

```python linenums="1"
def semi_marathon(L):
    distance = ...
    liste_pistes = lievre_blanc.get_pistes()
    for nom in L:
        for piste in liste_pistes:
            if piste.get_nom() == ...:
                distance = distance + ...
    return ...
```

On donne ci-dessous deux exemples d’appels à cette fonction&nbsp;:

```pycon
>>> entrainement1 = ['Verneys', 'Chateau enneigé', 'Rois mages', 'Diablotin']
>>> semi_marathon(entrainement1)
True
>>> entrainement2 = ['Esseillon', 'Aigle Royal', 'Duvallon']
>>> semi_marathon(entrainement2)
False
```

<div class="sl-steps" start="6" markdown>

1. Recopier et compléter la fonction `semi_marathon`.

    //// html | div.reponse
    ```python linenums="1" hl_lines="2 6-8"
    def semi_marathon(L):
        distance = 0
        liste_pistes = lievre_blanc.get_pistes()
        for nom in L:
            for piste in liste_pistes:
                if piste.get_nom() == nom:
                    distance = distance + piste.get_longueur()
        return distance > 21.1
    ```

    Pour `entrainement1`, on trouve $2{,}5 + 10{,}7 + 5{,}5 + 6{,}8 = 25{,}5$ km, donc `True`. Cela suppose que `'Chateau enneigé'` soit bien écrit `'Château enneigé'` comme dans l’annexe&nbsp;; sinon, la piste n’est pas trouvée et on obtient 14,8 km, donc `False`. Pour `entrainement2`&nbsp;: $1{,}8 + 10{,}1 + 3{,}4 = 15{,}3$ km, donc `False`.
    ////

</div>

### Partie B – Recherche par force brute

Le plan des pistes du domaine *Le Lièvre Blanc* peut être représenté par le graphe suivant&nbsp;:

![](assets/24-NSIJ2ME1-3.1.svg){ .center-img }
/// caption
Figure 1. Graphe du domaine *Le Lièvre Blanc*
///

Sur chaque arête, on a indiqué le nom de la piste et sa longueur en kilomètres. Les sommets correspondent à des postes de secours.

Un pisteur-secouriste de permanence au point de secours D est appelé pour une intervention en urgence au point de secours A. La motoneige de la station étant en panne, il ne peut s’y rendre qu’en skis de fond. Il décide de minimiser la distance parcourue et cherche à savoir quel est le meilleur parcours possible. Pour l’aider à répondre à ce problème, on décide d’implémenter le graphe ci-dessus grâce au dictionnaire de dictionnaires suivant&nbsp;:

```python
domaine = {'A' : {'G' : 7.5, 'H' : 6.8},
           'B' : {'C' : 3.0, 'D' : 9.2, 'E' : 1.8, 'F' : 4.6},
           'C' : {'B' : 3.0, 'D' : 2.5, 'E' : 6.1, 'G' : 10.7},
           'D' : {'B' : 9.2, 'C' : 2.5},
           'E' : {'B' : 1.8, 'C' : 6.1, 'F' : 10.1, 'G' : 12.7},
           'F' : {'B' : 4.6, 'E' : 10.1, 'G' : 2.6, 'H' : 3.4},
           'G' : {'A' : 7.5, 'C' : 10.7, 'E' : 12.7, 'F' : 2.6,
                  'H' : 5.5},
           'H' : {'A' : 6.8, 'F' : 3.4, 'G' : 5.5} }
```

<div class="sl-steps" start="7" markdown>

1. Écrire une instruction Python permettant d’afficher la longueur de la piste allant du sommet `'E'` au sommet `'F'`.

    //// html | div.reponse
    ```python
    print(domaine['E']['F'])
    ```

    Elle affiche `10.1`.
    ////

1. Écrire une fonction `voisins` qui prend en paramètres un graphe `G` et un sommet `s` du graphe `G` et qui renvoie la liste des voisins du sommet `s`.

    Exemple&nbsp;: l’instruction `voisins(domaine, 'B')` renvoie la liste `['C', 'D', 'E', 'F']`.

    //// html | div.reponse
    Les voisins de `s` sont les clés du dictionnaire `G[s]`&nbsp;:

    ```python
    def voisins(G, s):
        liste = []
        for v in G[s]:
            liste.append(v)
        return liste
    ```

    (ou plus simplement `return list(G[s])`).
    ////

1. Recopier et compléter la fonction `longueur_chemin` donnée ci-dessous&nbsp;: cette fonction prend en paramètres un graphe `G` et un chemin du graphe `G` sous la forme d’une liste de sommets et renvoie sa longueur en kilomètres.

    Exemple&nbsp;: l’instruction `longueur_chemin(domaine, ['B', 'E', 'F', 'H'])` renvoie le nombre flottant `15.3`.

    ```python linenums="1"
    def longueur_chemin(G, chemin):
        precedent = ...
        longueur = 0
        for i in range(1, len(chemin)):
            longueur = longueur + ...
            precedent = ...
        return ...
    ```

    //// html | div.reponse
    ```python linenums="1" hl_lines="2 5-7"
    def longueur_chemin(G, chemin):
        precedent = chemin[0]
        longueur = 0
        for i in range(1, len(chemin)):
            longueur = longueur + G[precedent][chemin[i]]
            precedent = chemin[i]
        return longueur
    ```
    ////

</div>

On donne ci-dessous une fonction `parcours` qui renvoie la liste de tous les chemins du graphe `G` partant du sommet `depart` et parcourant les sommets de façon unique, c’est-à-dire qu’un sommet est atteint au plus une fois dans un chemin.

Par exemple, l’appel `parcours(domaine, 'A')` renvoie la liste de tous les chemins partant du sommet A dans le graphe `domaine` sans se soucier ni de la longueur du chemin, ni du sommet d’arrivée. Ainsi, `['A', 'G', 'C']` est un chemin possible, tout comme `['A', 'G', 'C', 'B', 'E', 'F', 'H']`.

```python linenums="1"
def parcours(G, depart, chemin = [], lst_chemins = []):
    if chemin == []:
        chemin = [depart]
    for sommet in voisins(G, depart):
        if sommet not in chemin:
            lst_chemins.append(chemin + [sommet])
            parcours(G, sommet, chemin + [sommet])
    return lst_chemins
```

<div class="sl-steps" start="10" markdown>

1. Expliquer en quoi la fonction `parcours` est une fonction récursive.

    //// html | div.reponse
    La fonction `parcours` s’appelle elle-même (ligne 7), pour prolonger le chemin à partir de chaque voisin non encore visité. La récursion s’arrête quand tous les voisins du sommet courant sont déjà dans le chemin, car la boucle ne fait alors plus d’appel.
    ////

</div>

Un appel à la fonction `parcours` précédente renvoie une liste de chemins dans laquelle figurent des doublons.

<div class="sl-steps" start="11" markdown>

1. Recopier et compléter la fonction `parcours_dep_arr` ci-après qui renvoie la liste des chemins partant du sommet `depart` et se terminant par le sommet `arrivee` dans le graphe `G` entrés en paramètres. La liste renvoyée ne doit pas comporter de doublons. Attention, plusieurs lignes de code sont nécessaires.

    ```python linenums="1"
    def parcours_dep_arr(G, depart, arrivee):
        liste = parcours(G, depart)
        ...
    ```

    //// html | div.reponse
    On ne garde que les chemins qui commencent par `depart` et se terminent par `arrivee`, sans les ajouter deux fois&nbsp;:

    ```python linenums="1"
    def parcours_dep_arr(G, depart, arrivee):
        liste = parcours(G, depart)
        resultat = []
        for chemin in liste:
            if chemin[0] == depart and chemin[-1] == arrivee and chemin not in resultat:
                resultat.append(chemin)
        return resultat
    ```

    Les doublons viennent du paramètre par défaut mutable `lst_chemins = []`&nbsp;: cette liste est créée une seule fois et conservée d’un appel à l’autre. Les appels successifs à `parcours` y accumulent donc les chemins déjà trouvés, y compris ceux qui partent d’un autre sommet, d’où le test `chemin[0] == depart`.
    ////

1. Recopier et compléter la fonction `plus_court` donnée ci-dessous. La fonction `plus_court` prend pour paramètres un graphe `G`, un sommet de départ `depart` et un sommet d’arrivée `arrivee`&nbsp;; elle renvoie un des chemins les plus courts sous la forme d’une liste de sommets.

    ```python linenums="1"
    def plus_court(G, depart, arrivee):
        liste_chemins = parcours_dep_arr(G, depart, arrivee)
        chemin_plus_court = ...
        minimum = longueur_chemin(G, chemin_plus_court)
        for chemin in liste_chemins:
            longueur = longueur_chemin(G, chemin)
            if ...:
                minimum = ...
                chemin_plus_court = ...
        return chemin_plus_court
    ```

    //// html | div.reponse
    ```python linenums="1" hl_lines="3 7-9"
    def plus_court(G, depart, arrivee):
        liste_chemins = parcours_dep_arr(G, depart, arrivee)
        chemin_plus_court = liste_chemins[0]
        minimum = longueur_chemin(G, chemin_plus_court)
        for chemin in liste_chemins:
            longueur = longueur_chemin(G, chemin)
            if longueur < minimum:
                minimum = longueur
                chemin_plus_court = chemin
        return chemin_plus_court
    ```

    `plus_court(domaine, 'D', 'A')` renvoie `['D', 'C', 'B', 'F', 'G', 'A']`, d’une longueur de 20,2 km.
    ////

1. Expliquer en quoi le choix fait par le pisteur-secouriste de choisir la distance minimale pour arriver le plus rapidement possible sur le lieu de l’incident est discutable. Proposer un meilleur critère de choix.

    //// html | div.reponse
    En ski de fond, la vitesse dépend beaucoup du relief&nbsp;: une piste courte mais à fort dénivelé (comme Forêt, 145 m pour 2,6 km) peut être bien plus lente à parcourir qu’une piste plus longue et plate. La distance minimale ne donne donc pas forcément le trajet le plus rapide. De plus, certaines pistes peuvent être fermées (attribut `ouverte`).

    Un meilleur critère serait le **temps de parcours estimé** de chaque piste, qui tient compte de la longueur et du dénivelé (voire de l’état de la neige). On l’utiliserait comme poids des arêtes, en excluant les pistes fermées, puis on chercherait le chemin de durée minimale (par exemple avec l’algorithme de Dijkstra).
    ////

</div>

### Annexe

```python linenums="1"
# Pistes
class Piste:
    def __init__(self, nom, denivele, longueur):
        self.nom = nom
        self.denivele = denivele   # en mètres
        self.longueur = longueur   # en kilomètres
        self.couleur = ''
        self.ouverte = True

    def get_nom(self):
        return self.nom

    def get_longueur(self):
        return self.longueur

    def set_couleur(self):
        # À compléter

    def get_couleur(self):
        return self.couleur

# Domaine skiable
class Domaine:
    def __init__(self, a):
        self.nom = a
        self.pistes = []

    def ajouter_piste(self, nom_piste, denivele, longueur):
        self.pistes.append(Piste(nom_piste, denivele, longueur))

    def get_pistes(self):
        return self.pistes

# Programme principal
lievre_blanc = Domaine("Le Lièvre Blanc")
lievre_blanc.ajouter_piste('Aveyrole', 62, 9.2)
lievre_blanc.ajouter_piste('Verneys', 10, 2.5)
lievre_blanc.ajouter_piste('Vincendières', 45, 3)
lievre_blanc.ajouter_piste('Ribon', 70, 6.1)
lievre_blanc.ajouter_piste('Esseillon', 8, 1.8)
lievre_blanc.ajouter_piste('Petit Bonheur', 310, 4.6)
lievre_blanc.ajouter_piste('Aigle Royal', 85, 10.1)
lievre_blanc.ajouter_piste('Château enneigé', 54, 10.7)
lievre_blanc.ajouter_piste('Sallanches', 78, 12.7)
lievre_blanc.ajouter_piste('Forêt', 145, 2.6)
lievre_blanc.ajouter_piste('Hermine', 27, 7.5)
lievre_blanc.ajouter_piste('Rois mages', 42, 5.5)
lievre_blanc.ajouter_piste('Diablotin', 76, 6.8)
lievre_blanc.ajouter_piste('Duvallon', 200, 3.4)
```
