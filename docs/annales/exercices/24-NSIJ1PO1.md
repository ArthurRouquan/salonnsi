---
hide:
  - navigation
---

[:lucide-arrow-left: Retour aux sujets](../index.md#sujets-2024){ .retour }

# Sujet 2024 Polynésie Jour 1

/// html | div.pdf-links
[:lucide-file-down: Sujet complet](../pdfs/24-NSIJ1PO1.pdf){ download="24-NSIJ1PO1.pdf" }
[:lucide-file-down: Exercice 1](../pdfs/24-NSIJ1PO1-1.pdf){ download="24-NSIJ1PO1-1.pdf" }
[:lucide-file-down: Exercice 2](../pdfs/24-NSIJ1PO1-2.pdf){ download="24-NSIJ1PO1-2.pdf" }
[:lucide-file-down: Exercice 3](../pdfs/24-NSIJ1PO1-3.pdf){ download="24-NSIJ1PO1-3.pdf" }
///


## Exercice 1 – Réseau d’un lycée

*Cet exercice porte sur les graphes et les protocoles réseau.*

*Les deux parties sont indépendantes.*

### Partie A&nbsp;: Réseau dans un lycée

Dans un lycée, le réseau contient plusieurs sous-réseaux&nbsp;: pédagogie (noté P), administration (noté AD), vie_scolaire (noté VS).

<div class="sl-steps" markdown>

1. L’adresse IP du réseau pédagogie est 110.217.50.0 et on utilise le masque de sous-réseau 255.255.255.0 (*i.e.* les trois premiers octets sont réservés au réseau).
Déterminer le nombre de machines que l’on peut brancher au maximum sur le réseau pédagogie (remarque&nbsp;: l’adresse IP 110.217.50.255 est réservée&nbsp;: c’est l’adresse de diffusion).

    //// html | div.reponse
    Le dernier octet, consacré aux machines, peut prendre 256 valeurs (de 0 à 255). On retire l’adresse du réseau (110.217.50.0) et l’adresse de diffusion (110.217.50.255)&nbsp;: on peut brancher au maximum **254** machines (interfaces des routeurs comprises).
    ////

1. Déterminer l’écriture binaire du nombre 217.

    //// html | div.reponse
    217 = 128 + 64 + 16 + 8 + 1, donc 217 s’écrit **1101&nbsp;1001** en binaire.
    ////

1. Déterminer l’écriture décimale du nombre binaire 110010.

    //// html | div.reponse
    110010~2~ = 32 + 16 + 2 = **50**.
    ////

</div>

On scinde finalement le réseau pédagogie en deux sous-réseaux pédagogie 1 (noté P1) et pédagogie 2 (noté P2) et on utilise le masque de sous-réseau 255.255.255.0 pour les deux.

Les adresses IP de ces deux sous-réseaux sont&nbsp;:

* 110.217.50.0 pour le réseau pédagogie 1&nbsp;;
* 110.217.52.0 pour le réseau pédagogie 2.

<div class="sl-steps" start="4" markdown>

1. Indiquer, en justifiant, si une machine ayant l’adresse IP 110.217.53.22 fait partie du réseau pédagogie 2 ou non.

    //// html | div.reponse
    **Non.** Avec le masque 255.255.255.0, l’adresse du réseau de cette machine s’obtient en gardant les trois premiers octets&nbsp;: 110.217.53.0. Elle est différente de 110.217.52.0, l’adresse du réseau pédagogie 2.
    ////

</div>

L’adresse IP du réseau administrateur est 110.217.54.0. Celle du réseau vie_scolaire est 110.217.56.0.

Les sous-réseaux sont connectés entre eux par trois routeurs R1, R2 et R3 de la façon suivante&nbsp;:

![](assets/24-NSIJ1PO1-1.1.svg){ .center-img }
/// caption
Figure 1. Plan du réseau.
///

Les adresses IP des routeurs dans chacun des réseaux sont données dans le tableau suivant&nbsp;:

<div class="center-table" markdown>

| Routeur | adresse dans P1 | adresse dans P2 | adresse dans AD | adresse dans VS |
|:-------:|:---------------:|:---------------:|:---------------:|:---------------:|
| R1      | 110.217.50.254  |                 | 110.217.54.254  |                 |
| R2      |                 |                 | 110.217.54.253  | 110.217.56.254  |
| R3      |                 | 110.217.52.254  |                 | 110.217.56.253  |

</div>

<div class="sl-steps" start="5" markdown>

1. Recopier et compléter la table de routage du routeur R1 suivante en indiquant les adresses IP des passerelles et des interfaces&nbsp;:

    /// html | div.center-table
    | Destination  | Passerelle     | Interface      |
    |:------------:|:--------------:|:--------------:|
    | 110.217.50.0 | on-link        | 110.217.50.254 |
    | 110.217.52.0 | 110.217.54.253 |                |
    | 110.217.54.0 |                |                |
    | 110.217.56.0 |                |                |
    ///

    Précision&nbsp;: si un réseau est directement relié à un routeur, l’adresse IP de la passerelle est remplacée par les mots «&nbsp;on-link&nbsp;».

    //// html | div.reponse
    R1 est directement relié à P1 et AD. Pour P2 et VS, il passe par R2 (110.217.54.253), qu’il atteint par son interface dans AD.

    /// html | div.center-table
    | Destination  | Passerelle     | Interface      |
    |:------------:|:--------------:|:--------------:|
    | 110.217.50.0 | on-link        | 110.217.50.254 |
    | 110.217.52.0 | 110.217.54.253 | 110.217.54.254 |
    | 110.217.54.0 | on-link        | 110.217.54.254 |
    | 110.217.56.0 | 110.217.54.253 | 110.217.54.254 |
    ///
    ////

</div>

On ajoute une liaison entre les réseaux pédagogie 1 et pédagogie 2 via un routeur R4 dont les adresses IP sont&nbsp;:

* 110.217.50.253 dans pédagogie 1&nbsp;;
* 110.217.52.253 dans pédagogie 2.

Le réseau devient alors&nbsp;:

![](assets/24-NSIJ1PO1-1.2.svg){ .center-img }
/// caption
Figure 2. Plan du réseau mis à jour.
///

On rappelle que le protocole de routage RIP minimise le nombre de routeurs traversés.

<div class="sl-steps" start="6" markdown>

1. Indiquer les modifications à apporter à la table de routage de R1, en respectant le protocole RIP sur l’ensemble du réseau du lycée.

    //// html | div.reponse
    Pour atteindre P2, R1 passait par R2 puis R3 (2 routeurs). Avec R4, il suffit de traverser R4 (1 routeur)&nbsp;: la ligne de P2 change.

    /// html | div.center-table
    | Destination  | Passerelle     | Interface      |
    |:------------:|:--------------:|:--------------:|
    | 110.217.52.0 | 110.217.50.253 | 110.217.50.254 |
    ///

    Les autres lignes ne changent pas&nbsp;: VS reste atteint par R2 (1 routeur), alors que le chemin par R4 puis R3 en traverserait 2.
    ////

1. Indiquer si l’ajout du routeur R4 entraîne des modifications dans la table de routage du routeur R2, toujours en respectant le protocole RIP. Justifier la réponse.

    //// html | div.reponse
    **Non.** R2 est directement relié à AD et VS. Il atteint P1 par R1 et P2 par R3, en ne traversant qu’un seul autre routeur. Les nouveaux chemins passant par R4 (R1 puis R4 pour P2, ou R3 puis R4 pour P1) traversent deux routeurs&nbsp;: ils ne sont pas meilleurs, donc la table de R2 reste la même.
    ////

</div>

### Partie B&nbsp;: Réseaux et graphes

Dans un réseau dont la structure est connue, on veut pouvoir déterminer si deux routeurs peuvent communiquer entre eux, c’est-à-dire s’il existe entre eux une route constituée de routeurs reliés par des sous-réseaux. On représente ce réseau de routeurs par un graphe G dont les routeurs sont les sommets et les sous-réseaux reliant les routeurs sont les arêtes.

On propose la fonction de recherche d’un chemin entre deux sommets R1 et R2 suivante&nbsp;:

```python linenums="1"
def recherche(R1,R2):
    if R1 == R2 :
        return True
    for S in adjacents(R1,G) :
         if recherche(S,R2) :
             return True
    return False
```

où `adjacents(R1,G)` renvoie la liste des sommets adjacents à `R1` dans le graphe `G`, classés dans l’ordre alphabétique de leur nom.

<div class="sl-steps" start="8" markdown>

1. Indiquer ce qui se passera si on utilise cette fonction de recherche entre deux sommets non reliés par un chemin dans le graphe.

    //// html | div.reponse
    La fonction ne garde pas trace des sommets déjà visités. Le graphe n’étant pas orienté, dès que `R1` a un voisin `S`, l’appel `recherche(S, R2)` rappelle `recherche(R1, R2)` (car `R1` est voisin de `S`), et ainsi de suite&nbsp;: les appels récursifs ne s’arrêtent jamais. En pratique, Python s’arrête avec une erreur `RecursionError` (dépassement de la profondeur maximale de récursion) au lieu de renvoyer `False`.

    (Seul le cas où `R1` n’a aucun voisin renvoie directement `False`. Le même problème peut d’ailleurs se produire même s’il existe un chemin, si l’exploration part d’abord dans une mauvaise direction.)
    ////

1. Proposer une solution pour résoudre ce problème.

    //// html | div.reponse
    On mémorise les sommets déjà visités et on ne relance pas la recherche depuis un sommet déjà visité&nbsp;:

    ```python linenums="1"
    def recherche(R1, R2, visites=None):
        if visites is None:
            visites = []
        if R1 == R2:
            return True
        visites.append(R1)
        for S in adjacents(R1, G):
            if S not in visites:
                if recherche(S, R2, visites):
                    return True
        return False
    ```

    Chaque sommet est exploré au plus une fois&nbsp;: la fonction termine toujours.
    ////

</div>


## Exercice 2 – Scores au rugby

*Cet exercice porte sur la récursivité.*

Au rugby, une équipe peut marquer, pour simplifier&nbsp;:

* soit 3 points (pénalité)&nbsp;;
* soit 5 points (essai non transformé)&nbsp;;
* soit 7 points (essai transformé).

### Partie A

On souhaite savoir s’il est possible d’obtenir un score donné avec uniquement des pénalités, c’est-à-dire avec une succession de «&nbsp;coups&nbsp;» à 3 points.

<div class="sl-steps" markdown>

1. Écrire une fonction `possible_avec_penalites_seules` qui prend en paramètre un score et qui renvoie `True` si le score passé en paramètre peut être marqué uniquement avec des pénalités.

    Exemple&nbsp;:

    ```pycon
    >>> possible_avec_penalites_seules(15)
    True
    >>> possible_avec_penalites_seules(10)
    False
    ```

    //// html | div.reponse
    Le score doit être un multiple de 3&nbsp;:

    ```python linenums="1"
    def possible_avec_penalites_seules(score):
        return score % 3 == 0
    ```

    ou, dans l’esprit récursif de l’exercice&nbsp;:

    ```python linenums="1"
    def possible_avec_penalites_seules(score):
        if score == 0:
            return True
        if score < 0:
            return False
        return possible_avec_penalites_seules(score - 3)
    ```
    ////

1. Recopier et compléter le tableau suivant qui précise, pour les scores de 0 à 10, les évolutions du score menant à un total donné et le nombre de façons différentes d’obtenir ce total. Par exemple, pour obtenir un score de 8, en partant de 0, il y a 2 possibilités&nbsp;:
    * soit l’équipe marque un essai non transformé, atteignant 5 points, puis une pénalité, atteignant 8 points&nbsp;;
    * soit l’équipe marque une pénalité, atteignant 3 points, puis un essai non transformé, atteignant 8 points.

    /// html | div.center-table
    | score | liste des solutions      | nombre de solutions |
    |:-----:|:------------------------:|:-------------------:|
    | 0     | [0]                      | 1                   |
    | 1     | []                       | 0                   |
    | 2     |                          |                     |
    | 3     |                          |                     |
    | 4     |                          |                     |
    | 5     |                          |                     |
    | 6     |                          |                     |
    | 7     |                          |                     |
    | 8     | [0, 5, 8], [0, 3, 8]     | 2                   |
    | 9     |                          | 1                   |
    | 10    | [0, 3, 10]               | 3                   |
    ///

    //// html | div.reponse
    /// html | div.center-table
    | score | liste des solutions                  | nombre de solutions |
    |:-----:|:------------------------------------:|:-------------------:|
    | 0     | [0]                                  | 1                   |
    | 1     | []                                   | 0                   |
    | 2     | []                                   | 0                   |
    | 3     | [0, 3]                               | 1                   |
    | 4     | []                                   | 0                   |
    | 5     | [0, 5]                               | 1                   |
    | 6     | [0, 3, 6]                            | 1                   |
    | 7     | [0, 7]                               | 1                   |
    | 8     | [0, 5, 8], [0, 3, 8]                 | 2                   |
    | 9     | [0, 3, 6, 9]                         | 1                   |
    | 10    | [0, 7, 10], [0, 5, 10], [0, 3, 10]   | 3                   |
    ///
    ////

</div>

En notant $f(n)$ le nombre de possibilités d’obtenir le score $n$, on admet que pour $n > 6$ on a la relation suivante&nbsp;:

$$
f(n) = f(n - 3) + f(n - 5) + f(n - 7)
$$

<div class="sl-steps" start="3" markdown>

1. Vérifier cette relation pour $n = 10$ à l’aide du tableau établi à la question 2.

    //// html | div.reponse
    $f(7) + f(5) + f(3) = 1 + 1 + 1 = 3 = f(10)$.

    Le dernier coup est une pénalité (on venait de 7), un essai non transformé (on venait de 5) ou un essai transformé (on venait de 3).
    ////

</div>

On veut écrire une fonction récursive `nb_solutions`, qui prend en paramètre un entier positif quelconque correspondant à un score, et qui renvoie le nombre de façons d’obtenir ce score donné.

<div class="sl-steps" start="4" markdown>

1. Déterminer tous les cas de base, pour chaque entier `n` de 0 à 6, de cette fonction récursive.

    //// html | div.reponse
    D’après le tableau&nbsp;: $f(0) = 1$, $f(1) = 0$, $f(2) = 0$, $f(3) = 1$, $f(4) = 0$, $f(5) = 1$ et $f(6) = 1$.
    ////

1. Écrire la fonction récursive `nb_solutions`, qui prend en paramètre un entier positif quelconque correspondant à un score, et qui renvoie le nombre de possibilités d’obtenir ce score donné.

    //// html | div.reponse
    ```python linenums="1"
    def nb_solutions(score):
        if score <= 6:
            return [1, 0, 0, 1, 0, 1, 1][score]
        return nb_solutions(score - 3) + nb_solutions(score - 5) + nb_solutions(score - 7)
    ```
    ////

1. Lors de l’appel de `nb_solutions(score)`, on se rend compte que le nombre d’appels récursifs augmente très rapidement lorsque `score` augmente. Nommer une méthode algorithmique optimisant le nombre d’appels récursifs.

    //// html | div.reponse
    La **mémoïsation** (programmation dynamique)&nbsp;: on stocke dans un dictionnaire (ou un tableau) les valeurs de `nb_solutions` déjà calculées pour ne pas les recalculer.
    ////

</div>

On veut écrire une fonction récursive `solutions_possibles`, qui prend en paramètre un entier positif quelconque correspondant à un score, et qui renvoie la liste composée de toutes les listes représentant les possibilités d’obtenir ce score. Par exemple&nbsp;:

```pycon
>>> solutions_possibles(8)
[[0, 5, 8], [0, 3, 8]]
```

<div class="sl-steps" start="7" markdown>

1. Déterminer quelles lignes du tableau permettent de construire rapidement la liste renvoyée par l’appel `solutions_possibles(11)`.

    //// html | div.reponse
    Les lignes des scores **8** (11 − 3), **6** (11 − 5) et **4** (11 − 7)&nbsp;: on ajoute 11 à la fin de chacune de leurs solutions. On obtient `[[0, 5, 8, 11], [0, 3, 8, 11], [0, 3, 6, 11]]` (le score 4 n’a aucune solution).
    ////

1. Recopier et compléter la fonction `solutions_possibles` suivante, qui prend en paramètre un score et qui renvoie la liste des possibilités d’obtenir ce score&nbsp;:

    ```python linenums="1"
    def solutions_possibles(score):
        if score < 0:
            resultat = []
        elif score == 0:
            resultat = ...
        else:
            resultat = []
            for coup in [..., 5, ...]:
                liste = solutions_possibles(score - coup)
                for solution in liste:
                    solution.append(...)
                resultat.append(...)
        return resultat
    ```

    //// html | div.reponse
    ```python linenums="1"
    def solutions_possibles(score):
        if score < 0:
            resultat = []
        elif score == 0:
            resultat = [[0]]
        else:
            resultat = []
            for coup in [3, 5, 7]:
                liste = solutions_possibles(score - coup)
                for solution in liste:
                    solution.append(score)
                    resultat.append(solution)
        return resultat
    ```

    Remarque&nbsp;: dans l’énoncé, `resultat.append(...)` est placé hors de la boucle `for solution`. À cet endroit, `resultat.append(liste)` ajouterait une liste de listes, ce qui donnerait un niveau d’imbrication de trop. Il faut soit ajouter chaque solution dans la boucle (comme ci-dessus), soit écrire `resultat = resultat + liste` (ou `resultat.extend(liste)`) à la place de cette ligne.
    ////

</div>


## Exercice 3 – Tour de France

*Cet exercice porte sur la programmation Python (dictionnaire), les bases de données relationnelles et les requêtes SQL.*

Le Tour de France est une course cycliste qui se déroule chaque année. Chaque jour, les coureurs s’affrontent pour remporter l’étape du jour, ce qui détermine un classement d’étape. Le coureur avec le temps cumulé le plus bas sur l’ensemble des étapes mène le classement général. Chaque participant est repéré par un dossard et appartient à une équipe. En 2023, 22 équipes de 8 coureurs, soit 176 cyclistes ont pris le départ du tour.

### Partie A

Dans cette partie, nous allons utiliser trois dictionnaires.

Le premier, appelé `participants`, a pour clés les noms complets des coureurs et pour valeurs les numéros de dossard correspondants.

Le deuxième, appelé `temps_etapes`, utilise les numéros de dossard comme clés et contient une liste des temps d’arrivée de chaque étape en seconde.

Le troisième, appelé `classement_general`, utilise également les numéros de dossard comme clés et indique le classement général mis à jour à la fin de chaque nouvelle étape.

Par exemple, à la fin de la quatrième étape, voilà les trois premiers éléments de ces dictionnaires&nbsp;:

```python
participants = {"VINGEGAARD Jonas": 1, "BENOOT Tiesj": 2, "KELDERMAN Wilco": 3, ...}

temps_etapes = {1: [15781, 17199, 16995, 15928], 2: [15960, 17199, 16995, 15928], ...}

classement_general = {1: 6, 2: 30, 3: 13, ...}
```

<div class="sl-steps" markdown>

1. En utilisant ces dictionnaires, écrire une instruction permettant d’obtenir&nbsp;:
    * le numéro de dossard de PHILIPSEN Jasper&nbsp;;
    * le classement général de PHILIPSEN Jasper&nbsp;;
    * le temps, en seconde, mis par le cycliste PINOT Thibaut pour courir la quatrième étape.

    //// html | div.reponse
    ```python
    participants["PHILIPSEN Jasper"]
    classement_general[participants["PHILIPSEN Jasper"]]
    temps_etapes[participants["PINOT Thibaut"]][3]
    ```

    (La quatrième étape est à l’indice 3 de la liste.)
    ////

1. Écrire une fonction `calcul_temps_total` qui a pour paramètre le numéro d’un dossard `d` et qui renvoie le temps total en seconde mis par ce coureur depuis le départ du tour de France.

    //// html | div.reponse
    ```python linenums="1"
    def calcul_temps_total(d):
        total = 0
        for t in temps_etapes[d]:
            total = total + t
        return total
    ```

    (ou simplement `return sum(temps_etapes[d])`)
    ////

1. Le dictionnaire `temps_etapes` étant remis à jour après la fin d’une étape, recopier et compléter les lignes 8, 9 et 14 du programme suivant afin que le dictionnaire `classement_general` soit aussi mis à jour.

    ```python linenums="1"
    classement = []

    for numero_dossard in temps_etapes:
        element = (numero_dossard, calcul_temps_total(numero_dossard))
        classement.append(element)
        pos = len(classement) - 2

        while pos >= 0 and element[...] < classement[pos][...]:
            classement[pos + 1] = ...
            pos = pos - 1
            classement[pos + 1] = element

    for i in range(len(classement)):
        classement_general[...] = i + 1
    ```

    //// html | div.reponse
    C’est un tri par insertion sur le temps total (indice 1 des tuples)&nbsp;: on décale vers la droite les coureurs plus lents que le nouvel élément.

    ```python linenums="8"
        while pos >= 0 and element[1] < classement[pos][1]:
            classement[pos + 1] = classement[pos]
    ```

    ```python linenums="14"
        classement_general[classement[i][0]] = i + 1
    ```

    Le coureur placé à l’indice `i` de `classement` (dossard `classement[i][0]`) est classé `i + 1`^e^.
    ////

</div>

On suppose qu’on dispose d’un tableau `tableau_temps` composé de tuples contenant le numéro du dossard, le nom, et le temps total en seconde de chaque coureur, trié par ordre croissant de temps. On donne ci-dessous un aperçu du début du tableau&nbsp;:

```python
tableau_temps = [(1, "VINGEGAARD Jonas", 65903),
                 (3, "KELDERMAN Wilco", 65987),
                 (2, "BENOOT Tiesj", 66082),
                 ...]
```

On souhaite créer une variable Python `tableau_final` de type liste de listes&nbsp;:

```python
[[1, "VINGEGAARD Jonas", 65903],
 [3, "KELDERMAN Wilco", 84],
 [2, "BENOOT Tiesj", 179]]
...
```

Pour le premier, la troisième valeur de la première liste est le temps total mis par le vainqueur. Pour les autres coureurs, la troisième valeur des autres listes est l’écart de temps mis avec le premier.

Par exemple&nbsp;: 84 = 65987 - 65903 et 179 = 66082 - 65903.

<div class="sl-steps" start="4" markdown>

1. Recopier et compléter le programme pour qu’il en soit ainsi&nbsp;:

    ```python linenums="5"
    tableau_final = []
    difference_temps = 0
    premier = True
    for ligne in tableau_temps:
        coureur = [ligne[0]]
        coureur.append(ligne[1])
        if premier:
            temps_premier = ligne[2]
            coureur.append(temps_premier)
            premier = False
        else:
            difference_temps = ligne[2] - ...
            coureur.append(...)
        tableau_final.append(...)
    ```

    //// html | div.reponse
    ```python linenums="16"
            difference_temps = ligne[2] - temps_premier
            coureur.append(difference_temps)
        tableau_final.append(coureur)
    ```
    ////

</div>

### Partie B

Dans cet exercice, on pourra utiliser les mots clés suivants du langage SQL&nbsp;: `SELECT`, `FROM`, `WHERE`, `JOIN`, `ON`, `INSERT INTO`, `VALUES`, `MIN`, `MAX`, `OR`, `AND` et `ORDER BY`.

Si `propriete` est un des attributs d’une relation, les fonctions d’agrégation `MIN(propriete)`, `MAX(propriete)`, `SUM(propriete)` renvoient, respectivement, la plus petite, la plus grande valeur et la somme des valeurs des attributs sélectionnés.

On considère la base de données du tour de France 2023 dont le schéma relationnel est donné ci-dessous&nbsp;:

![](assets/24-NSIJ1PO1-3.1.svg){ .center-img }
/// caption
Figure 1. Schéma relationnel
///

Dans ce schéma, les clés primaires sont soulignées et les clés étrangères sont précédées du symbole #.

<div class="sl-steps" start="5" markdown>

1. Expliquer pourquoi, dans la relation `Temps`, il est nécessaire de prendre le couple (`numDossard`, `numEtape`) comme clé primaire.

    //// html | div.reponse
    Une clé primaire doit être unique pour chaque enregistrement. Or un même coureur a un temps pour chaque étape (`numDossard` se répète), et une même étape a un temps pour chaque coureur (`numEtape` se répète). Seul le couple (coureur, étape) identifie de façon unique un temps réalisé.
    ////

1. Expliquer ce que renvoie la requête SQL suivante&nbsp;:

    ```sql
    SELECT nomCoureur
    FROM Coureurs
    WHERE Equipe = 'Cofidis';
    ```

    //// html | div.reponse
    Elle renvoie les noms de tous les coureurs de l’équipe Cofidis.
    ////

1. Écrire une requête SQL permettant d’obtenir les dates de toutes les étapes de type `'contre-la-montre'` du tour de France 2023.

    //// html | div.reponse
    ```sql
    SELECT Date
    FROM Etapes
    WHERE Type = 'contre-la-montre';
    ```
    ////

1. Écrire une requête SQL permettant d’obtenir le nom du directeur sportif du coureur BARDET Romain.

    //// html | div.reponse
    ```sql
    SELECT Equipes.directeurSportif
    FROM Equipes
    JOIN Coureurs ON Coureurs.Equipe = Equipes.nomEquipe
    WHERE Coureurs.nomCoureur = 'BARDET Romain';
    ```
    ////

1. À la fin de la cinquième étape, on veut actualiser la table `Temps` avec les données du jour. Expliquer pourquoi la suite des deux requêtes SQL ci-dessous provoque une erreur.

    ```sql
    INSERT INTO Temps VALUES (1, 5, 14267);
    INSERT INTO Etapes VALUES(5, 'Montagne', 'Pau', 'Laruns', 05/07/2023);
    ```

    //// html | div.reponse
    `numEtape` est une clé étrangère de `Temps` qui référence `Etapes.numEtape`. Lors de la première requête, l’étape 5 n’existe pas encore dans la table `Etapes` (elle n’est insérée que par la seconde requête). L’insertion dans `Temps` viole donc la contrainte de référence et provoque une erreur.
    ////

1. Expliquer quelle modification est à effectuer pour apporter une solution au problème constaté à la question précédente.

    //// html | div.reponse
    Il faut **inverser l’ordre** des deux requêtes&nbsp;: d’abord insérer l’étape 5 dans `Etapes`, puis le temps du coureur dans `Temps`.

    Il faudrait aussi écrire la date sous forme de chaîne, par exemple `'2023-07-05'`&nbsp;: sans guillemets, `05/07/2023` serait interprété comme une division.
    ////

1. Écrire une requête SQL donnant le temps total en course mis par BARDET Romain depuis le départ du tour de France 2023.

    //// html | div.reponse
    ```sql
    SELECT SUM(Temps.tempsRéalisé)
    FROM Temps
    JOIN Coureurs ON Temps.numDossard = Coureurs.numDossard
    WHERE Coureurs.nomCoureur = 'BARDET Romain';
    ```
    ////

</div>
