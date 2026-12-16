---
hide:
  - navigation
---

[:lucide-arrow-left: Retour aux sujets](../index.md#sujets-2025){ .retour }

# Sujet 2025 Amérique du Nord Jour 1

/// html | div.pdf-links
[:lucide-file-down: Sujet complet](../pdfs/25-NSIJ1AN1.pdf){ download="25-NSIJ1AN1.pdf" }
[:lucide-file-down: Exercice 1](../pdfs/25-NSIJ1AN1-1.pdf){ download="25-NSIJ1AN1-1.pdf" }
[:lucide-file-down: Exercice 2](../pdfs/25-NSIJ1AN1-2.pdf){ download="25-NSIJ1AN1-2.pdf" }
[:lucide-file-down: Exercice 3](../pdfs/25-NSIJ1AN1-3.pdf){ download="25-NSIJ1AN1-3.pdf" }
///


## Exercice 1 – Clé de détermination des plantes

*Cet exercice porte sur les arbres binaires, la récursivité et la programmation orientée objet.*

Cet exercice porte sur l’identification de végétaux (tilleul, ficus, …) à partir de caractéristiques de leurs *folia* (nom scientifique des feuilles d’un végétal)&nbsp;: simples ou complexes, disposées de façon alternée ou non, etc.

Par exemple, un tilleul a des *folia* simples, disposées de façon alternée mais pas en hélice, en forme de cœur et à bord denté. Un ficus a également des *folia* simples et disposées de façon alternée. Cependant elles sont insérées en hélice et sont de forme ovale. Un robinier a des *folia* complexes, disposées de façon alternée et non dentées.

Pour identifier un végétal à l’aide des caractéristiques de ses *folia*, on utilise un arbre binaire appelé **arbre de décision**. Un exemple de tel arbre de décision est partiellement représenté sur la figure 1 ci-dessous (les parties non représentées de cet arbre sont indiquées par des points de suspension).

![](assets/25-NSIJ1AN1-1.1.svg){ .center-img }
/// caption
Figure 1. Extrait d’un arbre de décision aidant à reconnaître un végétal à partir des caractéristiques de ses *folia*.
///

Les rectangles sont les **nœuds** de l’arbre de décision. Ils correspondent chacun à une question. Les ovales sont les **feuilles** de l’arbre de décision. Ils correspondent chacun à un ensemble de végétaux. Pour chaque question, il est possible de répondre par oui ou par non ce qui permet d’atteindre soit un nouveau nœud, c’est-à-dire une nouvelle question, soit une feuille de l’arbre de décision. Cette feuille contient le plus souvent un seul végétal, éventuellement plusieurs si leurs *folia* ont les mêmes caractéristiques, et éventuellement aucun si aucun végétal connu ne présente ces caractéristiques. Par exemple, robinier et noyer ont tous les deux des *folia* complexes (non simples), disposées de façon alternée et non dentées&nbsp;: ils sont donc dans la même feuille de l’arbre de décision de la figure 1.

<div class="sl-steps" markdown>

1. On observe un végétal dont les *folia* sont complexes (non simples), disposées de façon alternée et à bord denté. D’après l’arbre de décision de la figure 1, peut-on identifier ce végétal&nbsp;? Si oui, quel est-il&nbsp;?

    //// html | div.reponse
    On suit les branches «&nbsp;non&nbsp;» (Feuilles simples&nbsp;?), «&nbsp;oui&nbsp;» (Disposées de façon alternée&nbsp;?) puis «&nbsp;oui&nbsp;» (Bord denté&nbsp;?)&nbsp;: on arrive à la feuille contenant uniquement le **sorbier**. Le végétal est donc identifié.
    ////

1. On observe un végétal dont les *folia* sont simples, disposées de façon alternée, insérées en hélice et ne sont pas de forme d’ovale. D’après l’arbre de décision de la figure 1, peut-on identifier ce végétal&nbsp;? Si oui, quel est-il&nbsp;?

    //// html | div.reponse
    On suit «&nbsp;oui&nbsp;», «&nbsp;oui&nbsp;», «&nbsp;oui&nbsp;» puis «&nbsp;non&nbsp;» (En forme d’ovale&nbsp;?)&nbsp;: on arrive à une feuille vide (`-`). Aucun végétal connu ne présente ces caractéristiques&nbsp;: **on ne peut pas l’identifier**.
    ////

</div>

L’arbre de décision est représenté en langage Python en utilisant une classe `Noeud` et une classe `Feuille_resultat` dont les définitions sont données ci-dessous.

```python linenums="1"
class Noeud:
    def __init__(self, question, sioui, sinon):
        self.question = question
        self.sioui = sioui
        self.sinon = sinon
```

```python linenums="1"
class Feuille_resultat:
    def __init__(self, vegetaux):
        self.vegetaux = vegetaux
```

La classe `Noeud` a trois attributs&nbsp;:

* un attribut `question`, qui est une chaîne de caractères représentant une question&nbsp;;
* un attribut `sioui`, qui peut être soit un objet de la classe `Noeud` représentant une autre question, soit un objet de la classe `Feuille_resultat`&nbsp;;
* un attribut `sinon`, qui peut être soit un objet de la classe `Noeud` représentant une autre question, soit un objet de la classe `Feuille_resultat`.

La classe `Feuille_resultat` a un seul attribut, `vegetaux`, qui est une liste (éventuellement vide) de chaînes de caractères, dans laquelle chaque chaîne est le nom d’un végétal.

Par exemple, pour l’arbre de décision de la figure 1, pour le `Noeud` dont la question est `'En forme d’ovale?'`, l’attribut `sioui` est un objet de la classe `Feuille_resultat` dont l’attribut `vegetaux` est la liste `['Ficus']` alors que l’attribut `sinon` de ce nœud est un objet de la classe `Feuille_resultat` dont l’attribut `vegetaux` est la liste vide.

<div class="sl-steps" start="3" markdown>

1. Écrire en langage Python le code permettant de construire l’arbre de décision de la **figure 2** ci-dessous et de l’affecter à une variable nommée `arbre_2`.

    ![](assets/25-NSIJ1AN1-1.2.svg){ .center-img }
    /// caption
    Figure 2. Arbre de décision 2.
    ///

    //// html | div.reponse
    ```python
    arbre_2 = Noeud('Simples ?',
                    Feuille_resultat([]),
                    Noeud('Alternées ?',
                          Noeud('Bord denté ?',
                                Feuille_resultat(['Sorbier']),
                                Feuille_resultat(['Robinier', 'Noyer'])),
                          Feuille_resultat([])))
    ```
    ////

</div>

On souhaite écrire une méthode `est_resultat` pour chacune des classes `Noeud` et `Feuille_resultat`. Un objet de la classe `Feuille_resultat` est un résultat, la méthode doit renvoyer `True`. Un objet de la classe `Noeud` n’est pas un résultat, la méthode doit renvoyer `False`.

<div class="sl-steps" start="4" markdown>

1. Écrire le code de la méthode `est_resultat` pour la classe `Noeud`.

    //// html | div.reponse
    ```python
        def est_resultat(self):
            return False
    ```
    ////

1. Écrire le code de la méthode `est_resultat` pour la classe `Feuille_resultat`.

    //// html | div.reponse
    ```python
        def est_resultat(self):
            return True
    ```
    ////

</div>

On souhaite connaître le nombre de végétaux identifiables par un arbre de décision.

<div class="sl-steps" start="6" markdown>

1. Écrire le code de la méthode `nb_vegetaux` pour la classe `Feuille_resultat`.

    //// html | div.reponse
    ```python
        def nb_vegetaux(self):
            return len(self.vegetaux)
    ```
    ////

1. Écrire le code de la méthode `nb_vegetaux` pour la classe `Noeud`, qui prend en compte tous les végétaux identifiables à partir de ce nœud.

    //// html | div.reponse
    Les végétaux identifiables depuis un nœud sont ceux de ses deux sous-arbres&nbsp;:

    ```python
        def nb_vegetaux(self):
            return self.sioui.nb_vegetaux() + self.sinon.nb_vegetaux()
    ```
    ////

</div>

On souhaite enfin écrire une méthode `liste_questions` pour chacune des classes `Noeud` et `Feuille_resultat` afin d’obtenir la liste des questions présentes dans un arbre de décision. L’ordre des éléments dans cette liste n’a pas d’importance, de plus elle peut contenir des doublons. On remarque que&nbsp;:

* si `f` est un objet de la classe `Feuille_resultat`, alors `#!py f.liste_questions()` est la liste vide&nbsp;;
* le résultat de l’appel `#!py arbre_2.liste_questions()` est la liste `#!py ['Simples ?', 'Alternées ?', 'Bord denté ?']` (ou une liste avec les mêmes éléments mais dans un ordre différent).

<div class="sl-steps" start="8" markdown>

1. Écrire le code de la méthode `liste_questions` pour la classe `Feuille_resultat`.

    //// html | div.reponse
    ```python
        def liste_questions(self):
            return []
    ```
    ////

1. Écrire le code de la méthode `liste_questions` pour la classe `Noeud`, qui prend en compte toutes les questions accessibles à partir de ce nœud. On rappelle que l’opérateur `+` en Python permet de concaténer des listes, par exemple la valeur de l’expression `#!py [1,2]+[3,4,5]` est la liste `#!py [1,2,3,4,5]`.

    //// html | div.reponse
    ```python
        def liste_questions(self):
            return [self.question] + self.sioui.liste_questions() + self.sinon.liste_questions()
    ```
    ////

</div>

Pour représenter les caractéristiques des *folia* d’un végétal, on utilise un dictionnaire. Les clés du dictionnaire sont les questions de l’arbre de décision et les valeurs sont `True` ou `False` selon la réponse.

Par exemple, le dictionnaire décrivant les *folia* du sorbier pour l’arbre de décision de la figure 2 est le dictionnaire `folia_sorbier` défini ci-dessous.

```python linenums="1"
folia_sorbier = {
  'Simples ?': False,
  'Alternées ?': True,
  'Bord denté ?': True
}
```

En revanche le dictionnaire `folia_tilleul` ci-dessous qui décrit (partiellement) les *folia* du tilleul n’est pas adapté pour l’arbre de décision de la figure 1 car des données sont manquantes. Par exemple, la question `'Feuilles simples ?'` n’est pas une clé de ce dictionnaire alors que c’est une question présente dans l’arbre.

```python linenums="1"
folia_tilleul = {
  "En forme d'ovale ?": False,
  'Disposées de façon alternée ?': True,
  'Bord denté ?': True
}
```

On cherche à éviter ce genre de cas, afin de ne pas utiliser un arbre de décision pour classifier un végétal à partir d’un dictionnaire qui n’est pas assez renseigné.

<div class="sl-steps" start="10" markdown>

1. Écrire une fonction `est_bien_renseigne` qui prend en paramètres&nbsp;:

    * un dictionnaire `dico_vegetal` qui donne les caractéristiques des *folia* d’un végétal,
    * un arbre de décision représenté par un objet `arbre` de la classe `Feuille_resultat` ou de la classe `Noeud`,

    et qui renvoie `True` si toutes les questions présentes dans `arbre` sont des clés de `dico_vegetal`.

    //// html | div.reponse
    ```python
    def est_bien_renseigne(dico_vegetal, arbre):
        for question in arbre.liste_questions():
            if question not in dico_vegetal:
                return False
        return True
    ```
    ////

1. Écrire une fonction `identifier_vegetaux` qui prend en paramètres&nbsp;:

    * un dictionnaire `dico_vegetal` qui donne les caractéristiques des *folia* d’un végétal,
    * un arbre de décision représenté par un objet `arbre` de la classe `Feuille_resultat` ou de la classe `Noeud`,

    et qui renvoie la liste, éventuellement vide, des noms des végétaux dont les *folia* correspondent aux caractéristiques du dictionnaire.

    Par exemple l’appel `#!py identifier_vegetaux(arbre_2,folia_sorbier)` devra renvoyer la liste `#!py ['Sorbier']`.

    On suppose que toutes les questions de l’arbre de décision `arbre` apparaissent comme des clés dans le dictionnaire `dico_vegetal`.

    //// html | div.reponse
    On descend dans l’arbre en suivant la réponse à chaque question jusqu’à atteindre une feuille. L’exemple d’appel passe l’arbre en premier&nbsp;; on suit ici cet ordre (l’énoncé liste les paramètres dans l’ordre inverse, les deux sont acceptables pourvu que l’on reste cohérent)&nbsp;:

    ```python
    def identifier_vegetaux(arbre, dico_vegetal):
        if arbre.est_resultat():
            return arbre.vegetaux
        if dico_vegetal[arbre.question]:
            return identifier_vegetaux(arbre.sioui, dico_vegetal)
        else:
            return identifier_vegetaux(arbre.sinon, dico_vegetal)
    ```
    ////

</div>


## Exercice 2 – Expédition de colis

*Cet exercice porte sur la programmation orientée objet, la récursivité et les algorithmes gloutons.*

Une entreprise souhaite gérer les colis qu’elle expédie à l’aide d’une application informatique. On sait que chaque colis a un identifiant unique, un poids, une adresse de livraison et un état. Pour chacun d’entre eux, trois états sont possibles&nbsp;: «&nbsp;préparé&nbsp;», «&nbsp;transit&nbsp;» ou «&nbsp;livré&nbsp;».

Pour cela, on a créé une classe `Colis` avec les attributs suivants&nbsp;:

* `id`&nbsp;: un identifiant unique (de type `str`)&nbsp;;
* `poids`&nbsp;: le poids du colis en kilogrammes (de type `float`)&nbsp;;
* `adresse`&nbsp;: l’adresse de destination (de type `str`)&nbsp;;
* `etat`&nbsp;: l’état du colis (de type `str` parmi `'préparé'`, `'transit'`, `'livré'`).

Lorsque l’on crée une instance de la classe `Colis`, l’attribut `etat` est initialisé à `'préparé'` tandis que les valeurs des autres attributs sont passées en paramètres. Voici le début du code Python de la classe `Colis`&nbsp;:

```python linenums="1"
class Colis:
    def __init__(self, id, poids, adresse):
        self.id = id
        self.poids = poids
        self.adresse = adresse
        self.etat = 'préparé'
```

On crée, par exemple, les deux colis suivants&nbsp;:

```python
colisA = Colis('AC12', 5.0, '20 rue de la paix 57000 Metz')
colisB = Colis('AF34', 10.25, '32 rue du centre 57000 Metz')
```

<div class="sl-steps" markdown>

1. Écrire la méthode `passer_transit` de la classe `Colis` qui permet de mettre l’état du colis à la valeur `'transit'`.

    //// html | div.reponse
    ```python
        def passer_transit(self):
            self.etat = 'transit'
    ```
    ////

</div>

On dispose de la fonction `ajouter_colis` suivante&nbsp;:

```python linenums="1"
def ajouter_colis(liste, colis):
    # ajoute le colis à la fin de la liste
    liste.append(colis)
```

Par exemple, après l’exécution des trois instructions suivantes, on a ajouté les deux colis créés précédemment à la liste `liste_colis`&nbsp;:

```python linenums="1"
liste_colis = []
ajouter_colis(liste_colis, colisA)
ajouter_colis(liste_colis, colisB)
```

<div class="sl-steps" start="2" markdown>

1. Dans cette question uniquement, on considère que l’acheminement des colis de plus de 25&nbsp;kg est refusé par le transporteur.

    Recopier et modifier le code de la fonction `ajouter_colis` afin qu’elle ajoute le colis à la liste si son poids est inférieur ou égal à 25&nbsp;kg et qu’elle affiche le message «&nbsp;Dépassement du poids maximal autorisé&nbsp;» sinon.

    //// html | div.reponse
    ```python
    def ajouter_colis(liste, colis):
        if colis.poids <= 25:
            liste.append(colis)
        else:
            print("Dépassement du poids maximal autorisé")
    ```
    ////

1. Écrire une fonction `nb_colis` qui prend en paramètre une liste d’objets de la classe `Colis` et qui renvoie le nombre de colis présents dans cette liste.

    //// html | div.reponse
    ```python
    def nb_colis(liste):
        return len(liste)
    ```
    ////

1. Recopier et compléter les lignes 2 et 4 du code ci-après de la fonction `poids_total` qui prend en paramètre une liste d’objets de la classe `Colis` et qui renvoie le poids total de l’ensemble des colis de cette liste.

    ```python linenums="1"
    def poids_total(liste):
        total = ...
        for c in liste :
            total = ...
        return total
    ```

    //// html | div.reponse
    ```python linenums="1" hl_lines="2 4"
    def poids_total(liste):
        total = 0
        for c in liste :
            total = total + c.poids
        return total
    ```
    ////

1. Écrire une fonction `liste_colis_etat` qui prend en paramètres une liste d’objets de la classe `Colis` et une chaîne de caractères `statut` (parmi `'préparé'`, `'transit'` ou `'livré'`) et qui renvoie une nouvelle liste contenant l’ensemble des colis de cette liste dont l’état est le même que `statut`.

    //// html | div.reponse
    ```python
    def liste_colis_etat(liste, statut):
        return [c for c in liste if c.etat == statut]
    ```
    ////

</div>

L’entreprise tente d’optimiser, à l’aide d’un algorithme glouton, le chargement des colis dans un camion ayant une capacité exprimée en kilogrammes, sans tenir compte de la contrainte de volume. La procédure gloutonne adoptée est la suivante&nbsp;: on charge les colis dans le camion en les choisissant par ordre décroissant de leur poids, sans dépasser la capacité du camion.

Pour cela, il est nécessaire de travailler sur une liste de colis triés par ordre de poids décroissants. La fonction `tri_decroissant` permet de réaliser ce tri.

```python linenums="1"
def tri_decroissant(liste):
    n = len(liste)
    for i in range(n - 1):
        min_pos = i
        for j in range(i + 1, n):
            if liste[j].poids > liste[min_pos].poids:
                min_pos = j
        # Échanger les éléments
        temp = liste[i]
        liste[i] = liste[min_pos]
        liste[min_pos] = temp
    return liste
```

<div class="sl-steps" start="6" markdown>

1. Donner le nom du tri utilisé dans la fonction `tri_decroissant` ainsi que son coût dans le pire des cas.

    //// html | div.reponse
    C’est un **tri par sélection**&nbsp;: à chaque étape on cherche le plus lourd des colis restants et on le place en position `i`. Son coût est **quadratique**, en O(n²), dans le pire des cas (et même dans tous les cas).
    ////

1. Citer un autre algorithme de tri qui aurait pu être utilisé, ainsi que son coût dans le pire des cas.

    //// html | div.reponse
    Le **tri fusion**, de coût en O(n log n) dans le pire des cas (on pouvait aussi citer le tri par insertion, de coût quadratique).
    ////

</div>

Le code Python ci-après présente la fonction récursive `chargement_glouton` dont les paramètres sont&nbsp;:

* `liste`&nbsp;: une liste de colis triés par poids décroissants&nbsp;;
* `rang`&nbsp;: un indice compris entre 0 inclus et `len(liste)` inclus&nbsp;;
* `capacite`&nbsp;: une charge exprimée en kilogrammes&nbsp;;

et qui renvoie la liste des colis à charger en appliquant l’algorithme glouton, en supposant que la charge restante dans le camion est `capacite`, et en ne considérant que les colis de `liste` d’indice supérieur ou égal à `rang`.

```python linenums="1"
def chargement_glouton(liste, rang, capacite):
    if rang == len(liste):
        return ...
    elif liste[rang].poids <= ...:
        return ... + chargement_glouton(liste, ..., ...)
    else:
        return chargement_glouton(liste, ..., ...)
```

<div class="sl-steps" start="8" markdown>

1. Recopier et compléter le code ci-dessus de la fonction `chargement_glouton`.

    //// html | div.reponse
    ```python linenums="1"
    def chargement_glouton(liste, rang, capacite):
        if rang == len(liste):
            return []
        elif liste[rang].poids <= capacite:
            return [liste[rang]] + chargement_glouton(liste, rang + 1, capacite - liste[rang].poids)
        else:
            return chargement_glouton(liste, rang + 1, capacite)
    ```
    ////

1. Expliquer brièvement pourquoi, lors d’un appel à la fonction `chargement_glouton`, on peut obtenir l’erreur suivante.

    ```pycon
    RecursionError: maximum recursion depth exceeded while calling a Python object.
    ```

    //// html | div.reponse
    Chaque appel fait un appel récursif avec `rang + 1`&nbsp;: un appel `#!py chargement_glouton(liste, 0, capacite)` provoque `len(liste) + 1` appels imbriqués. Si la liste contient beaucoup de colis (plus d’environ 1000), on dépasse la profondeur maximale de la pile d’appels autorisée par Python (1000 par défaut), d’où cette erreur.
    ////

1. Écrire une fonction `chargement_glouton2` itérative (sans récursivité) qui prend en paramètres `liste` une liste de colis triés par poids décroissants et `capacite` la capacité du camion exprimée en kilogrammes, et qui renvoie la liste des colis à charger pour maximiser le poids total sans dépasser la capacité.

    On pourra créer une liste `colis_a_charger`, puis parcourir les colis triés en les ajoutant à cette liste tant que le poids total n’excède pas la capacité du camion.

    //// html | div.reponse
    Comme la version récursive, on ajoute chaque colis qui tient encore dans le camion&nbsp;:

    ```python
    def chargement_glouton2(liste, capacite):
        colis_a_charger = []
        charge = 0
        for c in liste:
            if charge + c.poids <= capacite:
                colis_a_charger.append(c)
                charge = charge + c.poids
        return colis_a_charger
    ```
    ////

</div>


## Exercice 3 – Groupes d’enfants

*Cet exercice porte sur les graphes, les bases de données, les tris, les algorithmes gloutons et la récursivité.*

Une association s’occupe d’enfants de 0 à 18 ans. Elle souhaite pouvoir former des groupes d’enfants qui s’entendent durant les activités proposées.

### Partie A&nbsp;: base de données

Dans cette partie, on pourra utiliser les clauses du langage SQL pour&nbsp;:

* construire des requêtes d’interrogation à l’aide de `SELECT`, `FROM`, `WHERE` (avec les opérateurs logiques `AND`, `OR`), `JOIN ... ON`&nbsp;;
* construire des requêtes d’insertion et de mise à jour à l’aide de `UPDATE`, `INSERT`, `DELETE`&nbsp;;
* affiner les recherches à l’aide de `DISTINCT`, `ORDER BY`.

On considère une base de données composée des 3 tables suivantes.

* Table **parent**&nbsp;:
    * `nom` est le nom de famille du parent&nbsp;;
    * `tel` est le numéro de téléphone du parent&nbsp;;
    * `codep` est le code postal de la ville où réside le parent.
* Table **enfant**&nbsp;:
    * `id` est l’identifiant de l’enfant pour l’association&nbsp;;
    * `prenom` est le prénom de l’enfant&nbsp;;
    * `num_parent` est le téléphone du parent référent (par souci de simplicité, on suppose qu’un enfant n’est référencé que par un seul parent)&nbsp;;
    * `annee` est l’année de naissance de l’enfant.
* Table **mesentente**&nbsp;:
    * `enfant1` est l’identifiant d’un premier enfant&nbsp;;
    * `enfant2` est l’identifiant d’un second enfant.

Ainsi, on considère que deux enfants qui se trouvent sur la même ligne dans la table **mesentente** ne peuvent pas effectuer de sortie ensemble.

Le schéma relationnel de la BDD est donné en figure 1, avec la convention que les attributs formant une clef primaire sont soulignés tandis que ceux d’une clef étrangère sont précédés d’un croisillon (symbole #) avec une flèche vers l’attribut référencé.

![](assets/25-NSIJ1AN1-3.1.svg){ .center-img }
/// caption
Figure 1. Schéma relationnel de la BDD.
///

On considère la table **enfant** suivante&nbsp;:

<div class="center-table" markdown>

| id | prenom | num_parent | annee |
|:-:|:-:|:-:|:-:|
| 2 | 'Hawa' | 33619911212 | 2012 |
| 3 | 'Adrien' | 33619861232 | 2013 |
| 6 | 'Kian' | 33619834521 | 2012 |
| 8 | 'Gabin' | 33619847852 | 2014 |
| 12 | 'Nakamura' | 33619732453 | 2009 |
| 14 | 'Maya' | 33600782153 | 2017 |
| 17 | 'Olivier' | 33619868564 | 2017 |
| 21 | 'Tess' | 33619835876 | 2016 |
| 23 | 'Rachelle' | 33600785482 | 2023 |

</div>
/// caption
Table enfant
///

<div class="sl-steps" markdown>

1. Donner le type pour l’attribut `annee` de la table **enfant**.

    //// html | div.reponse
    L’année de naissance est un nombre entier&nbsp;: type `INT`.
    ////

1. Expliquer quelle contrainte de domaine supplémentaire serait pertinente pour cet attribut `annee`.

    //// html | div.reponse
    L’association s’occupe d’enfants de 0 à 18 ans&nbsp;: l’année de naissance doit être comprise entre l’année en cours moins 18 et l’année en cours (en tout cas, ce doit être un entier positif à quatre chiffres, non postérieur à l’année actuelle).
    ////

1. Donner un exemple d’attribut de la table **enfant** qui suit une contrainte de référence.

    //// html | div.reponse
    L’attribut `num_parent`, clé étrangère qui fait référence à l’attribut `tel` de la table **parent**.
    ////

1. En expliquant ce choix, proposer une clef primaire pour la table **parent**.

    //// html | div.reponse
    L’attribut `tel`&nbsp;: un numéro de téléphone identifie un parent de manière unique, alors que plusieurs parents peuvent avoir le même nom ou le même code postal. C’est d’ailleurs l’attribut référencé par `num_parent` dans la table **enfant**.
    ////

</div>

Suite à une mauvaise saisie, le véritable téléphone d’un parent (`33619782812`) a été transformé en `33600782812`. On souhaite corriger cette anomalie avec la requête suivante, mais elle lève une erreur.

```sql
UPDATE parent SET tel = 33619782812 WHERE tel = 33600782812;
```

<div class="sl-steps" start="5" markdown>

1. Expliquer pourquoi la requête proposée lève une erreur.

    //// html | div.reponse
    La clé primaire `tel` est référencée par la clé étrangère `num_parent` de la table **enfant**. Modifier ce numéro dans **parent** laisserait les enfants de ce parent avec un `num_parent` (`33600782812`) ne correspondant plus à aucun parent&nbsp;: la contrainte de référence (intégrité référentielle) serait violée, le SGBD refuse donc la mise à jour.
    ////

1. Recopier et compléter alors cette suite de commandes qui permet de changer le numéro de téléphone du parent de nom `'Bauges'` habitant au code postal `73340` et ayant pour téléphone erroné `33600782812` au lieu de son véritable téléphone `33619782812`&nbsp;:

    ```sql
    INSERT INTO parent VALUES ('Bauges', 33619782812, 73340);
    UPDATE enfant SET num_parent = ... WHERE num_parent = ...;
    DELETE FROM parent WHERE tel = ...;
    ```

    //// html | div.reponse
    ```sql
    INSERT INTO parent VALUES ('Bauges', 33619782812, 73340);
    UPDATE enfant SET num_parent = 33619782812 WHERE num_parent = 33600782812;
    DELETE FROM parent WHERE tel = 33600782812;
    ```
    ////

1. En considérant la table `enfant` fournie, donner le résultat de cette requête `SQL`.

    ```sql
    SELECT prenom
    FROM enfant
    WHERE annee < 2014
    ORDER BY annee;
    ```

    //// html | div.reponse
    Les enfants nés avant 2014, du plus âgé au plus jeune&nbsp;:

    /// html | div.center-table

    | prenom |
    |:-:|
    | 'Nakamura' |
    | 'Hawa' |
    | 'Kian' |
    | 'Adrien' |

    ///

    (Hawa et Kian, tous deux nés en 2012, peuvent apparaître dans l’autre ordre.)
    ////

1. Proposer une requête qui renvoie les prénoms, par ordre alphabétique, des enfants inscrits pour le parent dont le numéro de téléphone est `3619861122`.

    //// html | div.reponse
    ```sql
    SELECT prenom
    FROM enfant
    WHERE num_parent = 3619861122
    ORDER BY prenom;
    ```
    ////

1. Proposer une requête qui liste les identifiants et prénoms des enfants dont le parent habite dans la ville de code postal `38520`.

    //// html | div.reponse
    ```sql
    SELECT enfant.id, enfant.prenom
    FROM enfant
    JOIN parent ON enfant.num_parent = parent.tel
    WHERE parent.codep = 38520;
    ```
    ////

</div>

### Partie B&nbsp;: graphes et algorithmique

Afin de faciliter en amont les préparations des sorties, on souhaite construire le graphe non orienté des mésententes entre les enfants de l’association. Le graphe est représenté par un dictionnaire dont les clés sont les sommets du graphe, et qui associe à chaque sommet le tableau (type `List` en Python) de ses voisins.

![](assets/25-NSIJ1AN1-3.2.svg){ .center-img }
/// caption
Figure 2. Graphe `g1`.
///

Par exemple, le graphe `g1` de la figure 2 est représenté par le dictionnaire suivant&nbsp;:

```python linenums="1"
g1 = {'Elise': ['Octavie', 'Virgile'],
      'Octavie': ['Elise', 'Pierre', 'Virgile'],
      'Pierre': ['Octavie', 'Raphael'],
      'Raphael': ['Pierre', 'Virgile'],
      'Sixtine': [],
      'Virgile': ['Elise', 'Octavie', 'Raphael']
     }
```

<div class="sl-steps" start="10" markdown>

1. Expliquer pourquoi la situation décrite ne nécessite qu’un graphe non orienté.

    //// html | div.reponse
    La mésentente est une relation symétrique&nbsp;: si A ne s’entend pas avec B, alors A et B ne peuvent pas être dans le même groupe, ce qui revient à dire que B ne s’entend pas avec A. Il n’y a donc pas de sens à donner aux arêtes.
    ////

1. Dessiner le graphe `g2` défini ci-dessous.

    ```python linenums="1"
    g2 = {'Adrien': ['Elisabeth', 'Lea'],
          'Elisabeth': ['Adrien', 'Ian', 'Luca'],
          'Ian': ['Elisabeth', 'Joseph', 'Luca'],
          'Joseph': ['Ian'],
          'Lea': ['Adrien'],
          'Luca': ['Elisabeth', 'Ian']
         }
    ```

    //// html | div.reponse
    ![](assets/25-NSIJ1AN1-3.4C.svg){ .center-img }
    ////

1. Écrire une fonction `degre`, qui prend en arguments un dictionnaire `g` représentant un graphe et une chaîne de caractères `s` représentant un sommet du graphe, et qui renvoie le degré du sommet `s` dans `g`. On rappelle que le degré d’un sommet est le nombre d’arêtes issues de ce sommet.

    //// html | div.reponse
    ```python
    def degre(g, s):
        return len(g[s])
    ```
    ////

1. Recopier et compléter les lignes 7 à 10 de la fonction `sommets_tries`, qui prend en paramètre un dictionnaire `g` représentant un graphe, et qui renvoie la liste des sommets du graphe triés dans l’ordre décroissant de leur degré.

    ```python linenums="1"
    def sommets_tries(g):
        sommets = [sommet for sommet in g]
        n = len(sommets)
        for i in range(1, n):
            sommet_courant = sommets[i]
            j = i-1
            while ... and ...:
                sommets[...] = sommets[...]
                j = j - 1
            ...
        return sommets
    ```

    //// html | div.reponse
    ```python linenums="7"
            while j >= 0 and degre(g, sommets[j]) < degre(g, sommet_courant):
                sommets[j+1] = sommets[j]
                j = j - 1
            sommets[j+1] = sommet_courant
    ```
    ////

1. Préciser le tri utilisé dans la question précédente, ainsi que son coût d’exécution en temps dans le pire des cas selon le nombre $n$ de sommets (constant, logarithmique soit en $\log_2(n)$, linéaire soit en $n$, quasi-linéaire soit en $n\log_2(n)$, quadratique soit en $n^2$, cubique soit en $n^3$, exponentiel soit en $2^n$, …). On fait l’hypothèse pour cette question que la fonction `degre` est de coût constant.

    //// html | div.reponse
    C’est un **tri par insertion**&nbsp;; dans le pire des cas (sommets rangés par degrés croissants), chaque sommet est décalé jusqu’au début&nbsp;: le coût est **quadratique**, en $n^2$.
    ////

</div>

Pour faire des groupes de personnes qui peuvent s’entendre, une méthode consiste à colorer le graphe, c’est-à-dire attribuer une couleur à chacun de ses sommets, en prenant garde qu’aucune arête ne relie deux sommets de même couleur. Ainsi les sommets d’une même couleur forment un groupe de personnes qui peuvent s’entendre. Par la suite, les couleurs sont représentées par des nombres entiers positifs, et −1 représente l’absence de couleur.

![](assets/25-NSIJ1AN1-3.3.svg){ .center-img }
/// caption
Figure 3. Graphe `g1` coloré.
///

En notant les couleurs par différents nombres précisés sous les sommets, le graphe `g1` ci-dessus est associé au dictionnaire des couleurs `dc1` suivant&nbsp;:

```python
dc1 = {'Elise': 0, 'Octavie': 1, 'Pierre': 2, 'Raphael': 3,
       'Sixtine': 4, 'Virgile': 5}
```

On peut utiliser moins de couleurs dans cet exemple.

<div class="sl-steps" start="15" markdown>

1. Recopier et colorer le graphe `g1` en n’utilisant que trois couleurs (0, 1 et 2).

    //// html | div.reponse
    Octavie, Elise et Virgile sont deux à deux voisins&nbsp;: il faut trois couleurs différentes pour eux. Pierre (voisin d’Octavie) et Raphael (voisin de Virgile et Pierre) se colorent ensuite sans difficulté, Sixtine est isolée.

    ```python
    dc = {'Elise': 0, 'Octavie': 1, 'Pierre': 0, 'Raphael': 1,
          'Sixtine': 0, 'Virgile': 2}
    ```

    ![](assets/25-NSIJ1AN1-3.3C.svg){ .center-img }
    ////

</div>

Une méthode simple pour colorer le graphe consiste à parcourir les sommets et numéroter (colorer) chaque sommet `s` par le plus petit numéro non utilisé par ses voisins.

On dispose de la fonction `plus_petite_couleur_hors_voisins`, qui prend en paramètres

* un dictionnaire `g` représentant un graphe,
* un dictionnaire de couleurs `dc` dont les clés sont des sommets de `g`,
* une chaîne de caractères `s` correspondant à un sommet de `g`,

et qui renvoie le plus petit numéro non utilisé dans `dc` par les voisins du sommet `s`.

On remarque que dans l’implémentation utilisée, les couleurs du graphe sont nécessairement numérotées entre $0$ et $n-1$ ($n$ étant le nombre de sommets).

```python linenums="1"
def couleurs_voisins(g, dc, s):
    return [dc[v] for v in g[s]]

def plus_petite_couleur_hors_voisins(g, dc, s):
    couleur = 0
    n = len(g)
    cvoisins = couleurs_voisins(g, dc, s)
    while couleur < n:
        if couleur not in cvoisins:
            return couleur
        couleur = couleur + 1
    return couleur # au cas où len(dc) = 0
```

<div class="sl-steps" start="16" markdown>

1. Recopier et compléter la procédure qui permet de colorer le graphe en modifiant le dictionnaire `dc` pour qu’il associe finalement à chaque sommet de `g` sa couleur.

    ```python linenums="1"
    def colorer_graphe(g, dc):
        # Pré-condition : les clés de dc sont les sommets
        # de g, et les valeurs de dc sont toutes à -1
        for s in dc:
            couleur = ...
            ... = couleur
    ```

    //// html | div.reponse
    ```python linenums="1"
    def colorer_graphe(g, dc):
        # Pré-condition : les clés de dc sont les sommets
        # de g, et les valeurs de dc sont toutes à -1
        for s in dc:
            couleur = plus_petite_couleur_hors_voisins(g, dc, s)
            dc[s] = couleur
    ```
    ////

</div>

On remarque que la procédure précédente colore les sommets du graphe dans l’ordre donné par les clefs du dictionnaire `dc`. L’algorithme de Welsh-Powell consiste à colorer le graphe dans l’ordre des sommets par degré décroissant.

<div class="sl-steps" start="17" markdown>

1. Recopier et compléter le code de la fonction `welsh_powell` donné ci-après. Cette fonction prend en paramètre un dictionnaire `g` correspondant à un graphe, et le colore selon l’algorithme de Welsh-Powell (c’est-à-dire qu’elle renvoie le dictionnaire des couleurs associé). On pourra s’inspirer de la fonction `colorer_graphe` donnée ci-dessus et utiliser la fonction `sommets_tries`.

    ```python linenums="1"
    def welsh_powell(g):
        # initialisation à -1 pour tous les sommets dans le dictionnaire dc
        dc = ... # possiblement plusieurs lignes
        # coloration en suivant l'approche de Welsh-Powell
        for ...
            ...
            ...
        return dc
    ```

    //// html | div.reponse
    ```python linenums="1"
    def welsh_powell(g):
        # initialisation à -1 pour tous les sommets dans le dictionnaire dc
        dc = {s: -1 for s in g}
        # coloration en suivant l'approche de Welsh-Powell
        for s in sommets_tries(g):
            couleur = plus_petite_couleur_hors_voisins(g, dc, s)
            dc[s] = couleur
        return dc
    ```
    ////

</div>
