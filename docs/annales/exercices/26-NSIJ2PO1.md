---
hide:
  - navigation
---

[:lucide-arrow-left: Retour aux sujets](../index.md#sujets-2026){ .retour }

# Sujet 2026 Polynésie Jour 2

/// html | div.pdf-links
[:lucide-file-down: Sujet complet](../pdfs/26-NSIJ2PO1.pdf){ download="26-NSIJ2PO1.pdf" }
[:lucide-file-down: Exercice 1](../pdfs/26-NSIJ2PO1-1.pdf){ download="26-NSIJ2PO1-1.pdf" }
[:lucide-file-down: Exercice 2](../pdfs/26-NSIJ2PO1-2.pdf){ download="26-NSIJ2PO1-2.pdf" }
[:lucide-file-down: Exercice 3](../pdfs/26-NSIJ2PO1-3.pdf){ download="26-NSIJ2PO1-3.pdf" }
///


## Exercice 1 – Qualité de l’air

*Cet exercice porte sur les bases de données relationnelles et le langage SQL.*

Les mots clés du langage SQL suivants pourront être utilisés dans les requêtes&nbsp;: `#!sql SELECT FROM`, `#!sql WHERE`, `#!sql JOIN ON`, `#!sql INSERT INTO VALUES`, `#!sql UPDATE SET`, `#!sql COUNT`, `#!sql AND`, `#!sql OR`, `#!sql DISTINCT`.

Pour rappel&nbsp;: le mot clé `#!sql DISTINCT` est utilisé pour supprimer les doublons des résultats d’une requête, en ne retournant que des lignes uniques.

On s’intéresse dans cet exercice à la mise à disposition de données «&nbsp;temps réel&nbsp;» de qualité de l’air.

Le Bureau de la Qualité de l’Air (BQA) au sein du Ministère de la Transition Écologique et Solidaire (MTES) a mandaté le Laboratoire Central de Surveillance de la Qualité de l’Air (LCSQA) pour organiser la mise à disposition du public au niveau national des données «&nbsp;temps réel&nbsp;» des mesures des concentrations de polluants atmosphériques.

Les données d’observation sont issues de la surveillance réglementaire de la qualité de l’air. Elles décrivent les concentrations moyennes horaires des polluants réglementés surveillés par des appareils de mesure automatiques installés sur des stations fixes.

Les stations de mesure de la qualité de l’air sont gérées par les Associations Agréées de Surveillance de la Qualité de l’Air (AASQA). Les AASQA sont donc producteurs et responsables de ces données. On compte 18 AASQA, correspondant aux régions métropolitaines et aux départements et régions d’outre-mer.

Les données disponibles permettent de documenter les concentrations de polluants atmosphériques (ozone O3, monoxyde d’azote NO et dioxyde d’azote NO2, dioxyde de soufre SO2, particules de diamètre inférieur à 10&nbsp;µm PM10, particules de diamètre inférieur à 2,5&nbsp;µm PM2.5, monoxyde de carbone CO, etc.).

Les stations dont sont issues les observations ne disposent pas toutes de mesures pour l’ensemble de ces polluants, certaines ne mesurent qu’un seul polluant de la liste, d’autres en mesurent plusieurs.

Pour cet exercice, le modèle relationnel suivant a été retenu&nbsp;:

> AASQA (<u>Id</u>&nbsp;: CHAR(7), Nom&nbsp;: VARCHAR(50), FuseauHoraire&nbsp;: VARCHAR(50), Siteweb&nbsp;: VARCHAR(50))
>
> Station (<u>Id</u>&nbsp;: CHAR(7), Nom&nbsp;: VARCHAR(50), Latitude&nbsp;: DECIMAL(10,6), Longitude&nbsp;: DECIMAL(10,6), Altitude&nbsp;: INT, TypeImplantation&nbsp;: VARCHAR(50), AASQAId&nbsp;: CHAR(7))
>
> Mesure (<u>StationId</u>&nbsp;: CHAR(7), <u>DateDebut</u>&nbsp;: DATETIME, <u>DateFin</u>&nbsp;: DATETIME, <u>Polluant</u>&nbsp;: VARCHAR(50), TypeInfluence&nbsp;: VARCHAR(50), Valeur&nbsp;: DECIMAL(10,1))

Les clés primaires sont soulignées. Les éventuelles clés étrangères ne sont volontairement pas identifiées.

Une AASQA gère zéro, une ou plusieurs stations et une station est gérée par une et une seule AASQA. De la même façon, une station réalise zéro, une ou plusieurs mesures et une mesure est réalisée par une et une seule station.

Quelques occurrences de chaque table ou relation sont données ci-dessous.

<div class="center-table" markdown>
| Id | Nom | FuseauHoraire | Siteweb |
|:---:|:---:|:---:|:---:|
| FR072A | AIR BREIZH | UTC | http://www.airbreizh.asso.fr |
| FR004A | AIRPARIF | UTC | http://www.airparif.asso.fr |
| FR061A | LIG’AIR | UTC | https://www.ligair.fr |
| FR065A | QUALITAIR CORSE | UTC | http://www.qualitaircorse.org |
| FR064A | GWAD’AIR | UTC-4 | http://www.gwadair.fr |
| FR077A | HAWA MAYOTTE | UTC+3 | http://www.hawa-mayotte.fr |
| FR069A | ATMO NORMANDIE | UTC | http://www.atmonormandie.fr/ |
| FR068A | ATMO OCCITANIE | UTC | http://atmo-occitanie.org/ |
| FR071A | ATMO AUVERGNE-RHONE-ALPES | UTC | http://www.atmo-auvergnerhonealpes.fr/ |
| FR076A | ATMO BOURGOGNE-FRANCHE-COMTE | UTC | https://atmo-bfc.org/ |
| FR074A | ATMO HAUTS DE FRANCE | UTC | http://www.atmo-hdf.fr |
</div>
/// caption
Relation `AASQA`
///

<div class="center-table" markdown>
| Id | Nom | Latitude | Longitude | Altitude | TypeImplantation | AASQAId |
|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| FR37040 | ABYMES RN1 | 16.254086 | -61.53713 | 13 | Périurbaine | FR064A |
| FR05083 | Gonfreville l Orcher | 49.50273 | 0.232486 | 80 | Urbaine | FR069A |
| FR33203 | Annecy Rocade | 45.9097 | 6.11825 | 452 | Urbaine | FR071A |
| FR07056 | Pays du Mezenc | 44.98377 | 4.226006 | 1191 | Rurale régionale | FR071A |
| FR04143 | Paris Centre | 48.859 | 2.351 | 37 | Urbaine | FR004A |
</div>
/// caption
Relation `Station`
///

<div class="center-table" markdown>
| StationId | DateDebut | DateFin | Polluant | TypeInfluence | Valeur |
|:---:|:---:|:---:|:---:|:---:|:---:|
| FR05083 | 15/04/2022 00:00 | 15/04/2022 01:00 | SO2 | Industrielle | 3.3 |
| FR05083 | 15/04/2022 01:00 | 15/04/2022 02:00 | SO2 | Industrielle | 3.3 |
| FR33203 | 15/04/2022 07:00 | 15/04/2022 08:00 | PM10 | Trafic | 66.5 |
| FR33203 | 15/04/2022 08:00 | 15/04/2022 09:00 | PM10 | Trafic | 45 |
| FR07056 | 15/04/2022 13:00 | 15/04/2022 14:00 | O3 | Fond | 101.2 |
| FR07056 | 15/04/2022 14:00 | 15/04/2022 15:00 | O3 | Fond | 102.7 |
</div>
/// caption
Relation `Mesure` (la colonne Valeur est donnée en µg/m³)
///

### Partie A&nbsp;: modèle relationnel

<div class="sl-steps" markdown>

1. Expliquer le rôle de la clé primaire dans une relation.

    //// html | div.reponse
    La clé primaire permet d’identifier de manière unique chaque enregistrement (ligne) de la relation&nbsp;: deux enregistrements ne peuvent pas avoir la même valeur de clé primaire. Le SGBD refuse toute insertion qui créerait un doublon.
    ////

2. Donner les quatre attributs formant la clé primaire pour la relation `Mesure`.

    //// html | div.reponse
    `StationId`, `DateDebut`, `DateFin` et `Polluant`.
    ////

3. Expliquer le rôle d’une clé étrangère.

    //// html | div.reponse
    Une clé étrangère est un attribut d’une relation qui fait référence à la clé primaire d’une autre relation. Elle crée le lien entre les deux tables et garantit l’intégrité référentielle&nbsp;: on ne peut y mettre qu’une valeur qui existe dans la table référencée.
    ////

4. Donner un exemple de clé étrangère dans le modèle relationnel ci-dessus.

    //// html | div.reponse
    `AASQAId` dans la relation `Station`, qui référence `Id` de la relation `AASQA` (ou `StationId` dans `Mesure`, qui référence `Id` de `Station`).
    ////

</div>

### Partie B&nbsp;: alimentation de la base de données

Chaque jour des mesures sont réalisées. Il faut ajouter ces mesures à la base de données.

<div class="sl-steps" start="5" markdown>

5. Écrire une requête SQL permettant de rajouter à la table `Mesure` la mesure de valeur 34, du polluant PM10 (type d’influence `"Trafic"`), le 20/06/2022 de 10h à 11h pour la station `"Annecy Rocade"`.

    //// html | div.reponse
    La station Annecy Rocade a pour identifiant FR33203&nbsp;:

    ```sql
    INSERT INTO Mesure
    VALUES ('FR33203', '20/06/2022 10:00', '20/06/2022 11:00', 'PM10', 'Trafic', 34);
    ```
    ////

6. L’attribut `StationId` dans la table `Mesure` est une clé étrangère faisant référence à l’identifiant d’une station. Lors de l’ajout à la table `Mesure` de la mesure de valeur 13.5, du polluant O3 (type d’influence `"Fond"`), le 20/06/2022 de 00h à 01h pour la station d’identifiant `"FR41017"`, l’exécution échoue et l’exception suivante est levée&nbsp;:

    ```text
    IntegrityError: FOREIGN KEY constraint failed
    ```

    Expliquer cette erreur.

    //// html | div.reponse
    Aucune station d’identifiant FR41017 n’existe dans la table `Station`. La valeur de la clé étrangère `StationId` ne correspond à aucune clé primaire de `Station`&nbsp;: la contrainte d’intégrité référentielle est violée et le SGBD refuse l’insertion. Il faut d’abord ajouter cette station.
    ////

</div>

### Partie C&nbsp;: exploitation de la base de données

<div class="sl-steps" start="7" markdown>

7. Écrire une requête SQL permettant d’afficher le nom et le site web des AASQA.

    //// html | div.reponse
    ```sql
    SELECT Nom, Siteweb FROM AASQA;
    ```
    ////

8. Écrire une requête SQL permettant d’afficher le nombre total de stations.

    //// html | div.reponse
    ```sql
    SELECT COUNT(Id) FROM Station;
    ```
    ////

9. Expliquer à quoi sert la requête suivante&nbsp;:

    ```sql
    SELECT Station.Nom, Station.TypeImplantation
    FROM AASQA JOIN Station ON AASQA.Id = Station.AASQAId
    WHERE AASQA.Nom = "ATMO AUVERGNE-RHONE-ALPES";
    ```

    //// html | div.reponse
    Elle affiche le nom et le type d’implantation des stations gérées par l’AASQA ATMO AUVERGNE-RHONE-ALPES. Sur les extraits&nbsp;: Annecy Rocade (Urbaine) et Pays du Mezenc (Rurale régionale).
    ////

</div>

Pour les questions suivantes, on considère l’AASQA `"Air Pays de la Loire"` et la station `"Mazagran"` (qui sont connues dans la base de données).

<div class="sl-steps" start="10" markdown>

10. Écrire une requête SQL permettant d’afficher la date de début, la date de fin et la valeur du polluant PM10 pour la station `"Mazagran"`.

    //// html | div.reponse
    ```sql
    SELECT Mesure.DateDebut, Mesure.DateFin, Mesure.Valeur
    FROM Mesure JOIN Station ON Station.Id = Mesure.StationId
    WHERE Station.Nom = 'Mazagran' AND Mesure.Polluant = 'PM10';
    ```
    ////

11. Écrire une requête SQL permettant d’afficher la liste sans doublon des polluants de la station `"Mazagran"`.

    //// html | div.reponse
    ```sql
    SELECT DISTINCT Mesure.Polluant
    FROM Mesure JOIN Station ON Station.Id = Mesure.StationId
    WHERE Station.Nom = 'Mazagran';
    ```
    ////

12. Écrire une requête SQL permettant d’afficher le nom des stations gérées par `"Air Pays de la Loire"` et pour ces stations la valeur, la date de début et la date de fin des mesures du polluant NO2.

    //// html | div.reponse
    ```sql
    SELECT Station.Nom, Mesure.Valeur, Mesure.DateDebut, Mesure.DateFin
    FROM AASQA
    JOIN Station ON AASQA.Id = Station.AASQAId
    JOIN Mesure ON Station.Id = Mesure.StationId
    WHERE AASQA.Nom = 'Air Pays de la Loire' AND Mesure.Polluant = 'NO2';
    ```
    ////

</div>

## Exercice 2 – Taquin 2×2 et recherche de motif

*Cet exercice porte sur la programmation Python, les structures de données, les graphes et la recherche de motif dans un texte.*

Cet exercice comporte 2 parties qui peuvent être traitées indépendamment.

Le jeu du taquin consiste à déplacer des tuiles adjacentes à la case vide jusqu’à arriver à mettre tous les nombres dans l’ordre. Voici un exemple de positions pour un jeu du taquin de dimension 3 × 3 soit 9 cases.

![](assets/26-NSIJ2PO1-2.1.svg){ .center-img }
/// caption
Figure 1. Exemple de jeu du taquin sur 9 cases.
///

### Partie A

Dans un premier temps, on s’intéresse au jeu du taquin sur 4 cases. Voici une figure qui représente les 12 positions que l’on peut atteindre à partir de la position finale (entourée) en déplaçant les tuiles. Deux positions sont reliées si on peut passer de l’une à l’autre en un seul coup, c’est-à-dire en déplaçant une tuile.

![](assets/26-NSIJ2PO1-2.2.svg){ .center-img }
/// caption
Figure 2. Positions accessibles depuis la position finale du jeu du taquin sur 4 cases.
///

<div class="sl-steps" markdown>

1. Représenter une position des 3 tuiles qui n’est pas accessible depuis la position finale.

    //// html | div.reponse
    Il y a $4! = 24$ positions possibles et seulement 12 sont accessibles. Par exemple, la position où l’on a échangé les tuiles 2 et 3 n’apparaît pas sur la figure&nbsp;:

    ![](assets/26-NSIJ2PO1-2.1C.svg){ .center-img }

    Déplacer une tuile fait toujours tourner les trois tuiles dans le même ordre circulaire (1, 3, 2 en lisant dans le sens des aiguilles d’une montre)&nbsp;: on ne peut jamais échanger deux tuiles.
    ////

2. Nommer, en justifiant, la structure de données la plus adaptée pour modéliser, dans ce jeu, les passages d’une position à une autre.

    //// html | div.reponse
    Un **graphe**&nbsp;: les sommets sont les positions et une arête relie deux positions si l’on passe de l’une à l’autre en un coup. Le graphe est non orienté, car chaque coup peut être annulé en redéplaçant la même tuile. La figure 2 est d’ailleurs un graphe (un cycle de 12 sommets).
    ////

</div>

On s’intéresse maintenant au jeu du taquin sur 9 cases.

On représente, en Python, une position de taquin par une liste qui contient les nombres présents de gauche à droite puis de haut en bas. La case vide est représentée par le nombre 0. Par exemple, les positions de jeu du taquin de dimension 3 × 3 de la figure 1 sont représentées respectivement par&nbsp;:

`#!py [3, 1, 2, 7, 5, 0, 4, 6, 8]` et `#!py [0, 1, 2, 3, 4, 5, 6, 7, 8]`.

<div class="sl-steps" start="3" markdown>

3. Étant donnée une liste `pos` représentant une position du taquin, donner une instruction, basée sur l’instruction `assert`, qui permet d’interrompre le programme si la taille de la liste `pos` n’est pas correcte (c’est-à-dire différente de 9).

    //// html | div.reponse
    ```python
    assert len(pos) == 9, "la position doit contenir 9 cases"
    ```
    ////

4. Recopier et compléter la fonction `est_finale` qui prend en paramètre une position représentée par une liste `pos` et qui renvoie un booléen valant `#!py True` si la position correspond à la position finale et `#!py False` sinon.

    ```python linenums="1"
    def est_finale(pos):
        for i in range(len(pos)):
            if ...:
                return ...
        return ...
    ```

    //// html | div.reponse
    Dans la position finale, chaque case d’indice `i` contient le nombre `i`&nbsp;:

    ```python linenums="1"
    def est_finale(pos):
        for i in range(len(pos)):
            if pos[i] != i:
                return False
        return True
    ```
    ////

5. Compléter, en utilisant autant de lignes que nécessaire, la fonction `case_vide` qui prend en paramètre une liste d’entiers `pos` et qui renvoie l’indice de 0. Si la liste `pos` ne contient pas 0, ou contient plusieurs 0, `case_vide(pos)` renvoie -1.

    ```python linenums="1"
    def case_vide(pos):
        res = ...
        for i in range(9):
            ...
        return res
    ```

    Exemple&nbsp;:

    ```pycon
    >>> case_vide([3, 1, 2, 7, 5, 0, 4, 6, 8])
    5
    >>> case_vide([3, 0, 2, 7, 5, 0, 4, 6, 8])
    -1
    ```

    //// html | div.reponse
    ```python linenums="1"
    def case_vide(pos):
        res = -1
        nb_zeros = 0
        for i in range(9):
            if pos[i] == 0:
                nb_zeros = nb_zeros + 1
                res = i
        if nb_zeros != 1:
            res = -1
        return res
    ```
    ////

6. Si la case vide se trouve en indice `i` dans une grille de 9 cases, donner les 4 indices qui sont susceptibles de désigner les tuiles qui peuvent être déplacées sur la case vide (sans chercher à éliminer ceux qui sont invalides au niveau des bords).

    //// html | div.reponse
    `i - 3` (tuile au-dessus), `i + 3` (en dessous), `i - 1` (à gauche) et `i + 1` (à droite).
    ////

</div>

On suppose que l’on a à disposition une fonction `voisins` qui prend en paramètre une position représentée par une liste `pos` et qui renvoie la liste des positions que l’on peut atteindre en déplaçant une tuile. On écrit la fonction `est_possible` pour parcourir toutes les positions du taquin atteignables à partir d’une position donnée afin de déterminer si la position finale est accessible depuis cette position.

```python linenums="1"
def est_possible(pos):
    if est_finale(pos):
        return True
    # Liste pour retenir les positions déjà rencontrées
    visites = []
    for v in voisins(pos):
        if v not in visites:
            visites.append(v)
            if est_possible(v):
                return True
```

Lorsqu’on teste la fonction, l’exécution ne semble pas se terminer.

<div class="sl-steps" start="7" markdown>

7. Expliquer le problème et proposer une solution (sans la programmer).

    //// html | div.reponse
    La liste `visites` est recréée vide à chaque appel&nbsp;: elle ne mémorise que les voisins de la position courante, pas les positions déjà explorées par les appels précédents. Comme chaque coup est réversible, `est_possible(v)` rappelle `est_possible(pos)`, qui rappelle `est_possible(v)`, etc.&nbsp;: le parcours tourne indéfiniment (jusqu’au dépassement de la pile de récursion).

    Solution&nbsp;: utiliser une **seule** structure `visites` partagée par tous les appels (passée en paramètre ou globale, de préférence un ensemble), y ajouter `pos` avant d’explorer ses voisins, et n’explorer que les positions qui n’y sont pas encore. Il faut aussi renvoyer `#!py False` à la fin si aucun voisin ne mène à la position finale. On peut également faire un parcours en largeur itératif avec une file.
    ////

</div>

### Partie B

On cherche maintenant à savoir si un mot est présent dans une liste de mots acceptés. Cette liste de mots acceptés est stockée sous la forme d’un texte contenant chacun des mots séparés par des espaces. Pour savoir si un mot est valide, il suffit donc de le chercher dans le texte, entre deux espaces.

<div class="sl-steps" start="8" markdown>

8. Nommer un algorithme de recherche de motif dans un texte plus efficace que la recherche naïve.

    //// html | div.reponse
    L’algorithme de **Boyer-Moore** (ou sa version simplifiée, Boyer-Moore-Horspool).
    ////

</div>

On propose l’implémentation suivante pour rechercher un motif dans un texte.

```python linenums="1"
def recherche(motif, texte):
    """Renvoie le plus petit indice i tel que motif apparait dans
    texte à l'indice i ou -1 si motif n'apparait pas"""
    n = len(texte)
    m = len(motif)
    i = 0
    while i + m - 1 < n:
        j = m - 1
        while texte[i+j] == motif[j]:
            if j == 0:
                return i
            j = j - 1
        i = i + m
    return -1
```

<div class="sl-steps" start="9" markdown>

9. Donner le résultat de l’appel `recherche('na', 'banana')`.

    //// html | div.reponse
    * `i = 0`&nbsp;: `texte[1]` = `'a'` = `motif[1]`, puis `texte[0]` = `'b'` ≠ `'n'`&nbsp;: échec, `i` passe à 2&nbsp;;
    * `i = 2`&nbsp;: `texte[3]` = `'a'` = `motif[1]`, puis `texte[2]` = `'n'` = `motif[0]` et `j == 0`.

    L’appel renvoie **2**.
    ////

10. Donner, en justifiant, un exemple de motif et un exemple de texte pour lesquels la fonction codée ne renvoie pas le résultat attendu.

    //// html | div.reponse
    La fonction décale toujours la fenêtre de `m` caractères&nbsp;: elle ne teste que les positions 0, m, 2m…, et rate les occurrences situées ailleurs.

    Par exemple, `recherche('an', 'banana')` teste les positions 0, 2 et 4 (où `texte[i+1]` vaut `'a'` et non `'n'`) et renvoie -1, alors que `'an'` apparaît à l’indice 1.
    ////

</div>

## Exercice 3 – Routage et arbre de préfixes

*Cet exercice porte sur le routage et sur l’utilisation d’une structure arborescente.*

### Partie A

**Rappels&nbsp;:**

Une adresse IPv4 est composée de 4 octets, soit 32 bits. Elle est notée a.b.c.d, où a, b, c et d sont les valeurs décimales des 4 octets.

La notation a.b.c.d/n, appelée notation CIDR (Classless Inter Domain Routing), signifie que les n premiers bits à gauche de l’adresse IP représentent la partie «&nbsp;réseau&nbsp;», les bits à droite qui suivent représentent la partie «&nbsp;machine&nbsp;».

On donne la table de routage suivante&nbsp;:

```console
$ ip route show scope global table 100
default via 10.0.0.5 dev out2
172.16.0.0/25
    nexthop via 10.0.0.7 dev out3 weight 1
    nexthop via 10.0.0.9 dev out4 weight 1
172.16.0.10 nexthop via 10.0.0.3 dev out1
172.16.0.20 nexthop via 10.0.0.3 dev out1
172.16.0.30 nexthop via 10.0.0.3 dev out1
172.16.0.40 nexthop via 10.0.0.3 dev out1
```

Un calculateur de masque IPv4 donne les informations suivantes après avoir saisi la commande `172.16.0.0/25`&nbsp;:

```text
Adresse IPv4
CIDR : 25
Masque de réseau : 255.255.255.128
Masque inverse : 0.0.0.127
En mode réseau :
Adresse de réseau : 172.16.0.0
Première adresse : 172.16.0.1
Dernière adresse : 172.16.0.126
Adresse de broadcast : 172.16.0.127
Nombre d'adresses IP disponibles : 126
En mode filtre :
Première adresse : 172.16.0.0
Dernière adresse : 172.16.0.127
Nombre d'adresses IP disponibles : 128
```
/// caption
Figure 1. Masque IPv4.
///

<div class="sl-steps" markdown>

1. Donner le nombre maximum de machines pouvant être connectées au réseau ayant pour adresse 172.16.0.0/25.

    //// html | div.reponse
    Il reste $32 - 25 = 7$ bits pour la partie machine, soit $2^7 = 128$ adresses. On retire l’adresse du réseau (172.16.0.0) et celle de diffusion (172.16.0.127)&nbsp;: **126 machines** au maximum.
    ////

2. Recopier et compléter le tableau suivant, en indiquant le prochain saut à effectuer pour atteindre l’adresse ip considérée, conformément à la table de routage.

    /// html | div.center-table
    | IP destination | Prochain saut |
    |:---:|:---:|
    | 172.16.0.10 | |
    | 172.16.0.100 | |
    | 172.16.0.200 | |
    ///

    //// html | div.reponse
    /// html | div.center-table
    | IP destination | Prochain saut |
    |:---:|:---:|
    | 172.16.0.10 | 10.0.0.3 |
    | 172.16.0.100 | 10.0.0.7 ou 10.0.0.9 |
    | 172.16.0.200 | 10.0.0.5 |
    ///

    * 172.16.0.10 appartient aussi au réseau 172.16.0.0/25, mais la route vers cette adresse précise est la plus spécifique&nbsp;: elle est prioritaire.
    * 172.16.0.100 est dans 172.16.0.0/25 (adresses 0 à 127)&nbsp;: les deux passerelles ont le même poids, le trafic est réparti entre elles.
    * 172.16.0.200 n’est dans aucun réseau de la table&nbsp;: on utilise la route par défaut.
    ////

</div>

On donne l’architecture du réseau de routeurs correspondant à la table précédente du routeur R0.

![](assets/26-NSIJ2PO1-3.2.svg){ .center-img }
/// caption
Figure 2. Architecture réseau.
///

<div class="sl-steps" start="3" markdown>

3. Recopier et compléter le tableau suivant avec les adresses des interfaces des routeurs R1 à R4 à joindre depuis R0 compte tenu des informations de sa table.

    /// html | div.center-table
    | Routeur | IP de l’interface |
    |:---:|:---:|
    | R1 | |
    | R2 | |
    | R3 | |
    | R4 | |
    ///

    //// html | div.reponse
    /// html | div.center-table
    | Routeur | IP de l’interface |
    |:---:|:---:|
    | R1 | 10.0.0.5 |
    | R2 | 10.0.0.3 |
    | R3 | 10.0.0.7 |
    | R4 | 10.0.0.9 |
    ///

    R1 mène vers Internet (route par défaut), R2 vers les machines 172.16.0.10 à 172.16.0.40, R3 et R4 vers le réseau 172.16.0.0/25 (on peut inverser les adresses de R3 et R4).
    ////

</div>

On connecte le réseau 192.168.0.0/24 aux réseaux existants via le routeur R5 de la façon suivante&nbsp;:

* un premier lien est établi entre R5 (adresse 172.16.0.3) et le switch S1&nbsp;;
* un second lien est établi entre R5 (adresse 10.0.0.1) et R2.

<div class="sl-steps" start="4" markdown>

4. Recopier et compléter l’architecture réseau (figure 2) en ajoutant ces nouveaux liens.

    //// html | div.reponse
    ![](assets/26-NSIJ2PO1-3.2C.svg){ .center-img }
    ////

</div>

Le protocole RIP (Routing Information Protocol) est un protocole de routage qui minimise le nombre de routeurs par lesquels les paquets transitent.

<div class="sl-steps" start="5" markdown>

5. Sachant que le protocole RIP est utilisé, déterminer, en justifiant, le coût du chemin allant de la machine dont l’adresse IP est 172.16.0.10 jusqu’au réseau 192.168.0.0/24.

    //// html | div.reponse
    Le chemin le plus court en nombre de routeurs est 172.16.0.10 → S2 → R2 → R5 → 192.168.0.0/24, grâce au nouveau lien R2–R5. Il ne traverse que deux routeurs (les switchs ne comptent pas)&nbsp;: le coût est **2**. Tout autre chemin passe par R0 et R3 ou R4 en plus.
    ////

</div>

Le protocole OSPF (Open Shortest Path First) est un protocole de routage qui minimise le coût du transit des paquets. Le coût d’une liaison est donné par la formule&nbsp;:

$$\text{coût} = \frac{10^9}{BP}$$

où $BP$ est la bande passante de la connexion en bit par seconde.

Toutes les liaisons sont réalisées par des câbles Ethernet sauf les liaisons R0-R2, R0-R4, R4-S1 et S1-R5 qui sont réalisées par des câbles fibre optique.

Un câble Ethernet a une bande passante de 1&nbsp;Gbit/s. Un câble fibre optique a une bande passante de 10&nbsp;Gbit/s.

<div class="sl-steps" start="6" markdown>

6. Calculer le coût des liaisons pour les 2 valeurs des bandes passantes utilisées.

    //// html | div.reponse
    * Ethernet&nbsp;: $\dfrac{10^9}{10^9} = 1$&nbsp;;
    * fibre optique&nbsp;: $\dfrac{10^9}{10^{10}} = 0{,}1$.
    ////

7. Sachant que le protocole OSPF est utilisé, déterminer, en justifiant, le coût du chemin allant de la machine dont l’adresse IP est 172.16.0.10 jusqu’au réseau 192.168.0.0/24.

    //// html | div.reponse
    À partir de R2, on compare&nbsp;:

    * R2 → R5 directement (Ethernet)&nbsp;: 1&nbsp;;
    * R2 → R0 → R4 → S1 → R5 (fibre)&nbsp;: 0,1 + 0,1 + 0,1 + 0,1 = 0,4&nbsp;;
    * R2 → R0 → R3 → S1 → R5&nbsp;: 0,1 + 1 + 1 + 0,1 = 2,2.

    OSPF choisit le chemin 172.16.0.10 → S2 → R2 → R0 → R4 → S1 → R5. En ajoutant les deux liaisons Ethernet machine–S2 et S2–R2 (coût 1 chacune), le coût total est 1 + 1 + 0,4 = **2,4** (soit 0,4 pour la partie entre R2 et R5).
    ////

</div>

### Partie B

Dans cette partie, on se propose de mettre en œuvre une structure arborescente pour la manipulation d’une table de routage.

<div class="center-table" markdown>
| IP destination | Prochain saut |
|:---:|:---:|
| 168.16.0.100 | 10.0.0.3 |
| 168.16.0.200 | 10.0.0.4 |
| 203.18.17.10 | 10.0.0.5 |
| 0.0.0.0 | 10.0.0.6 |
| 168.16.0.10 | 10.0.0.7 |
| 203.18.15.30 | 10.0.0.8 |
| 203.18.15.20 | 10.0.0.9 |
| 203.18.15.10 | 10.0.0.10 |
</div>

Chaque nœud de l’arbre contient un dictionnaire qui associe à une lettre un nœud enfant. Depuis la racine de l’arbre, le chemin parcouru jusqu’à un nœud est une suite d’arêtes pondérées chacune par une lettre. Ce chemin forme un mot.

Si ce mot est une adresse IP de destination dans la table de routage, le nœud contient l’adresse IP du prochain saut. De plus, si le dictionnaire des successeurs n’est pas vide, ce mot est le préfixe d’au moins une adresse IP de prochain saut.

Après insertion des quatre premières lignes, on obtient&nbsp;:

![](assets/26-NSIJ2PO1-3.3.svg){ .center-img }
/// caption
Figure 3. Arbre créé après quatre insertions.
///

<div class="sl-steps" start="8" markdown>

8. Recopier et compléter l’arbre correspondant à la table de routage proposée.

    //// html | div.reponse
    168.16.0.10 ajoute une feuille sous le nœud 168.16.0&nbsp;; les trois adresses 203.18.15.x ajoutent une branche «&nbsp;15&nbsp;» sous le nœud 203.18, avec trois feuilles.

    ![](assets/26-NSIJ2PO1-3.3C.svg){ .center-img }
    ////

</div>

La classe `Noeud` est définie comme suit&nbsp;:

```python linenums="1"
class Noeud():
    def __init__(self):
        self.saut = ''
        self.dict_adjacence = {}
    def rechercher_enfant(self, octet):
        if not (octet in self.dict_adjacence):
            return ...
        return ...
```

Les instances de cette classe contiennent deux attributs&nbsp;:

* `saut` qui est une chaîne de caractères non nulle lorsque le chemin suivi pour atteindre ce nœud correspond à une adresse IP de destination&nbsp;;
* `dict_adjacence` qui est un dictionnaire contenant des couples octet, enfant.

La classe contient une méthode `rechercher_enfant` qui prend en paramètre un octet et qui renvoie le nœud correspondant à cet octet depuis le nœud courant. Si l’octet n’est pas enregistré dans le dictionnaire du nœud, la fonction renvoie `#!py None`.

<div class="sl-steps" start="9" markdown>

9. Compléter les lignes 7 et 8 de la fonction `rechercher_enfant` donnée ci-dessus.

    //// html | div.reponse
    ```python linenums="7"
                return None
            return self.dict_adjacence[octet]
    ```
    ////

</div>

La classe `Arbre` est définie comme suit&nbsp;:

```python linenums="1"
class Arbre() :
    def __init__(self):
        self.racine = Noeud()
    def rechercher(self, ip_dest):
        # Corps de la fonction rechercher
        ...

    def mystere(self, ip_dest, saut):
        noeud = self.racine
        octets = ip_dest.split('.')
        i = 0
        while i < len(octets):
            noeud_suivant = noeud.rechercher_enfant(octets[i])
            if noeud_suivant is not None :
                noeud_suivant = Noeud()
                noeud.dict_adjacence[octets[i]] = noeud_suivant
            noeud = noeud_suivant
            i = i+1
        noeud.saut = saut
```

Les instances de cette classe contiennent un attribut `racine` qui est un nœud.

La classe contient deux méthodes&nbsp;:

* `rechercher` qui renvoie le nœud atteint après le parcours du chemin correspondant à `ip_dest`. Si `ip_dest` n’est pas dans l’arbre, la fonction renvoie `#!py None`&nbsp;;
* `mystere` qui prend pour paramètre un `ip_dest` et un `saut`.

Pour rappel, la fonction `split` en Python divise une chaîne de caractères en une liste de sous-chaînes en fonction d’un séparateur spécifié.

Par exemple&nbsp;:

```python
texte = 'Bonjour-le-monde'
separateur = '-'
resultat = texte.split(separateur)
```

donne comme résultat `#!py ['Bonjour', 'le', 'monde']`.

<div class="sl-steps" start="10" markdown>

10. Compléter le corps (à partir de la ligne 6) de la fonction `rechercher`.

    //// html | div.reponse
    ```python linenums="4"
        def rechercher(self, ip_dest):
            noeud = self.racine
            for octet in ip_dest.split('.'):
                noeud = noeud.rechercher_enfant(octet)
                if noeud is None:
                    return None
            return noeud
    ```
    ////

11. Expliquer, en justifiant, le rôle de la fonction `mystere`.

    //// html | div.reponse
    `mystere` **insère** dans l’arbre la route `ip_dest` → `saut`&nbsp;: elle découpe l’adresse en octets, descend dans l’arbre octet par octet en créant les nœuds manquants, puis enregistre `saut` dans le nœud atteint.

    Telle qu’elle est écrite, la condition `#!py if noeud_suivant is not None` est inversée&nbsp;: il faut créer un nœud quand l’enfant **n’existe pas**, donc écrire `#!py if noeud_suivant is None:`. Sinon, un enfant existant serait remplacé par un nœud vide (on perdrait ses descendants) et, quand l’enfant n’existe pas, `noeud` deviendrait `#!py None`, ce qui provoquerait une erreur.
    ////

</div>

On souhaite maintenant inverser la table de routage, c’est-à-dire associer à un saut possible une adresse IP de destination.

<div class="sl-steps" start="12" markdown>

12. On possède un arbre contenant les informations d’une table de routage. Proposer un algorithme permettant d’inverser cette table.

    //// html | div.reponse
    On fait un parcours en profondeur de l’arbre en mémorisant le chemin (la liste des octets) depuis la racine. À chaque nœud dont l’attribut `saut` n’est pas vide, le chemin est une adresse de destination&nbsp;: on l’ajoute dans un dictionnaire `inverse` à la clé `saut` (dans une liste, car plusieurs destinations peuvent avoir le même prochain saut).

    ```python
    def inverser(arbre):
        inverse = {}
        def parcours(noeud, chemin):
            if noeud.saut != '':
                ip = '.'.join(chemin)
                if noeud.saut in inverse:
                    inverse[noeud.saut].append(ip)
                else:
                    inverse[noeud.saut] = [ip]
            for octet in noeud.dict_adjacence:
                parcours(noeud.dict_adjacence[octet], chemin + [octet])
        parcours(arbre.racine, [])
        return inverse
    ```
    ////

</div>
