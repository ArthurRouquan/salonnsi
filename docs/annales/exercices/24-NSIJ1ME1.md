---
hide:
  - navigation
---

[:lucide-arrow-left: Retour aux sujets](../index.md#sujets-2024){ .retour }

# Sujet 2024 Métropole Jour 1

/// html | div.pdf-links
[:lucide-file-down: Sujet complet](../pdfs/24-NSIJ1ME1.pdf){ download="24-NSIJ1ME1.pdf" }
[:lucide-file-down: Exercice 1](../pdfs/24-NSIJ1ME1-1.pdf){ download="24-NSIJ1ME1-1.pdf" }
[:lucide-file-down: Exercice 2](../pdfs/24-NSIJ1ME1-2.pdf){ download="24-NSIJ1ME1-2.pdf" }
[:lucide-file-down: Exercice 3](../pdfs/24-NSIJ1ME1-3.pdf){ download="24-NSIJ1ME1-3.pdf" }
///


## Exercice 1 – Graphe de sites Web

*Cet exercice porte sur la programmation objet en Python et les graphes.*

Nous avons représenté sous la forme d’un graphe les liens entre cinq différents sites Web&nbsp;:

![](assets/24-NSIJ1ME1-1.1.svg){ .center-img }
/// caption
Figure 1. Graphe avec 5 sites
///

La valeur de chaque arête représente le nombre de citations (de liens hypertextes) d’un site vers un autre. Ainsi, le site **site4** contient 6 liens hypertextes qui renvoient vers le site **site5**.

Les sites sont représentés par des objets de la classe `Site` dont le code est partiellement donné ci-dessous. La complétion de la méthode `calculPopularite` fera l’objet d’une question ultérieure.

```python linenums="1"
class Site:

    def __init__(self, nom):
        self.nom = nom
        self.predecesseurs = []
        self.successeurs = []
        self.popularite = 0
        self.couleur = 'blanche'

    def calculPopularite(self):
        ...
```

Le graphe précédent peut alors être représenté ainsi&nbsp;:

```python linenums="1"
# Description du graphe
s1, s2, s3, s4, s5 = Site('site1'), Site('site2'), Site('site3'), Site('site4'), Site('site5')
s1.successeurs   = [(s3,3), (s4,1), (s5,3)]
s2.successeurs   = [(s1,4), (s3,5), (s4,2)]
s3.successeurs   = [(s5, 3)]
s4.successeurs   = [(s1,2), (s5,6)]
s5.successeurs   = [(s3,4)]
s1.predecesseurs = [(s2,4), (s4,2)]
s2.predecesseurs = []
s3.predecesseurs = [(s1,3), (s2,5), (s5,4)]
s4.predecesseurs = ...
s5.predecesseurs = ...
```

<div class="sl-steps" markdown>

1. Expliquer la ligne 9 de ce code.

    //// html | div.reponse
    La ligne 9 indique que le site `site1` a deux prédécesseurs, c’est-à-dire deux sites qui pointent vers lui&nbsp;: `site2`, qui contient 4 liens vers `site1`, et `site4`, qui en contient 2. Chaque prédécesseur est représenté par un couple (site, nombre de liens).
    ////

1. Les lignes 11 et 12 de cette description du graphe ne sont pas complètes. Recopier et compléter le code des lignes 11 et 12.

    //// html | div.reponse
    ```python linenums="11"
    s4.predecesseurs = [(s1,1), (s2,2)]
    s5.predecesseurs = [(s1,2), (s3,3), (s4,6)]
    ```

    Attention, le sujet est incohérent&nbsp;: la figure indique 2 liens de `site1` vers `site5`, alors que la ligne 3 (`(s5,3)` dans `s1.successeurs`) en indique 3. Pour rester cohérent avec la ligne 3, on peut aussi écrire `(s1,3)`.
    ////

1. Donner et expliquer la valeur de l’expression suivante&nbsp;: `s2.successeurs[1][1]`

    //// html | div.reponse
    `s2.successeurs[1]` est le deuxième couple de la liste des successeurs de `site2`, soit `(s3,5)`. Son élément d’indice 1 est `5`&nbsp;: c’est le nombre de liens hypertextes de `site2` vers `site3`.
    ////

</div>

Pour mesurer la pertinence d’un site, on commence par lui attribuer un nombre appelé valeur de popularité qui correspond au nombre de fois qu’il est cité dans les autres sites, c’est-à-dire le nombre de liens hypertextes qui renvoient sur lui. Par exemple, la valeur de popularité du site **site4** est 3.

<div class="sl-steps" start="4" markdown>

1. Donner, selon cette définition, la valeur de popularité du site **site1**.

    //// html | div.reponse
    `site1` est cité 4 fois par `site2` et 2 fois par `site4`&nbsp;: sa popularité vaut $4 + 2 = 6$.
    ////

1. Écrire sur votre copie le code de la méthode `calculPopularite` de la classe `Site` qui affecte à l’attribut `popularite` la valeur de popularité correspondante et renvoie cet attribut.

    //// html | div.reponse
    On additionne les nombres de liens de tous les prédécesseurs&nbsp;:

    ```python
        def calculPopularite(self):
            total = 0
            for pred in self.predecesseurs:
                total = total + pred[1]
            self.popularite = total
            return self.popularite
    ```
    ////

</div>

Afin de calculer cette valeur de popularité pour chacun des sites, nous allons faire un parcours dans le graphe de façon à exécuter la méthode `calculPopularite` pour chacun des objets.

Voici le code de la fonction qui permet le parcours du graphe&nbsp;:

```python linenums="1"
def parcoursGraphe(sommetDepart):
    parcours = []
    sommetDepart.couleur = 'noire'
    listeS = []
    listeS.append(sommetDepart)
    while len(listeS) != 0:
        site = listeS.pop(0)
        site.calculPopularite()
        parcours.append(site)
        for successeur in site.successeurs:
            if successeur[0].couleur == 'blanche':
                successeur[0].couleur = 'noire'
                listeS.append( successeur[0] )
    return parcours
```

On rappelle les points suivants&nbsp;:

* la méthode `append` ajoute un élément à une liste Python&nbsp;; par exemple, `tab.append(el)` permet d’ajouter l’élément `el` à la liste Python `tab`&nbsp;;
* la méthode `pop` enlève de la liste l’élément situé à la position indiquée et le renvoie en valeur de retour&nbsp;; par exemple, `tab.pop(2)` enlève l’élément à l’indice 2 et le renvoie.

Dans ce parcours, les sites non encore traités sont de couleur `'blanche'` (valeur par défaut à la création de l’objet) et ceux qui sont traités de couleur `'noire'`.

<div class="sl-steps" start="6" markdown>

1. Dans ce parcours, on manipule la liste Python nommée `listeS` uniquement à l’aide d’appels de la forme `listeS.append(sommet)` et `listeS.pop(0)`. Donner la structure de données correspondant à ces manipulations.

    //// html | div.reponse
    On ajoute en fin de liste et on retire en début de liste&nbsp;: le premier élément entré est le premier sorti. C’est une **file** (FIFO).
    ////

1. Donner le nom de ce parcours de graphe.

    //// html | div.reponse
    C’est un **parcours en largeur** (BFS), caractérisé par l’utilisation d’une file.
    ////

1. La fonction `parcoursGraphe` renvoie une liste `parcours`. Indiquer la valeur renvoyée par l’appel de fonction&nbsp;: `parcoursGraphe(s1)`

    //// html | div.reponse
    * On traite `s1`&nbsp;; ses successeurs `s3`, `s4`, `s5`, blancs, sont coloriés et enfilés dans cet ordre.
    * On traite `s3`&nbsp;: son successeur `s5` est déjà noir.
    * On traite `s4`&nbsp;: `s1` et `s5` sont déjà noirs.
    * On traite `s5`&nbsp;: `s3` est déjà noir. La file est vide.

    La fonction renvoie la liste `[s1, s3, s4, s5]` (les objets correspondant à `site1`, `site3`, `site4`, `site5`). `site2` n’est pas atteint, car aucun site ne pointe vers lui.
    ////

</div>

On cherche maintenant le site le plus populaire, celui dont la valeur de popularité est la plus grande.

Voici le code de la fonction qui renvoie le site le plus populaire, elle prend comme argument une liste non vide contenant des instances de la classe `Site`.

```python linenums="1"
def lePlusPopulaire(listeSites):
    maxPopularite = 0
    siteLePlusPopulaire=listeSites[0]
    for site in listeSites:
        if site.popularite > maxPopularite:
            ...
            ...
    return siteLePlusPopulaire
```

<div class="sl-steps" start="9" markdown>

1. Copier et compléter les lignes 6 et 7 de cette fonction.

    //// html | div.reponse
    ```python linenums="6"
                maxPopularite = site.popularite
                siteLePlusPopulaire = site
    ```
    ////

1. Donner ce que renvoie la ligne de code suivante&nbsp;: `lePlusPopulaire(parcoursGraphe(s1)).nom`

    //// html | div.reponse
    Popularités calculées lors du parcours&nbsp;: `site1` 6, `site3` $3 + 5 + 4 = 12$, `site4` 3 et `site5` $2 + 3 + 6 = 11$ (ou 12 avec la valeur 3 de la ligne 3).

    Dans les deux cas, `site3` est rencontré le premier avec une popularité de 12. La comparaison étant stricte, il n’est pas remplacé en cas d’égalité. La ligne renvoie `'site3'`.
    ////

1. On envisage d’utiliser l’ensemble des fonctions proposées ci-dessus pour rechercher le site le plus populaire parmi un très grand nombre de sites (quelques milliers de sites). Expliquer si ce code est adapté à une telle quantité de sites à traiter. Justifier votre réponse.

    //// html | div.reponse
    * **Temps de calcul**&nbsp;: chaque site est traité une seule fois et chaque lien examiné une seule fois. Le coût est donc proportionnel au nombre de sites et de liens (au surcoût de `pop(0)` près, qui est linéaire). Pour quelques milliers de sites, c’est tout à fait raisonnable.
    * **Mais le résultat peut être faux**&nbsp;: le parcours ne visite que les sites **accessibles** depuis le site de départ. Un site vers lequel aucun chemin ne mène depuis `s1`, comme `site2` ici, n’est jamais traité&nbsp;: sa popularité n’est pas calculée et il ne peut pas être désigné. Avec des milliers de sites, il est très probable que certains ne soient pas atteignables. Il faudrait relancer le parcours depuis chaque site resté blanc, ou plus simplement calculer la popularité de tous les sites d’une liste.
    ////

</div>

## Exercice 2 – Croisières

*Cet exercice traite de protocoles de routage, de sécurité des communications et de base de données relationnelle.*

Une agence de voyage propose des croisières en bateau. Chaque croisière a un nom unique et passe par quatre escales correspondant à des villes qui ont elles aussi des noms différents.

Pour gérer les réservations de ses clients, l’agence utilise une base de données. Voici la description des trois relations de cette base dont les clés primaires ont été soulignées et les clés étrangères indiquées par un #&nbsp;:

![](assets/24-NSIJ1ME1-2.1.svg){ .center-img }

*Remarque&nbsp;:* l’énoncé de cet exercice utilise tout ou une partie des mots suivants du langage SQL&nbsp;: `SELECT`, `FROM`, `WHERE`, `JOIN ON`, `INSERT INTO`, `VALUES`, `UPDATE SET`, `OR`, `AND`.

### Partie A

L’agence de voyage possède deux bureaux distincts.

Elle passe par un prestataire de service qui héberge sa base de données et utilise un système de gestion de base de données relationnelle.

Vous trouverez ci-après un schéma du réseau entre les deux bureaux de l’agence de voyage et le prestataire.

On peut y voir les différents routeurs (nommés de A à I) ainsi que le coût des liaisons entre eux.

![](assets/24-NSIJ1ME1-2.2.svg){ .center-img }
/// caption
Figure 1. Topologie du réseau
///

<div class="sl-steps" markdown>

1. Donner deux services rendus par un système de gestion de bases de données relationnelles.

    //// html | div.reponse
    Parmi les services d’un SGBD, on peut citer&nbsp;:

    * la gestion des accès concurrents (plusieurs utilisateurs simultanés)&nbsp;;
    * le contrôle des droits d’accès (authentification, autorisations)&nbsp;;
    * le respect des contraintes d’intégrité (clés primaires, clés étrangères, domaines)&nbsp;;
    * la persistance et la sauvegarde des données&nbsp;;
    * l’interrogation et la mise à jour efficaces des données via SQL.
    ////

</div>

Le protocole RIP (Routing Information Protocol) est un protocole de routage qui minimise le nombre de routeurs par lesquels les paquets transitent.

Le protocole OSPF (Open Shortest Path First) est un protocole de routage qui minimise le coût du transit des paquets.

<div class="sl-steps" start="2" markdown>

1. Donner la route suivie par une requête issue du bureau numéro 1 jusqu’au prestataire si on utilise le protocole RIP.

    //// html | div.reponse
    B → E → A, puis le prestataire&nbsp;: seulement 3 routeurs traversés, le minimum possible (aucun voisin de B n’est relié à A).
    ////

1. Donner les deux routes que pourrait suivre une requête issue du bureau numéro 2 jusqu’au prestataire si on utilise le protocole OSPF. Donner le coût de chaque route.

    //// html | div.reponse
    Pour aller de C à A, il faut atteindre D (la liaison E–A coûte 10), puis prendre D–A (coût 1). Le moins cher pour atteindre D est de passer par F (D–F coûte 0,1)&nbsp;; on atteint F depuis C par G ou par H&nbsp;:

    * C → I → G → F → D → A&nbsp;: $0{,}1 + 1 + 0{,}1 + 0{,}1 + 1 = 2{,}3$&nbsp;;
    * C → I → H → F → D → A&nbsp;: $0{,}1 + 1 + 0{,}1 + 0{,}1 + 1 = 2{,}3$.

    Les deux routes ont le même coût, 2,3. À titre de comparaison, C → H → F → D → A coûte 3,2 et C → I → G → E → D → A coûte 3,11.
    ////

</div>

### Partie B

<div class="sl-steps" start="4" markdown>

1. Expliquer pourquoi l’attribut `id_client` a été choisi comme clé primaire dans la relation `clients`.

    //// html | div.reponse
    Une clé primaire doit identifier chaque client de façon unique. Aucun des autres attributs, ni même leur combinaison, ne le garantit&nbsp;: deux clients peuvent porter le même nom, le même prénom, être nés le même jour dans le même pays. On ajoute donc un identifiant numérique, distinct pour chaque client.
    ////

1. Définir ce qu’est une clé étrangère. Donner la ou les clés étrangères de chaque relation qui en a en précisant la clé primaire qu’elles référencent.

    //// html | div.reponse
    Une clé étrangère est un attribut d’une relation dont les valeurs doivent être des valeurs existantes de la clé primaire d’une autre relation (contrainte de référence).

    * `reservations.id_client` référence `clients.id_client`&nbsp;;
    * `reservations.nom_croisiere` référence `croisieres.nom`&nbsp;;
    * `croisieres.escale_1`, `escale_2`, `escale_3` et `escale_4` référencent `villes.nom`.
    ////

</div>

L’agence a obtenu l’autorisation de faire escale dans quatre nouvelles villes&nbsp;: Puerto saibo, Puerto kifecho, Puerto kifebo et Puerto repo. Elle souhaite créer une nouvelle croisière qui passera par ces quatre villes. Un stagiaire de l’agence demande de l’aide à une Intelligence Artificielle (IA)&nbsp;:

> Pour ajouter la nouvelle croisière nommée ‘Croisière Puerto’ avec ses escales correspondantes, vous pouvez utiliser la requête suivante&nbsp;:
>
> ```sql
> INSERT INTO croisieres (nom, escale_1, escale_2, escale_3, escale_4)
> VALUES ('Croisière Puerto',
> 'Puerto sebo',
> 'Puerto kifecho',
> 'Puerto kifebo',
> 'Puerto repo');
> ```

/// caption
Figure 2 - Réponse de l’IA
///

Il tape alors la requête proposée mais obtient le message d’erreur suivant du SGBD (Systèmes de Gestion de Bases de Données)&nbsp;: `FOREIGN KEY constraint failed`.

<div class="sl-steps" start="6" markdown>

1. Expliquer l’erreur commise et proposer une solution.

    //// html | div.reponse
    Les attributs `escale_1` à `escale_4` sont des clés étrangères vers `villes.nom`&nbsp;: leurs valeurs doivent déjà exister dans la table `villes`. Or les quatre nouvelles villes n’y ont pas encore été ajoutées, d’où la violation de contrainte. De plus, l’IA a écrit `'Puerto sebo'` au lieu de `'Puerto saibo'`.

    Il faut d’abord insérer les quatre villes, avec leurs coordonnées, puis la croisière en orthographiant correctement les noms&nbsp;:

    ```sql
    INSERT INTO villes VALUES ('Puerto saibo', ..., ...);    -- latitude, longitude
    INSERT INTO villes VALUES ('Puerto kifecho', ..., ...);
    INSERT INTO villes VALUES ('Puerto kifebo', ..., ...);
    INSERT INTO villes VALUES ('Puerto repo', ..., ...);
    INSERT INTO croisieres (nom, escale_1, escale_2, escale_3, escale_4)
    VALUES ('Croisière Puerto', 'Puerto saibo', 'Puerto kifecho', 'Puerto kifebo', 'Puerto repo');
    ```
    ////

</div>

### Partie C

<div class="sl-steps" start="7" markdown>

1. Jean Barc, un allemand né le 29 juin 1972, demande un geste commercial en raison de sa fidélité à l’agence. Expliquer les requêtes SQL suivantes saisies par le gestionnaire&nbsp;:

    ```sql
    SELECT id FROM clients
    WHERE nom = 'Barc' AND prenom = 'Jean' AND date_naissance = '1972/06/29' AND pays = 'Allemagne';
    SELECT id_reservation FROM reservations
    WHERE id_client = 1243;
    ```

    //// html | div.reponse
    * La première requête recherche, dans la table `clients`, l’identifiant du client nommé Jean Barc, né le 29 juin 1972 et habitant en Allemagne. L’attribut s’appelle en réalité `id_client` dans le schéma (le sujet écrit `id`).
    * Ayant obtenu l’identifiant 1243, le gestionnaire affiche ensuite les identifiants de toutes les réservations de ce client. Il peut ainsi juger de sa fidélité, par exemple d’après le nombre de réservations.
    ////

1. Écrire les deux requêtes de la question 7. sous la forme d’une requête unique.

    //// html | div.reponse
    ```sql
    SELECT reservations.id_reservation
    FROM reservations
    JOIN clients ON reservations.id_client = clients.id_client
    WHERE clients.nom = 'Barc' AND clients.prenom = 'Jean'
      AND clients.date_naissance = '1972/06/29' AND clients.pays = 'Allemagne';
    ```
    ////

1. Un client souhaite modifier sa réservation d’identifiant 20456. Il souhaite remplacer la croisière de cette réservation par la toute dernière offre de l’agence&nbsp;: la Croisière Puerto. Écrire une requête SQL qui permet de mettre à jour la base de données pour lui donner satisfaction.

    //// html | div.reponse
    ```sql
    UPDATE reservations
    SET nom_croisiere = 'Croisière Puerto'
    WHERE id_reservation = 20456;
    ```
    ////

1. Donner une requête SQL permettant d’obtenir les noms, prénoms et dates de naissance des clients ayant choisi la croisière nommée Croisière Piano ou celle nommée Croisière Puerto.

    //// html | div.reponse
    ```sql
    SELECT clients.nom, clients.prenom, clients.date_naissance
    FROM clients
    JOIN reservations ON clients.id_client = reservations.id_client
    WHERE reservations.nom_croisiere = 'Croisière Piano'
       OR reservations.nom_croisiere = 'Croisière Puerto';
    ```
    ////

</div>

## Exercice 3 – Course de chiens de traîneaux

*Cet exercice porte sur la programmation orientée objet, sur les arbres binaires de recherche et la récursivité.*

Chaque année, plusieurs courses de chiens de traîneaux sont organisées sur les terrains enneigés. L’une d’elle, La Traversée Blanche, est une course se déroulant en 9 étapes. L’organisateur de cette course est chargé de créer un programme Python pour aider à la bonne gestion de l’événement.

### Partie A&nbsp;: la classe `Chien`

Afin de caractériser un chien, l’organisateur décide de créer une classe `Chien` avec les attributs suivants&nbsp;:

* `id_chien`, un nombre entier correspondant au numéro attribué au chien lors de son inscription à la course&nbsp;;
* `nom`, une chaîne de caractères correspondant au nom du chien&nbsp;;
* `role`, une chaîne de caractères correspondant au poste occupé par le chien&nbsp;: en fonction de sa place dans l’attelage, un chien a un rôle bien défini et peut être `'leader'`, `'swing dog'`, `'wheel dog'` ou `'team dog'`.
* `id_proprietaire`, un nombre entier correspondant au numéro de l’équipe.

Le code Python incomplet de la classe `Chien` est donné ci-dessous.

```python linenums="1"
class Chien:
    def __init__(self, id_chien, nom, role, id_prop):
        self.id_chien = id_chien
        self.nom = nom
        self.role = role
        self.id_proprietaire = id_prop

    def changer_role(self, nouveau_role):
        """Change le rôle du chien avec la valeur passée en paramètre."""
        ...
```

Voici un extrait des informations dont on dispose sur les chiens inscrits à la course.

<div class="center-table" markdown>

| id_chien | nom    | role      | id_proprietaire |
|:--------:|:------:|:---------:|:---------------:|
| 40       | Duke   | wheel dog | 10              |
| 41       | Sadie  | team dog  | 10              |
| 42       | Zeus   | swing dog | 11              |
| 43       | Roxie  | swing dog | 11              |
| 44       | Scout  | team dog  | 11              |
| 45       | Ginger | team dog  | 11              |
| 46       | Helka  | team dog  | 11              |

</div>
/// caption
Chiens inscrits à la course
///

Suite aux inscriptions, l’organisateur procède à la création de tous les objets de type `Chien` et les stocke dans des variables en choisissant un nom explicite. Ainsi, l’objet dont l’attribut `id_chien` a pour valeur 40 est stocké dans la variable `chien40`.

<div class="sl-steps" markdown>

1. Écrire l’instruction permettant d’instancier l’objet `chien40` caractérisant le chien ayant le numéro d’inscription 40.

    //// html | div.reponse
    ```python
    chien40 = Chien(40, 'Duke', 'wheel dog', 10)
    ```
    ////

1. Selon l’état de fatigue de ses chiens ou du profil de l’étape, le musher (nom donné à la personne qui conduit le traîneau) peut décider de changer le rôle des chiens dans l’attelage.

    Recopier et compléter la méthode `changer_role` de la classe `Chien`.

    //// html | div.reponse
    ```python
        def changer_role(self, nouveau_role):
            """Change le rôle du chien avec la valeur passée en paramètre."""
            self.role = nouveau_role
    ```
    ////

1. Le propriétaire de Duke décide de lui attribuer le rôle de `'leader'`. Écrire l’instruction permettant d’effectuer cette modification.

    //// html | div.reponse
    ```python
    chien40.changer_role('leader')
    ```
    ////

</div>

### Partie B&nbsp;: la classe `Equipe`

On souhaite à présent créer une classe `Equipe` ayant les attributs suivants&nbsp;:

* `num_dossard`, un nombre entier correspondant au numéro inscrit sur le dossard du musher&nbsp;;
* `nom_equipe`, une chaîne de caractères correspondant au nom de l’équipe&nbsp;;
* `liste_chiens`, une liste d’objets de type `Chien` dont chaque élément correspond à un chien au départ de l’étape du jour&nbsp;;
* `temps_etape`, une chaîne de caractères (par exemple `'2h34'`) représentant le temps mis par l’équipe pour parcourir l’étape du jour&nbsp;;
* `liste_temps`, une liste de chaînes de caractères permettant de stocker les temps de l’équipe pour chacune des 9 étapes. Cet attribut peut, par exemple, contenir la liste&nbsp;: `['4h36', '3h57', '3h09', '5h49', '4h45', '3h26', '4h57', '5h52', '4h31']`.

On donne le code Python suivant de la classe `Equipe`.

```python linenums="1"
class Equipe:
    def __init__(self, num_dossard, nom_equipe):
        self.num_dossard = num_dossard
        self.nom_equipe = nom_equipe
        self.liste_chiens = []
        self.temps_etape = ''
        self.liste_temps = []

    def ajouter_chien(self, chien):
        self.liste_chiens.append(chien)

    def retirer_chien(self, numero):
        ...

    def ajouter_temps_etape(self, temps):
        self.liste_temps.append(temps)
```

Pour la première étape, le musher de l’équipe numéro 11, représentée en Python par l’objet `eq11`, décide de constituer une équipe avec les quatre chiens identifiés par les numéros 42, 44, 45 et 46. On donne ci-dessous les instructions Python permettant de créer l’équipe `eq11` et l’attelage constitué des 4 chiens précédents.

```python linenums="1"
eq11 = Equipe(11, 'Malamutes Endurants')
eq11.ajouter_chien(chien42)
eq11.ajouter_chien(chien44)
eq11.ajouter_chien(chien45)
eq11.ajouter_chien(chien46)
```

Malheureusement, le musher s’aperçoit que sa chienne Helka, chien numéro 46, n’est pas au mieux de sa forme et il décide de la retirer de l’attelage.

<div class="sl-steps" start="4" markdown>

1. Recopier et compléter la méthode `retirer_chien` ayant pour paramètre `numero`, un entier correspondant au numéro attribué au chien lors de l’inscription, et permettant de mettre à jour l’attribut `liste_chiens` après retrait du chien dont la valeur de l’attribut `id_chien` est `numero`.

    //// html | div.reponse
    On reconstruit la liste en ne gardant que les autres chiens&nbsp;:

    ```python
        def retirer_chien(self, numero):
            nouvelle_liste = []
            for chien in self.liste_chiens:
                if chien.id_chien != numero:
                    nouvelle_liste.append(chien)
            self.liste_chiens = nouvelle_liste
    ```
    ////

1. En vous aidant de la fonction précédente, écrire l’instruction qui permet de retirer Helka de l’attelage de l’équipe `eq11`.

    //// html | div.reponse
    ```python
    eq11.retirer_chien(46)
    ```
    ////

</div>

On donne à présent le code Python d’une fonction `convert` prenant pour paramètre `chaine`, une chaîne de caractères représentant une durée, donnée en heure et minute. On supposera que cette durée est toujours strictement inférieure à 10 heures, temps maximal fixé par le règlement pour terminer une étape.

```python linenums="1"
def convert(chaine):
    heure_dec = int(chaine[0]) + int(chaine[2] + chaine[3])/60
    return heure_dec
```

<div class="sl-steps" start="6" markdown>

1. Indiquer le résultat renvoyé par l’appel `convert('4h36')`.

    //// html | div.reponse
    `chaine[0]` vaut `'4'` et `chaine[2] + chaine[3]` vaut `'36'`&nbsp;: la fonction renvoie $4 + \dfrac{36}{60} = 4{,}6$, soit le flottant `4.6` (durée en heures décimales).
    ////

1. Écrire une fonction `temps_course` qui prend pour paramètre `equipe` de type `Equipe` et qui renvoie un nombre flottant correspondant au cumul des temps de l’équipe `equipe` à l’issue des 9 étapes de la course.

    On rappelle que la classe `Equipe` dispose d’un attribut `liste_temps`.

    //// html | div.reponse
    ```python
    def temps_course(equipe):
        total = 0
        for temps in equipe.liste_temps:
            total = total + convert(temps)
        return total
    ```
    ////

</div>

### Partie C&nbsp;: classement à l’issue d’une étape

Chaque jour, à la fin de l’étape, on décide de construire un Arbre Binaire de Recherche (ABR) afin d’établir le classement des équipes. Chaque nœud de cet arbre est un objet de type `Equipe`.

Dans cet arbre binaire de recherche, en tout nœud&nbsp;:

* toutes les équipes du sous-arbre gauche sont strictement plus rapides que ce nœud&nbsp;;
* toutes les équipes du sous-arbre droit sont moins rapides ou sont à égalité avec ce nœud.

Voici les temps, en heure et minute, relevés à l’issue de la première étape&nbsp;:

<div class="center-table" markdown>

| Equipe | eq1  | eq2  | eq3  | eq4  | eq5  | eq6  | eq7  | eq8  | eq9  | eq10 | eq11 |
|:------:|:----:|:----:|:----:|:----:|:----:|:----:|:----:|:----:|:----:|:----:|:----:|
| Temps  | 4h36 | 3h57 | 3h09 | 5h49 | 4h45 | 3h26 | 4h51 | 5h52 | 4h31 | 3h44 | 4h26 |

</div>
/// caption
Temps à l’arrivée de la première étape
///

Dans l’arbre binaire de recherche initialement vide, on ajoute successivement, dans cet ordre, les équipes `eq1`, `eq2`, `eq3`, …, `eq11`, 11 objets de la classe `Equipe` tous construits sur le même modèle que l’objet `eq11` précédent.

<div class="sl-steps" start="8" markdown>

1. Dans l’arbre binaire de recherche ci-dessous, les nœuds `eq1` et `eq2` ont été insérés. Recopier et compléter cet arbre en insérant les 9 nœuds manquants.

    ![](assets/24-NSIJ1ME1-3.1.svg){ .center-img }
    /// caption
    Figure 1. Premiers éléments de l’ABR
    ///

    //// html | div.reponse
    On insère chaque équipe en descendant depuis la racine&nbsp;: à gauche si elle est strictement plus rapide, à droite sinon. Par exemple, `eq11` (4h26) part à gauche de `eq1` (4h36), à droite de `eq2` (3h57), puis à gauche de `eq9` (4h31).

    ![](assets/24-NSIJ1ME1-3.1C.svg){ .center-img }
    ////

1. Indiquer quel parcours d’arbre permet d’obtenir la liste des équipes classées de la plus rapide à la plus lente.

    //// html | div.reponse
    Le **parcours infixe** (sous-arbre gauche, nœud, sous-arbre droit), qui visite les nœuds d’un ABR dans l’ordre croissant des clés. Ici&nbsp;: eq3, eq6, eq10, eq2, eq11, eq9, eq1, eq5, eq7, eq4, eq8.
    ////

</div>

On donne ci-dessous la classe `Noeud`, permettant de définir les arbres binaires&nbsp;:

```python linenums="1"
class Noeud:
    def __init__(self, equipe, gauche = None, droit = None):
        self.racine = equipe
        self.gauche = gauche
        self.droit = droit
```

On donne ci-dessous le code d’une fonction `construction_arbre` qui, à partir d’une liste d’éléments de type `Noeud` permet d’insérer successivement chaque nœud à sa place dans l’ABR.

```python linenums="1"
def construction_arbre(liste):
    a = Noeud(liste[0])
    for i in range(1,len(liste)):
        inserer(a, liste[i])
    return a
```

La fonction `construction_arbre` fait appel à la fonction `inserer` qui prend pour paramètre `arb`, de type `Noeud`, et `eq`, de type `Equipe`. Cette fonction construit le nœud à partir de `eq` et l’insère à sa place dans l’ABR.

```python linenums="1"
def inserer(arb, eq):
    """ Insertion d'une équipe à sa place dans un ABR contenant
        au moins un noeud."""
    if convert(eq.temps_etape) < convert(arb.racine.temps_etape):
        if arb.gauche is None:
            arb.gauche = ...
        else:
            inserer(..., eq)
    else:
        if arb.droit is None:
            arb.droit = Noeud(eq)
        else:
            ...
```

<div class="sl-steps" start="10" markdown>

1. Expliquer en quoi la fonction `inserer` est une fonction récursive.

    //// html | div.reponse
    La fonction `inserer` s’appelle elle-même (lignes 8 et 13), sur le sous-arbre gauche ou droit, donc sur un arbre plus petit. Le cas de base, où le sous-arbre concerné est vide, crée directement le nœud et met fin aux appels.
    ////

1. Recopier et compléter les lignes 6, 8 et 13 de la fonction `inserer`.

    //// html | div.reponse
    ```python linenums="6"
                arb.gauche = Noeud(eq)
    ```

    ```python linenums="8"
                inserer(arb.gauche, eq)
    ```

    ```python linenums="13"
                inserer(arb.droit, eq)
    ```

    Remarque&nbsp;: d’après le code (`Noeud(liste[0])` et `inserer(a, liste[i])`), la liste passée à `construction_arbre` contient en fait des objets de type `Equipe`, et non `Noeud` comme l’indique l’énoncé.
    ////

1. Recopier et compléter les lignes 3 et 5 de la fonction `est_gagnante` ci-dessous qui prend en paramètre un ABR `arbre`, de type `Noeud`, et qui renvoie le nom de l’équipe ayant gagné l’étape.

    ```python linenums="1"
    def est_gagnante(arbre):
        if arbre.gauche == None:
            return ...
        else:
            return ...
    ```

    //// html | div.reponse
    L’équipe gagnante est la plus rapide, donc le minimum de l’ABR&nbsp;: c’est le nœud le plus à gauche.

    ```python linenums="1" hl_lines="3 5"
    def est_gagnante(arbre):
        if arbre.gauche == None:
            return arbre.racine.nom_equipe
        else:
            return est_gagnante(arbre.gauche)
    ```
    ////

</div>

### Partie D&nbsp;: classement général

On décide d’établir un classement général obtenu à partir du cumul des temps mis par chaque équipe pour parcourir l’ensemble des 9 étapes.

Sur le même principe que l’arbre de la partie précédente, on construit l’ABR ci-dessous qui permet, grâce au parcours d’arbre approprié, d’établir ce classement général des équipes.

![](assets/24-NSIJ1ME1-3.2.svg){ .center-img }
/// caption
Figure 2. ABR du classement général
///

Le règlement prévoit la disqualification d’une équipe en cas de non-respect de celui-ci. Il s’avère que l’équipe 2 et l’équipe 5 doivent être disqualifiées pour manquement au règlement. Les nœuds `eq2` et `eq5` doivent donc être supprimés de l’ABR précédent.

Pour supprimer un nœud `N` dans un ABR, trois possibilités se présentent&nbsp;:

* le nœud `N` à supprimer est une feuille&nbsp;: il suffit de le retirer de l’arbre&nbsp;;
* le nœud `N` à supprimer n’a qu’un seul fils&nbsp;: on relie le fils de `N` au père de `N` et on supprime le nœud `N`&nbsp;;
* le nœud `N` à supprimer possède deux fils&nbsp;: on le remplace par son successeur (l’équipe qui a le temps immédiatement supérieur) qui est toujours le minimum de ses descendants droits.

<div class="sl-steps" start="13" markdown>

1. Dessiner le nouvel arbre de recherche `a_final` obtenu après suppression des équipes `eq2` et `eq5` dans l’ABR correspondant au classement général.

    //// html | div.reponse
    * `eq2` n’a qu’un fils, `eq3`&nbsp;: on rattache `eq3` (et son sous-arbre) directement à gauche de `eq1`.
    * `eq5` a deux fils&nbsp;: on le remplace par son successeur, le minimum de son sous-arbre droit, c’est-à-dire le nœud le plus à gauche sous `eq6`&nbsp;: `eq9`. Comme `eq9` est une feuille, il suffit de le retirer de sa place.

    ![](assets/24-NSIJ1ME1-3.2C.svg){ .center-img }
    ////

</div>

L’organisateur souhaite disposer d’une fonction `rechercher` permettant de savoir si une équipe a été disqualifiée ou non. On donne les spécifications de la fonction `rechercher`, prenant en paramètre `arbre` et `equipe`.

```python linenums="1"
def rechercher(arbre, equipe):
    """
    Paramètres
    ---------
    arbre : un ABR, non vide, de type Noeud, représentant le
             classement général.
    equipe : un élément, de type Equipe, dont on veut déterminer
              l'appartenance ou non à l'ABR arbre.
    Résultat
    ---------
    Cette fonction renvoie True si equipe est un nœud de arbre,
    False sinon.
    """
    ...
```

Pour cette fonction (`a_final` désigne l’arbre obtenu à la question 13, après suppression des équipes 2 et 5)&nbsp;:

* l’appel `rechercher(a_final, eq1)` renvoie `True`&nbsp;;
* l’appel `rechercher(a_final, eq2)` renvoie `False`.

<div class="sl-steps" start="14" markdown>

1. Écrire le code de la fonction `rechercher`.

    //// html | div.reponse
    On exploite la propriété d’ABR, la clé étant le temps cumulé (calculé par `temps_course`)&nbsp;: on ne descend que dans un seul sous-arbre.

    ```python
    def rechercher(arbre, equipe):
        if arbre is None:
            return False
        if arbre.racine == equipe:
            return True
        if temps_course(equipe) < temps_course(arbre.racine):
            return rechercher(arbre.gauche, equipe)
        else:
            return rechercher(arbre.droit, equipe)
    ```

    Les équipes à égalité de temps sont rangées à droite, ce qui est cohérent avec le `else`. On peut aussi parcourir tout l’arbre sans utiliser les temps (`return rechercher(arbre.gauche, equipe) or rechercher(arbre.droit, equipe)`), mais c’est moins efficace.
    ////

</div>
