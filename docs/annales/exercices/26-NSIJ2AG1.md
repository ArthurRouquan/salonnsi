---
hide:
  - navigation
---

[:lucide-arrow-left: Retour aux sujets](../index.md#sujets-2026){ .retour }

# Sujet 2026 Antilles-Guyane Jour 2

/// html | div.pdf-links
[:lucide-file-down: Sujet complet](../pdfs/26-NSIJ2AG1.pdf){ download="26-NSIJ2AG1.pdf" }
[:lucide-file-down: Exercice 1](../pdfs/26-NSIJ2AG1-1.pdf){ download="26-NSIJ2AG1-1.pdf" }
[:lucide-file-down: Exercice 2](../pdfs/26-NSIJ2AG1-2.pdf){ download="26-NSIJ2AG1-2.pdf" }
[:lucide-file-down: Exercice 3](../pdfs/26-NSIJ2AG1-3.pdf){ download="26-NSIJ2AG1-3.pdf" }
///


## Exercice 1 – Réservation de salles

*Cet exercice porte sur les bases de données relationnelles, les requêtes SQL et la programmation objet. Cet exercice comporte deux parties indépendantes.*

### Partie A

Dans cette partie, on pourra utiliser les clauses du langage SQL pour&nbsp;:

* construire des requêtes d’interrogation à l’aide de `#!sql SELECT`, `#!sql FROM`, `#!sql WHERE` (avec les opérateurs logiques `#!sql AND` et `#!sql OR`) et `#!sql JOIN ... ON`&nbsp;;
* construire des requêtes d’insertion et de mise à jour à l’aide de `#!sql UPDATE`, `#!sql INSERT` et `#!sql DELETE`&nbsp;;
* faire des alias avec `#!sql AS`&nbsp;;
* affiner les recherches à l’aide de `#!sql DISTINCT` et `#!sql ORDER BY`&nbsp;;
* réaliser des agrégations à l’aide de `#!sql COUNT`, `#!sql AVG`, `#!sql MAX`, `#!sql MIN` et `#!sql SUM`.

Une agence de location d’espaces de travail (coworking) a créé une base de données comprenant les relations suivantes&nbsp;:

* salle (id_salle, intitule, type, nb_places, tarif_jour)
* reservation (id, id_client, id_salle, date, duree)
* client (id_client, societe, num_tel)

On donne ci-dessous des extraits des relations précédentes&nbsp;:

<div class="center-table" markdown>
| id_salle | intitule | type | nb_places | tarif_jour |
|:---:|:---:|:---:|:---:|:---:|
| 1 | B1 | Bureau | 3 | 140 |
| 2 | Ravel | Amphi | 90 | 2300 |
| 3 | RA | Réunion | 10 | 350 |
| 4 | B2 | Bureau | 4 | 155 |
| 5 | RB | Réunion | 8 | 300 |
</div>
/// caption
Table `salle`
///

<div class="center-table" markdown>
| id | id_client | id_salle | date | duree |
|:---:|:---:|:---:|:---:|:---:|
| 1 | 2 | 3 | 2024-03-24 | 1 |
| 2 | 1 | 1 | 2023-12-17 | 1 |
| 3 | 2 | 3 | 2024-04-16 | 2 |
| 4 | 1 | 4 | 2024-02-05 | 1 |
</div>
/// caption
Table `reservation`
///

<div class="center-table" markdown>
| id_client | societe | num_tel |
|:---:|:---:|:---:|
| 1 | Dupont&co. | 0812121212 |
| 2 | FleursJ | 0950505050 |
</div>
/// caption
Table `client`
///

L’attribut `id_salle` de la relation `salle`, l’attribut `id` de la relation `reservation` et l’attribut `id_client` de la relation `client` sont des clés primaires.

<div class="sl-steps" markdown>

1. Donner, en justifiant, les clés étrangères de la relation `reservation`.

    //// html | div.reponse
    * `id_client`, qui référence la clé primaire `id_client` de la relation `client`&nbsp;;
    * `id_salle`, qui référence la clé primaire `id_salle` de la relation `salle`.

    Ces attributs font le lien entre une réservation, le client qui l’a faite et la salle réservée.
    ////

2. Donner le résultat de la requête suivante, quand on l’applique aux extraits donnés des tables.

    ```sql
    SELECT intitule FROM salle WHERE nb_places > 5
    ORDER BY tarif_jour;
    ```

    //// html | div.reponse
    Les salles de plus de 5 places sont Ravel (2300), RA (350) et RB (300), triées par tarif croissant&nbsp;:

    /// html | div.center-table
    | intitule |
    |:---:|
    | RB |
    | RA |
    | Ravel |
    ///
    ////

3. Écrire une requête permettant d’obtenir la liste sans doublon des `id_salle` des salles réservées depuis janvier 2024. On pourra utiliser le comparateur `>` pour les dates.

    //// html | div.reponse
    ```sql
    SELECT DISTINCT id_salle FROM reservation
    WHERE date > '2023-12-31';
    ```

    Les dates au format `'AAAA-MM-JJ'` se comparent correctement dans l’ordre alphabétique.
    ////

</div>

Un nouveau client de nom de société `'EN'` et de numéro de téléphone `'0144624055'` a réservé le bureau d’identifiant 4 pour une journée le 12 juin 2024.

<div class="sl-steps" start="4" markdown>

4. Écrire une suite de requêtes permettant d’ajouter ce client et sa réservation. On attribuera la valeur 3 à `id_client` et la valeur 5 à `id`.

    //// html | div.reponse
    Le client doit exister avant que la réservation ne le référence&nbsp;:

    ```sql
    INSERT INTO client VALUES (3, 'EN', '0144624055');
    INSERT INTO reservation VALUES (5, 3, 4, '2024-06-12', 1);
    ```
    ////

</div>

La salle `'RAVEL'` a été modifiée, elle peut maintenant contenir 95 personnes.

<div class="sl-steps" start="5" markdown>

5. Écrire la requête permettant d’enregistrer cette modification dans la base de données précédente.

    //// html | div.reponse
    ```sql
    UPDATE salle SET nb_places = 95 WHERE id_salle = 2;
    ```

    On peut aussi écrire `#!sql WHERE intitule = 'Ravel'`, avec l’orthographe exacte utilisée dans la table.
    ////

6. Écrire une requête permettant d’obtenir le temps total de réservation de la salle d’identifiant 6.

    //// html | div.reponse
    ```sql
    SELECT SUM(duree) FROM reservation WHERE id_salle = 6;
    ```
    ////

7. Écrire une requête permettant d’obtenir la liste sans doublon des noms de société ayant réservé une salle de réunion.

    //// html | div.reponse
    ```sql
    SELECT DISTINCT client.societe
    FROM client
    JOIN reservation ON reservation.id_client = client.id_client
    JOIN salle ON salle.id_salle = reservation.id_salle
    WHERE salle.type = 'Réunion';
    ```

    Sur les extraits, on obtient FleursJ.
    ////

</div>

### Partie B

On implémente maintenant ces données sous la forme d’une classe en Python donnée ci-dessous. Pour simplifier le code, on considère qu’il n’y a plus de date de réservation mais simplement un état de disponibilité. Lorsqu’une salle est disponible, l’attribut `occupant` prend pour valeur la chaîne vide.

```python linenums="1"
class Salle:
    def __init__(self, intitule, type_salle, nb_places,
                 tarif_jour):
        self.intitule = intitule
        self.type_salle = type_salle
        self.nb_places = nb_places
        self.tarif = tarif_jour
        self.dispo = True
        self.occupant = ""
    def reserver(self, client):
        if self.dispo:
            self.dispo = False
            self.occupant = client
            return self.tarif
        return False
```

<div class="sl-steps" start="8" markdown>

8. Donner un exemple d’attribut et un exemple de méthode de la classe `Salle`.

    //// html | div.reponse
    Attribut&nbsp;: `nb_places` (ou `intitule`, `type_salle`, `tarif`, `dispo`, `occupant`). Méthode&nbsp;: `reserver`.
    ////

9. Écrire la méthode `liberer` qui modifie les attributs d’une salle de manière à la rendre disponible et sans occupant (chaîne de caractères vide).

    //// html | div.reponse
    ```python
    def liberer(self):
        self.dispo = True
        self.occupant = ""
    ```
    ////

</div>

Le code suivant crée et modifie une liste de salles&nbsp;:

```python linenums="1"
S1 = Salle("B1", "Bureau", 3, 140)
S2 = Salle("RAVEL", "Amphi", 90, 2300)
S3 = Salle("RA", "Réunion", 10, 350)
S4 = Salle("B2", "Bureau", 4, 155)
S5 = Salle("RB", "Réunion", 8, 300)
S1.reserver("Dupont&co")
S2.reserver("FleursJ")
liste_salles = [S1,S2,S3,S4,S5]
```

<div class="sl-steps" start="10" markdown>

10. Recopier et compléter les lignes 3, 4 et 5 du code de la fonction `salles_dispos` qui prend en paramètre une liste de salles et renvoie la liste des intitulés de celles qui sont disponibles.

    ```python linenums="1"
    def salles_dispos(liste_salles):
        res = []
        for ...:
            if ...:
                res.append(...)
        return res
    ```

    //// html | div.reponse
    ```python linenums="3"
        for salle in liste_salles:
            if salle.dispo:
                res.append(salle.intitule)
    ```

    Avec la liste ci-dessus, on obtient `#!py ['RA', 'B2', 'RB']`.
    ////

</div>

On crée maintenant une classe `Seminaire` ayant pour attributs une liste de salles réservées, un prix total et un nom de client.

```python linenums="1"
class Seminaire:
    def __init__(self, client):
        self.liste_salles = []
        self.prix_total = 0
        self.client = client
    def ajouter_reservation(self, salle):
        if salle.dispo:
            ...
            ...
            return True
        return False
```

<div class="sl-steps" start="11" markdown>

11. Recopier et compléter la méthode `ajouter_reservation` qui ajoute `salle` à la liste des salles réservées, puis réserve cette salle en modifiant le prix total. Elle renvoie `#!py True` si la salle a pu être réservée car elle était libre, et `#!py False` sinon.

    //// html | div.reponse
    ```python linenums="6"
        def ajouter_reservation(self, salle):
            if salle.dispo:
                self.liste_salles.append(salle)
                self.prix_total = self.prix_total + salle.reserver(self.client)
                return True
            return False
    ```

    La salle étant libre, `salle.reserver` la réserve pour le client et renvoie son tarif.
    ////

</div>

## Exercice 2 – Routeurs et réseau routier

*Cet exercice porte sur les protocoles de routage et les graphes.*

### Partie A

Un réseau informatique, composé de six routeurs et des liens reliant ces routeurs, est représenté ci-dessous. Le coût d’un lien est inversement proportionnel au débit de la liaison. Ces coûts sont indiqués au-dessus des liaisons et les adresses IP des sous-réseaux sont indiquées en dessous. Le «&nbsp;/24&nbsp;» situé à la suite des adresses IP des sous-réseaux signifie que les identifiants réseaux sont codés sur 24 bits.

![](assets/26-NSIJ2AG1-2.1.svg){ .center-img }
/// caption
Figure 1. Graphe représentant le réseau.
///

Le tableau ci-dessous donne les adresses IP des routeurs selon leurs liaisons aux différents sous-réseaux.

<div class="center-table" markdown>
| Adresse du sous-réseau | Routeur | Adresse IP | Routeur | Adresse IP |
|:---:|:---:|:---:|:---:|:---:|
| 192.168.1.0/24 | R1 | 192.168.1.1 | R2 | 192.168.1.4 |
| 10.1.1.0/24 | R2 | 10.1.1.1 | R3 | 10.1.1.2 |
| 192.168.4.0/24 | R2 | 192.168.4.2 | R6 | 192.168.4.1 |
| 10.1.6.0/24 | R3 | 10.1.6.1 | R4 | 10.1.6.2 |
| 10.2.6.0/24 | R4 | 10.2.6.1 | R5 | 10.2.6.2 |
| 192.168.2.0/24 | R4 | 192.168.2.2 | R6 | 192.168.2.1 |
| 10.2.7.0/24 | R5 | 10.2.7.3 | R6 | 10.2.7.1 |
</div>

<div class="sl-steps" markdown>

1. Expliquer pourquoi le routeur R2 ne peut pas être associé à l’adresse IP 192.168.2.3 dans le sous-réseau qui le lie au routeur R1.

    //// html | div.reponse
    Le sous-réseau qui relie R1 et R2 est 192.168.1.0/24&nbsp;: toutes ses adresses commencent par les 24 mêmes bits, c’est-à-dire par 192.168.1. L’adresse 192.168.2.3 a un troisième octet différent (2 au lieu de 1)&nbsp;: elle appartient au sous-réseau 192.168.2.0/24, pas à celui-ci.
    ////

</div>

Le premier protocole de routage utilisé est le protocole RIP (Routing Information Protocol). Dans celui-ci, la métrique de la table de routage correspond au nombre de routeurs à traverser pour atteindre la destination.

<div class="sl-steps" start="2" markdown>

2. Recopier et compléter la table de routage du routeur R4 ci-dessous avec les adresses IP des destinations et des passerelles (ou routeurs suivants) selon le protocole RIP suite à l’échange avec l’ensemble des routeurs. Une destination correspond à un sous-réseau.

    /// html | div.center-table
    | destination | passerelle | distance |
    |:---:|:---:|:---:|
    | 10.1.6.0/24 | connecté | 0 |
    | 10.2.6.0/24 | connecté | 0 |
    | 192.168.2.0/24 | connecté | 0 |
    | 10.1.1.0/24 | 10.1.6.1 | 1 |
    ///

    //// html | div.reponse
    /// html | div.center-table
    | destination | passerelle | distance |
    |:---:|:---:|:---:|
    | 10.1.6.0/24 | connecté | 0 |
    | 10.2.6.0/24 | connecté | 0 |
    | 192.168.2.0/24 | connecté | 0 |
    | 10.1.1.0/24 | 10.1.6.1 | 1 |
    | 192.168.4.0/24 | 192.168.2.1 | 1 |
    | 10.2.7.0/24 | 10.2.6.2 | 1 |
    | 192.168.1.0/24 | 10.1.6.1 | 2 |
    ///

    Pour 10.2.7.0/24, on peut aussi passer par R6 (192.168.2.1), et pour 192.168.1.0/24 par R6 puis R2&nbsp;: les distances sont les mêmes.
    ////

</div>

Les routeurs R3 et R4 sont reliés par la technologie 5G dont le débit est de 10 Gbit/s.

<div class="sl-steps" start="3" markdown>

3. Calculer le débit entre les routeurs R1 et R2. On rappelle que le coût d’un lien est inversement proportionnel au débit de la liaison.

    //// html | div.reponse
    Le coût s’écrit $\text{coût} = \dfrac{k}{\text{débit}}$. Pour R3–R4&nbsp;: $1 = \dfrac{k}{10~\text{Gbit/s}}$, donc $k = 10~\text{Gbit/s}$.

    Pour R1–R2, de coût 20&nbsp;: $\text{débit} = \dfrac{10}{20} = 0{,}5~\text{Gbit/s}$, soit **500 Mbit/s**.
    ////

4. Indiquer le chemin à suivre pour transmettre des données de R1 à R5 selon le protocole RIP.

    //// html | div.reponse
    R1 → R2 → R6 → R5 (seulement deux routeurs intermédiaires).
    ////

</div>

La liaison R2-R6 tombe en panne.

<div class="sl-steps" start="5" markdown>

5. Indiquer le chemin à suivre pour transmettre des données de R1 à R5, toujours selon le protocole RIP.

    //// html | div.reponse
    R1 → R2 → R3 → R4 → R5.
    ////

</div>

La liaison R2-R6 est rétablie. Le protocole de routage OSPF (Open Shortest Path First) est alors utilisé. Dans ce protocole, la métrique de la table de routage correspond à la somme des coûts des liaisons traversées.

<div class="sl-steps" start="6" markdown>

6. Indiquer le chemin à suivre pour transmettre des données de R1 à R5 selon le protocole OSPF et comparer avec le chemin obtenu précédemment selon le protocole RIP.

    //// html | div.reponse
    R1 → R2 → R3 → R4 → R5, de coût 20 + 50 + 1 + 20 = **91**.

    Le chemin RIP R1 → R2 → R6 → R5 traverse moins de routeurs mais coûte 20 + 100 + 200 = 320 (et R1 → R2 → R6 → R4 → R5 coûte 190). OSPF choisit un chemin plus long en nombre de sauts mais utilisant des liaisons à plus haut débit.
    ////

</div>

Le réseau évolue et de nouveaux routeurs sont implantés. Pour des raisons de lisibilité, le suffixe /24 a été omis. Le tableau ci-après récapitule les mises à jour des adresses IP des routeurs.

<div class="center-table" markdown>
| Routeur | Adresses IP | | | |
|:---:|:---:|:---:|:---:|:---:|
| R1 | 192.168.1.1 | 114.156.4.3 | 178.115.8.2 | |
| R2 | 192.168.1.4 | 10.1.1.1 | 192.168.4.2 | |
| R3 | 10.1.1.2 | 10.1.6.1 | 192.162.2.2 | |
| R4 | 10.1.6.2 | 10.2.6.1 | 192.168.2.2 | |
| R5 | 10.2.6.2 | 10.2.7.3 | 12.14.8.2 | |
| R6 | 192.168.2.1 | 10.2.7.1 | 10.7.2.2 | 192.168.4.1 |
| R7 | 114.156.4.2 | 12.14.8.1 | 192.162.2.8 | |
| R8 | 10.7.2.3 | 178.115.8.3 | | |
</div>

<div class="sl-steps" start="7" markdown>

7. Représenter le réseau informatique mis à jour à l’aide d’un graphe.

    //// html | div.reponse
    Deux routeurs sont reliés lorsqu’ils ont une adresse dans un même sous-réseau /24. Aux liaisons précédentes s’ajoutent&nbsp;:

    * R1–R7 (114.156.4.0) et R1–R8 (178.115.8.0)&nbsp;;
    * R3–R7 (192.162.2.0)&nbsp;;
    * R5–R7 (12.14.8.0)&nbsp;;
    * R6–R8 (10.7.2.0).

    ![](assets/26-NSIJ2AG1-2.1C.svg){ .center-img }
    ////

</div>

### Partie B

Un réseau routier, composé de six villes, est représenté ci-dessous.

![](assets/26-NSIJ2AG1-2.2.svg){ .center-img }
/// caption
Figure 2. Schéma du réseau routier.
///

Un automobiliste souhaite partir de la ville V1 pour rejoindre la ville V5. Le GPS lui propose deux itinéraires&nbsp;:

* l’itinéraire A minimisant le temps de parcours&nbsp;;
* l’itinéraire B minimisant le nombre de villes traversées.

<div class="sl-steps" start="8" markdown>

8. Pour ces deux itinéraires, indiquer celui qui correspond au protocole RIP et celui qui correspond au protocole OSPF d’un réseau informatique.

    //// html | div.reponse
    * L’itinéraire B (nombre de villes traversées) correspond à RIP, qui minimise le nombre de routeurs traversés.
    * L’itinéraire A (temps de parcours) correspond à OSPF, qui minimise la somme des coûts, liés au débit, donc au temps de transmission.
    ////

</div>

Le réseau, modélisé par un graphe, est implémenté dans la suite par un dictionnaire de listes d’adjacence où chaque sommet du graphe est associé à la liste de ses voisins. Le réseau routier de la figure 2 est donc implémenté de la façon suivante&nbsp;:

```python linenums="1"
route = {
    'V1': ['V2'],
    'V2': ['V1', 'V3', 'V6'],
    'V3': ['V2', 'V4'],
    'V4': ['V3', 'V5', 'V6'],
    'V5': ['V4', 'V6'],
    'V6': ['V2', 'V4', 'V5']
}
```

<div class="sl-steps" start="9" markdown>

9. Écrire la liste des sommets, dans l’ordre de leur visite, lors du parcours en largeur du graphe du réseau routier de la figure 2 depuis le sommet `'V3'`.

    //// html | div.reponse
    V3, V2, V4, V1, V6, V5.

    On visite d’abord les voisins de V3 (V2, V4), puis les nouveaux voisins de V2 (V1, V6), puis ceux de V4 (V5).
    ////

</div>

En supposant que toutes les arêtes ont le même poids, la fonction `itineraire_court`, ci-après, renvoie le plus court chemin entre deux sommets d’un graphe.

```python linenums="1"
def itineraire_court(graphe, depart, arrivee):
    deja_visites = []
    a_visiter = []
    a_visiter.append(depart)
    precedent = {depart: None}
    while a_visiter != []:
        sommet = a_visiter.pop(0)
        if sommet not in deja_visites:
            deja_visites.append(sommet)
        for voisin in graphe[sommet]:
            if voisin not in deja_visites:
                a_visiter.append(voisin)
                precedent[voisin] = sommet
            if voisin == arrivee:
                a_visiter = []
                break
    if arrivee not in precedent:
        return []
    chemin = []
    ville = arrivee
    while ville != None:
        chemin.append(ville)
        ville = precedent[ville]
    chemin.reverse()
    return chemin
```

L’instruction `#!py break` permet d’interrompre l’exécution d’une boucle et d’exécuter la suite du script. La méthode `reverse` des listes en Python inverse l’ordre des éléments d’une liste sans en créer une nouvelle. On rappelle que la méthode `pop` des listes Python enlève et renvoie l’élément de la liste situé à l’index indiqué.

Par exemple, `ma_liste.pop(4)` enlève et renvoie l’élément de la liste `ma_liste` situé à l’index 4.

L’instruction suivante est saisie puis exécutée.

```pycon
>>> itineraire_court(route, 'V1', 'V5')
```

<div class="sl-steps" start="10" markdown>

10. Compléter l’évolution du contenu de la variable `precedent` à chaque tour de la boucle `#!py while`, donné ci-dessous, suite à l’exécution de l’instruction saisie.

    ```text
    Tour n°1 : {'V1': None}
    Tour n°2 : {'V1': None, 'V2': 'V1'}
    Tour n°3 : {'V1': None, 'V2': 'V1', 'V3': 'V2'}
    …
    ```

    //// html | div.reponse
    Contenu de `precedent` au début de chaque tour, puis à la sortie de la boucle&nbsp;:

    ```text
    Tour n°1 : {'V1': None}
    Tour n°2 : {'V1': None, 'V2': 'V1'}
    Tour n°3 : {'V1': None, 'V2': 'V1', 'V3': 'V2', 'V6': 'V2'}
    Tour n°4 : {'V1': None, 'V2': 'V1', 'V3': 'V2', 'V6': 'V2', 'V4': 'V3'}
    Fin      : {'V1': None, 'V2': 'V1', 'V3': 'V2', 'V6': 'V2', 'V4': 'V6', 'V5': 'V6'}
    ```

    Au tour n°2, on traite V2 et ses deux voisins non visités V3 et V6 sont ajoutés dans le même tour&nbsp;: l’état donné dans l’énoncé pour le tour n°3 est donc incomplet (il manque `'V6': 'V2'`). Au tour n°3, on traite V3 (ajout de V4). Au tour n°4, on traite V6&nbsp;: V4, qui n’est pas encore visité, reçoit le précédent V6, puis V5 est atteint et la boucle s’arrête.
    ////

11. Écrire ce que renvoie la fonction `itineraire_court` suite à l’exécution de l’instruction saisie.

    //// html | div.reponse
    En remontant les précédents depuis V5&nbsp;: V5 → V6 → V2 → V1, puis on inverse&nbsp;:

    ```python
    ['V1', 'V2', 'V6', 'V5']
    ```
    ////

</div>

## Exercice 3 – Découpe de planches

*Cet exercice traite de tableaux, de dictionnaires, de récursivité et de programmation dynamique.*

Une scierie possède un stock de planches. Chacune des planches du stock a une longueur entière (en mètre) comprise entre 1&nbsp;m et 10&nbsp;m et un prix entier (en euro) qui dépend de cette longueur. Le propriétaire de la scierie souhaite estimer la valeur marchande de son stock.

On utilise dans tout le problème la variable globale `prix` du type `list` telle que pour tout entier `n` compris entre 1 et 10, `prix[n]` est le prix de vente en euro d’une planche de longueur `n` (en mètre).

On suppose ici que la liste `prix` est `#!py prix = [0, 1, 5, 8, 9, 10, 17, 17, 20, 24, 30]`. On remarque que l’élément d’indice 0 de `prix` est fixé à 0 mais ne sera jamais utilisé car une planche ne peut mesurer 0&nbsp;m.

### Partie A

Pour gérer son stock, la scierie utilise un dictionnaire `effectif` qui associe à chaque longueur de planche présente dans le stock son effectif, c’est-à-dire le nombre de planches de cette longueur dans le stock.

Par exemple&nbsp;:

* s’il y a 3 planches de 2&nbsp;m dans le stock alors `effectif[2]` vaut 3&nbsp;;
* s’il n’y a aucune planche de 3&nbsp;m dans le stock alors `effectif` n’a pas de clé égale à 3.

<div class="sl-steps" markdown>

1. Donner une instruction Python qui permet de déclarer et d’initialiser le dictionnaire `effectif` qui correspond à un stock constitué de trois planches de 1&nbsp;m, de quatre planches de 2&nbsp;m et d’une planche de 4&nbsp;m.

    //// html | div.reponse
    ```python
    effectif = {1: 3, 2: 4, 4: 1}
    ```
    ////

2. Donner une expression en Python qui calcule la valeur totale en euro de l’ensemble des planches de 10&nbsp;m d’un stock représenté par le dictionnaire `effectif` contenant au moins une planche de 10&nbsp;m. On rappelle que la variable `prix` contient l’ensemble des prix de vente en euro des planches.

    //// html | div.reponse
    ```python
    effectif[10] * prix[10]
    ```
    ////

3. Donner une expression en Python qui vaut `#!py True` si le stock représenté par le dictionnaire `effectif` contient des planches de 5&nbsp;m et `#!py False` sinon.

    //// html | div.reponse
    ```python
    5 in effectif
    ```

    Une longueur absente du stock n’est pas une clé du dictionnaire.
    ////

</div>

On souhaite disposer d’une fonction `valeur_stock` en Python qui prend en paramètre le dictionnaire `effectif` et qui renvoie la valeur, en euro, du stock représenté par `effectif` si l’on vend toutes les planches stockées dans la scierie selon les prix de la variable globale `prix`.

<div class="sl-steps" start="4" markdown>

4. Recopier et compléter les lignes 2, 3 et 4 du code de la fonction `valeur_stock` ci-après.

    ```python linenums="1"
    def valeur_stock(effectif):
        valeur_totale = ...
        for longueur in ... :
            valeur_totale = valeur_totale + ...
        return valeur_totale
    ```

    //// html | div.reponse
    ```python linenums="2"
        valeur_totale = 0
        for longueur in effectif:
            valeur_totale = valeur_totale + effectif[longueur] * prix[longueur]
    ```
    ////

</div>

Un camion apporte de nouvelles planches à la scierie. Le stock de la scierie est donc modifié.

<div class="sl-steps" start="5" markdown>

5. Écrire une fonction `mise_a_jour` qui prend en paramètre l’effectif du stock déjà présent dans la scierie nommé `effectif` et l’effectif du stock contenu dans le camion nommé `autre_effectif` et qui met à jour le dictionnaire `effectif`.

    Par exemple,

    ```python
    effectif = {1: 3, 5: 5}
    # le camion apporte deux planches de longueur 1
    # et deux planches de longueur 2 :
    autre_effectif = {1: 2, 2: 2}
    mise_a_jour(effectif, autre_effectif)
    # L'expression effectif == {1: 5, 2: 2, 5: 5}
    # vaut alors True.
    ```

    //// html | div.reponse
    ```python
    def mise_a_jour(effectif, autre_effectif):
        for longueur in autre_effectif:
            if longueur in effectif:
                effectif[longueur] = effectif[longueur] + autre_effectif[longueur]
            else:
                effectif[longueur] = autre_effectif[longueur]
    ```
    ////

</div>

Un client achète une planche et on a déjà vérifié qu’il y avait bien une planche de cette longueur dans le stock de la scierie. On souhaite actualiser le dictionnaire représentant le stock à l’aide d’une fonction Python `vendre`.

<div class="sl-steps" start="6" markdown>

6. Écrire une fonction `vendre` qui prend en paramètre l’effectif du stock nommé `effectif` et une longueur de planche nommée `longueur` et qui modifie le dictionnaire `effectif` en conséquence. Si le stock de planches de cette longueur devient nul, l’association devra être supprimée du dictionnaire `effectif`. On pourra utiliser `#!py del d[c]` qui supprime la clé `c` du dictionnaire `d`.

    Par exemple&nbsp;:

    ```python
    effectif = {1: 3, 5: 1}
    longueur = 1
    vendre(effectif, longueur)
    # L'expression effectif == {1: 2, 5: 1} vaut alors True
    longueur = 5
    vendre(effectif, longueur)
    # L'expression effectif == {1: 2} vaut alors True
    ```

    //// html | div.reponse
    ```python
    def vendre(effectif, longueur):
        effectif[longueur] = effectif[longueur] - 1
        if effectif[longueur] == 0:
            del effectif[longueur]
    ```
    ////

</div>

### Partie B

On réalise qu’on peut parfois augmenter la valeur d’une planche en la découpant en planches plus petites (toujours de longueurs entières) et en vendant séparément les morceaux obtenus.

On cherche donc à déterminer la valeur maximale que peut rapporter une planche à l’entreprise, éventuellement en la découpant.

On remarque que&nbsp;:

* on ne peut pas découper une planche de 1&nbsp;m&nbsp;: sa valeur maximale est donc 1&nbsp;€&nbsp;;
* une planche 2&nbsp;m peut être vendue entière pour 5&nbsp;€ ou en deux planches de 1&nbsp;m pour 1 + 1 = 2&nbsp;€&nbsp;: il vaut donc mieux ne pas la découper&nbsp;;
* une planche de 3&nbsp;m peut être vendue entière pour 8&nbsp;€ ou en une planche de 2&nbsp;m et une planche de 1&nbsp;m pour 1 + 5 = 6&nbsp;€ ou en trois planches de 1&nbsp;m pour 1 + 1 + 1 = 3&nbsp;€&nbsp;: il vaut donc mieux ne pas la découper.

<div class="sl-steps" start="7" markdown>

7. Déterminer, en justifiant, la valeur maximale que peut rapporter une planche de 4&nbsp;m.

    //// html | div.reponse
    On examine toutes les découpes possibles&nbsp;:

    /// html | div.center-table
    | Découpe | Valeur |
    |:---:|:---:|
    | 4 | 9 |
    | 3 + 1 | 8 + 1 = 9 |
    | 2 + 2 | 5 + 5 = 10 |
    | 2 + 1 + 1 | 5 + 1 + 1 = 7 |
    | 1 + 1 + 1 + 1 | 4 |
    ///

    La valeur maximale est **10&nbsp;€**, en coupant la planche en deux planches de 2&nbsp;m.
    ////

</div>

On note `valmax(n)` la valeur maximale d’une planche de longueur `n` mètres pour `n` compris entre 1&nbsp;m et 10&nbsp;m en optimisant sa découpe et on propose la formule récursive ci-dessous.

* Si $n \leq 3$, `valmax(n) = prix[n]`.
* Sinon, `valmax(n) = max(prix[n], prix[n-1] + valmax(1), prix[n-2] + valmax(2), ... , prix[1] + valmax(n-1))`.

<div class="sl-steps" start="8" markdown>

8. Expliquer le cas d’arrêt de cette formule récursive.

    //// html | div.reponse
    Pour $n \leq 3$, on a vérifié ci-dessus qu’il vaut mieux ne pas découper la planche&nbsp;: sa valeur maximale est directement `prix[n]`, sans appel récursif. Comme les appels récursifs portent sur des longueurs strictement plus petites que $n$, on finit toujours par atteindre ce cas.
    ////

9. Recopier et compléter les quatre lignes ci-dessous.

    ```text
    valmax(1) = prix[...] = ...
    valmax(2) = ... = ...
    valmax(3) = ... = ...
    valmax(4) = max(prix[...], prix[...] + ... ,
     prix[...] + ... , prix[...] + ...) = ...
    ```

    //// html | div.reponse
    ```text
    valmax(1) = prix[1] = 1
    valmax(2) = prix[2] = 5
    valmax(3) = prix[3] = 8
    valmax(4) = max(prix[4], prix[3] + valmax(1),
     prix[2] + valmax(2), prix[1] + valmax(3)) = max(9, 9, 10, 9) = 10
    ```
    ////

10. Expliquer pourquoi, si $n \geq 4$, on a bien&nbsp;: `valmax(n) = max(prix[n], prix[n-1] + valmax(1), prix[n-2] + valmax(2), ... , prix[1] + valmax(n-1))`

    //// html | div.reponse
    Considérons une découpe optimale d’une planche de longueur $n$&nbsp;:

    * soit la planche n’est pas découpée et elle rapporte `prix[n]`&nbsp;;
    * soit elle est découpée&nbsp;: on isole un morceau de longueur $n - k$ (avec $1 \leq k \leq n-1$), vendu `prix[n-k]`, et le reste, de longueur $k$, doit lui-même être découpé de façon optimale, ce qui rapporte au mieux `valmax(k)`.

    Toutes les découpes possibles sont couvertes par ces cas&nbsp;: le maximum de toutes ces valeurs est donc bien la valeur maximale de la planche.
    ////

</div>

On souhaite disposer de la fonction `valmax` qui prend en paramètre un entier `n` et qui renvoie la valeur maximale obtenue pour une planche de longueur `n` selon les prix de la variable globale `prix`.

<div class="sl-steps" start="11" markdown>

11. Recopier et compléter les lignes 2 à 7 du code de la fonction `valmax` ci-après.

    ```python linenums="1"
    def valmax(n):
        if ... :
            ...
        else:
            maximum = prix[n]
            for longueur in range(1, ...):
                maximum = max(maximum, ... + ...)
            return maximum
    ```

    //// html | div.reponse
    ```python linenums="1"
    def valmax(n):
        if n <= 3:
            return prix[n]
        else:
            maximum = prix[n]
            for longueur in range(1, n):
                maximum = max(maximum, prix[n - longueur] + valmax(longueur))
            return maximum
    ```
    ////

12. Expliquer pourquoi l’appel de `valmax(7)` effectuera deux appels de `valmax(5)`.

    //// html | div.reponse
    `valmax(7)` appelle `valmax(1)`, …, `valmax(6)`&nbsp;: c’est un premier appel de `valmax(5)`. Puis `valmax(6)` appelle à son tour `valmax(1)`, …, `valmax(5)`&nbsp;: c’est un second appel. Aucun autre appel ne porte sur une longueur supérieure à 5, donc il n’y en a pas d’autre. Le même calcul est fait deux fois&nbsp;: c’est le signe de calculs redondants.
    ////

</div>

### Partie C

Pour éviter les calculs redondants, on décide d’utiliser la programmation dynamique et de mémoriser les résultats de ces calculs au fur et à mesure qu’on les obtient dans un tableau `memo` (type `list` en Python).

On déclare et initialise la variable globale `memo` comme suit.

```python
memo = [0, 1, 5, 8, -1, -1, -1, -1, -1, -1, -1]
```

Il faut maintenant coder la fonction `valmax_dynamique` de paramètre `n`, la longueur de la planche (en mètre) dont on cherche la valeur maximale, de façon à ce que&nbsp;:

* si `memo[n]` ne vaut pas -1 alors la valeur maximale a déjà été mémorisée et `memo[n]` vaut cette valeur maximale donc on la renvoie&nbsp;;
* sinon&nbsp;:
    * on calcule la valeur maximale en utilisant les appels récursifs&nbsp;;
    * on affecte à `memo[n]` la valeur maximale obtenue.

<div class="sl-steps" start="13" markdown>

13. Recopier et compléter les lignes 2 à 8 du code de la fonction ci-après.

    ```python linenums="1"
    def valmax_dynamique(n):
        if ... :
            ...
        else:
            maximum = prix[n]
            for longueur in range(1, ...):
                maximum = max(maximum, ... + ...)
            memo[n] ...
            return maximum
    ```

    //// html | div.reponse
    ```python linenums="1"
    def valmax_dynamique(n):
        if memo[n] != -1:
            return memo[n]
        else:
            maximum = prix[n]
            for longueur in range(1, n):
                maximum = max(maximum, prix[n - longueur] + valmax_dynamique(longueur))
            memo[n] = maximum
            return maximum
    ```
    ////

14. Donner en justifiant le nombre d’appels récursifs effectués par l’appel de `valmax_dynamique(6)`, après l’exécution de `valmax_dynamique(5)`.

    //// html | div.reponse
    Après `valmax_dynamique(5)`, les valeurs `memo[1]` à `memo[5]` sont connues. L’appel `valmax_dynamique(6)` exécute la boucle pour `longueur` allant de 1 à 5&nbsp;: il fait **5 appels récursifs**, `valmax_dynamique(1)` à `valmax_dynamique(5)`, qui renvoient chacun immédiatement la valeur mémorisée sans nouvel appel.
    ////

15. Expliquer ce qui se serait passé si on avait initialisé la variable `memo` avec uniquement des valeurs égales à -1.

    //// html | div.reponse
    Le résultat aurait été le même. Pour `n = 1`, la boucle `#!py for longueur in range(1, 1)` ne s’exécute pas&nbsp;: la fonction renvoie `prix[1]` et le mémorise, sans appel récursif. Les valeurs pour 2 et 3 auraient ensuite été calculées (et mémorisées) par la formule générale, qui donne bien `prix[2]` et `prix[3]`. On aurait simplement fait quelques calculs de plus lors des premiers appels. La récursivité se termine toujours, puisque chaque appel porte sur une longueur plus petite et que l’appel pour 1 n’en fait aucun.
    ////

</div>

On rappelle que, pour gérer son stock, la scierie utilise un dictionnaire `effectif` qui associe à chaque longueur de planche en mètre présente dans le stock son effectif dans le stock. De plus on suppose que la variable `memo` vient d’être initialisée comme suit.

```python
memo = [0, 1, 5, 8, -1, -1, -1, -1, -1, -1, -1]
```

<div class="sl-steps" start="16" markdown>

16. Écrire une fonction `valeur_max_stock` qui prend en paramètre un dictionnaire `effectif` et qui renvoie la valeur maximale en euro que peut rapporter le stock à l’entreprise en optimisant le découpage de chaque planche afin qu’elle rapporte le maximum.

    //// html | div.reponse
    ```python
    def valeur_max_stock(effectif):
        total = 0
        for longueur in effectif:
            total = total + effectif[longueur] * valmax_dynamique(longueur)
        return total
    ```

    Grâce à `memo`, la valeur maximale de chaque longueur n’est calculée qu’une seule fois.
    ////

</div>
