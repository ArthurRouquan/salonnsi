---
hide:
  - navigation
---

[:lucide-arrow-left: Retour aux sujets](../index.md#sujets-2024){ .retour }

# Sujet 2024 Métropole Jour 1 (remplacement)

/// html | div.pdf-links
[:lucide-file-down: Sujet complet](../pdfs/24-NSIJ1ME3.pdf){ download="24-NSIJ1ME3.pdf" }
[:lucide-file-down: Exercice 1](../pdfs/24-NSIJ1ME3-1.pdf){ download="24-NSIJ1ME3-1.pdf" }
[:lucide-file-down: Exercice 2](../pdfs/24-NSIJ1ME3-2.pdf){ download="24-NSIJ1ME3-2.pdf" }
[:lucide-file-down: Exercice 3](../pdfs/24-NSIJ1ME3-3.pdf){ download="24-NSIJ1ME3-3.pdf" }
///


## Exercice 1 – Location de voitures

*Cet exercice porte sur la programmation Python, les bases de données relationnelles et les requêtes SQL.*

En particulier, les mots-clés suivants peuvent être utilisés&nbsp;: `SELECT`, `CREATE TABLE`, `FROM`, `WHERE`, `JOIN ON`, `INSERT INTO`, `VALUES`, `UPDATE`, `SET`, `COUNT`, `DELETE`, `DISTINCT`, `AND`, `OR`, `AS`.

### Partie A

Dans cette partie, on utilise une base de données relationnelle.

Une entreprise de location de voitures propose à ses clients la possibilité de rapporter le véhicule dans une autre agence. Les informations correspondantes sont rangées dans une base de données. Voici les extraits de deux tables utilisées.

<div class="center-table" markdown>

| Agence     | Ville    | CP    | Departement   | Adresse                | Telephone  |
|:-----------|:---------|:-----:|:--------------|:-----------------------|:----------:|
| Licorne    | Paris    | 75001 | Paris         | 123 Rue de la Révolution | 0123456789 |
| Le Carosse | Paris    | 75001 | Paris         | 456 Virtual Street     | 0156789012 |
| Vroum      | Lyon     | 69001 | Rhône         | 789 Virtual Lane       | 0456789034 |
| Rapide     | Toulouse | 31000 | Haute Garonne | 321 Virtual Avenue     | 0567890123 |
| Deep Place | Bordeaux | 33000 | Gironde       | 987 Virtual Road       | 0567890145 |

</div>
/// caption
Agences
///

<div class="center-table" markdown>

| id_voiture | marque  | modele  | kilometrage | nombre_places | type     | carburant  |
|:----------:|:--------|:--------|:-----------:|:-------------:|:---------|:-----------|
| 1          | Renault | Clio    | 64022       | 5             | Berline  | Essence    |
| 2          | Renault | Clio    | 50350       | 5             | Berline  | Essence    |
| 3          | Dacia   | Sandero | 62031       | 5             | Berline  | Essence    |
| 4          | Dacia   | Sandero | 58955       | 5             | Berline  | Essence    |
| 5          | Dacia   | Sandero | 65779       | 5             | Berline  | Essence    |
| 6          | Dacia   | Sandero | 56253       | 5             | Berline  | Essence    |
| 7          | Renault | Clio    | 49660       | 5             | Berline  | Essence    |
| 8          | Fiat    | 500     | 2545        | 4             | Citadine | Electrique |
| 9          | Fiat    | 500     | 1953        | 4             | Citadine | Electrique |
| 10         | Fiat    | 500     | 549         | 4             | Citadine | Electrique |

</div>
/// caption
Voitures
///

<div class="sl-steps" markdown>

1. Donner pour la table `Agences` un type possible pour l’attribut `CP` qui indique le code postal.

    //// html | div.reponse
    Une chaîne de caractères de longueur 5, par exemple `CHAR(5)` ou `VARCHAR(5)`. Un code postal n’est pas un nombre sur lequel on calcule, et le type texte conserve le zéro initial de codes comme `01000`. Le type `INT` est néanmoins accepté pour les codes de l’extrait.
    ////

</div>

La fonction `COUNT` permet de compter le nombre d’enregistrements et le mot-clé `DISTINCT` permet de ne pas prendre en compte les doublons.

<div class="sl-steps" start="2" markdown>

1. Donner le résultat de la requête suivante pour les extraits des tables données&nbsp;:

    ```sql
    SELECT COUNT(DISTINCT 'Telephone')
    FROM 'Agences';
    ```

    //// html | div.reponse
    La requête compte les numéros de téléphone distincts de la table `Agences`&nbsp;: les cinq numéros sont différents, le résultat attendu est donc **5**.

    Remarque&nbsp;: en toute rigueur, `'Telephone'` entre apostrophes désigne une chaîne de caractères constante, et non l’attribut&nbsp;; la requête renverrait alors 1. Il faudrait écrire `SELECT COUNT(DISTINCT Telephone) FROM Agences;`.
    ////

1. Expliquer à quelle condition l’attribut `Telephone` pourrait servir de clé primaire pour la table `Agences`.

    //// html | div.reponse
    Il faudrait que chaque agence ait un numéro de téléphone **différent** de celui des autres (unicité) et toujours renseigné, et que cela reste vrai à l’avenir. Deux agences ne doivent donc jamais partager le même numéro.
    ////

</div>

Certaines agences ont décidé de partager un même standard téléphonique. On ajoute à la table `Agences` l’attribut `id_agence` qui est utilisé comme clé primaire. Voici la nouvelle table obtenue&nbsp;:

<div class="center-table" markdown>

| id_agence | Agence     | Ville    | CP    | Departement   | Adresse                  | Telephone  |
|:---------:|:-----------|:---------|:-----:|:--------------|:-------------------------|:----------:|
| 1         | Licorne    | Paris    | 75001 | Paris         | 123 Rue de la Révolution | 0123456789 |
| 2         | Le Carosse | Paris    | 75001 | Paris         | 456 Virtual Street       | 0123456789 |
| 3         | Vroum      | Lyon     | 69001 | Rhône         | 789 Virtual Lane         | 0456789034 |
| 4         | Rapide     | Toulouse | 31000 | Haute Garonne | 321 Virtual Avenue       | 0567890123 |
| 5         | Deep Place | Bordeaux | 33000 | Gironde       | 987 Virtual Road         | 0567890145 |

</div>
/// caption
Agences
///

Nous souhaitons créer une table `couple_voitures_agences` qui permettra d’associer la table `Agences` à la table `Voitures`. On précise que la table `Voitures` a pour clé primaire `id_voiture`.

<div class="sl-steps" start="4" markdown>

1. Décrire les attributs de cette nouvelle table&nbsp;; une clé primaire sera soulignée et une clé étrangère commencera par un dièse (#).

    //// html | div.reponse
    couple_voitures_agences(<u>id</u>, #id_agence, #id_voiture)

    * `id`&nbsp;: entier, clé primaire&nbsp;;
    * `id_agence`&nbsp;: entier, clé étrangère qui référence `Agences.id_agence`&nbsp;;
    * `id_voiture`&nbsp;: entier, clé étrangère qui référence `Voitures.id_voiture`.

    (Ce sont les attributs utilisés dans l’exemple de la partie B.)
    ////

1. Écrire une requête qui permet d’enregistrer dans la table `couple_voitures_agences` le fait que le véhicule 2 est associé à l’agence Deep Place.

    //// html | div.reponse
    L’agence Deep Place a l’identifiant 5&nbsp;:

    ```sql
    INSERT INTO couple_voitures_agences (id_agence, id_voiture)
    VALUES (5, 2);
    ```

    (si `id` n’est pas auto-incrémenté, on donne aussi une valeur d’`id` non encore utilisée, par exemple `VALUES (1, 5, 2)`).
    ////

1. Écrire une requête qui permet d’actualiser la table pour indiquer que le véhicule 2 se trouve maintenant à l’agence Le Carrosse.

    //// html | div.reponse
    L’agence Le Carosse a l’identifiant 2&nbsp;:

    ```sql
    UPDATE couple_voitures_agences
    SET id_agence = 2
    WHERE id_voiture = 2;
    ```
    ////

1. Écrire une requête qui permet d’afficher le type, la marque et le nom de l’agence pour l’ensemble des véhicules.

    //// html | div.reponse
    ```sql
    SELECT Voitures.type, Voitures.marque, Agences.Agence
    FROM Voitures
    JOIN couple_voitures_agences ON Voitures.id_voiture = couple_voitures_agences.id_voiture
    JOIN Agences ON couple_voitures_agences.id_agence = Agences.id_agence;
    ```
    ////

</div>

### Partie B

Pour cette seconde partie, on admet que pour chacune des trois tables, la clé primaire est auto-incrémentée. On utilise par la suite la programmation en Python.

On dispose de la fonction `execute_requete_insert`&nbsp;:

```python linenums="1"
def execute_requete_insert(requete):
    """
    Exécute la requête d'insertion passée en paramètre.
    Paramètre :
    - requete : STR, la chaîne formatée de la requête
    Résultat :
    - BOOL, booléen de contrôle : Vrai si la requête s'est bien passée, Faux sinon
    """
    ...
```

Exemple d’utilisation&nbsp;:

```pycon
>>> execute_requete_insert('INSERT INTO couple_voitures_agences (id, id_agence, id_voiture) VALUES (9, 3, 3)')
True
```

On souhaite disposer d’une fonction Python qui insère un nouveau véhicule dans une agence. Cette fonction prend en paramètres les valeurs des attributs de la voiture à insérer et l’entier `id_agence`. Elle renvoie un booléen de contrôle.

```python
def insert_voiture(liste_valeurs, id_agence):
    ...
```

Exemple d’utilisation pour une Fiat dans l’agence Vroum&nbsp;:

```pycon
>>> insert_voiture(('Fiat', '500', 18, 4, 'Citadine', 'Electrique'), 3)
True
```

<div class="sl-steps" start="8" markdown>

1. Écrire en Python la fonction `insert_voiture`.

    //// html | div.reponse
    Il faut deux insertions&nbsp;: la voiture dans `Voitures` (son identifiant est attribué automatiquement), puis le couple (agence, voiture) dans `couple_voitures_agences`. Comme on ne connaît pas l’identifiant attribué, on le récupère par une sous-requête&nbsp;: c’est le plus grand identifiant de la table.

    ```python
    def insert_voiture(liste_valeurs, id_agence):
        marque, modele, kilometrage, places, type_v, carburant = liste_valeurs
        requete1 = ("INSERT INTO Voitures (marque, modele, kilometrage, nombre_places, type, carburant) "
                    f"VALUES ('{marque}', '{modele}', {kilometrage}, {places}, '{type_v}', '{carburant}')")
        if not execute_requete_insert(requete1):
            return False
        requete2 = ("INSERT INTO couple_voitures_agences (id_agence, id_voiture) "
                    f"VALUES ({id_agence}, (SELECT MAX(id_voiture) FROM Voitures))")
        return execute_requete_insert(requete2)
    ```
    ////

1. Préciser les conditions que doivent vérifier les paramètres transmis à cette fonction.

    //// html | div.reponse
    * `liste_valeurs` doit contenir exactement 6 valeurs, dans l’ordre des attributs (marque, modèle, kilométrage, nombre de places, type, carburant)&nbsp;;
    * les valeurs doivent avoir le bon type&nbsp;: chaînes pour la marque, le modèle, le type et le carburant&nbsp;; entiers positifs pour le kilométrage et le nombre de places&nbsp;;
    * les chaînes ne doivent pas contenir d’apostrophe, qui casserait la requête (risque d’injection SQL)&nbsp;;
    * `id_agence` doit être un entier correspondant à une agence **existante** dans la table `Agences`, sinon la contrainte de clé étrangère est violée.
    ////

</div>

## Exercice 2 – Réseau en fibre optique

*Cet exercice porte sur les réseaux, les protocoles de routage et les graphes.*

### Partie A

Le réseau informatique d’une société est constitué d’un ensemble de routeurs interconnectés à l’aide de fibres optiques.

La figure ci-dessous représente le schéma de ce réseau. Il est composé de deux réseaux locaux L1 et L2. Le réseau local L1 est relié au routeur R1 et le réseau local L2 est relié au routeur R9.

![](assets/24-NSIJ1ME3-2.1.svg){ .center-img }
/// caption
Figure 1. Réseau
///

Dans cette partie, les adresses IP sont composées de 4 octets, soit 32 bits. Elles sont notées X1.X2.X3.X4, où X1, X2, X3 et X4 sont les valeurs des 4 octets, converties en notation décimale. La notation X1.X2.X3.X4/n signifie que les n premiers bits de poids forts de l’adresse IP représentent la partie «&nbsp;réseau&nbsp;», les bits suivants représentent la partie «&nbsp;hôte&nbsp;».

Toutes les adresses des machines connectées à un réseau local ont la même partie réseau.

Le tableau suivant indique les adresses IPv4 des machines constituant le réseau de la société.

<div class="center-table" markdown>

| NOM | TYPE     | ADRESSE IPV4 |
|:---:|:--------:|:-------------|
| R1  | Routeur  | Interface 1&nbsp;: 192.168.1.1/24<br>Interface 2&nbsp;: 192.168.2.1/24<br>Interface 3&nbsp;: 192.168.3.1/24<br>Interface 4&nbsp;: 192.168.4.1/24<br>Interface 5&nbsp;: 192.168.5.1/24 |
| R2  | Routeur  | Interface 1&nbsp;: 192.168.2.2/24<br>Interface 2&nbsp;: 192.168.7.1/24<br>Interface 3&nbsp;: 192.168.8.1/24 |
| R3  | Routeur  | Interface 1&nbsp;: 192.168.3.2/24<br>Interface 2&nbsp;: 192.168.7.2/24<br>Interface 3&nbsp;: 192.168.9.1/24<br>Interface 4&nbsp;: 192.168.10.1/24 |
| R4  | Routeur  | Interface 1&nbsp;: 192.168.5.2/24<br>Interface 2&nbsp;: 192.168.6.1/24 |
| R5  | Routeur  | Interface 1&nbsp;: 192.168.8.2/24<br>Interface 2&nbsp;: 192.168.9.2/24<br>Interface 3&nbsp;: 192.168.11.1/24<br>Interface 4&nbsp;: 192.168.12.1/24 |
| R6  | Routeur  | Interface 1&nbsp;: 192.168.4.2/24<br>Interface 2&nbsp;: 192.168.6.2/24<br>Interface 3&nbsp;: 192.168.10.2/24<br>Interface 4&nbsp;: 192.168.11.2/24<br>Interface 5&nbsp;: 192.168.13.1/24<br>Interface 6&nbsp;: 192.168.14.1/24 |
| R7  | Routeur  | Interface 1&nbsp;: 192.168.12.2/24<br>Interface 2&nbsp;: 192.168.13.2/24<br>Interface 3&nbsp;: 192.168.15.1/24<br>Interface 4&nbsp;: 192.168.16.1/24 |
| R8  | Routeur  | Interface 1&nbsp;: 192.168.14.2/24<br>Interface 2&nbsp;: 192.168.15.2/24<br>Interface 3&nbsp;: 192.168.17.1/24 |
| R9  | Routeur  | Interface 1&nbsp;: 192.168.16.2/24<br>Interface 2&nbsp;: 192.168.17.2/24<br>Interface 3&nbsp;: 192.168.18.1/24 |
| P1  | Portable | 192.168.1.10 |
| P2  | Portable | Non fourni |
| P3  | Portable | Non fourni |
| P4  | Portable | Non fourni |

</div>

<div class="sl-steps" markdown>

1. En utilisant les adresses IP des différentes interfaces et des ordinateurs portables, en déduire une adresse possible pour le portable P2.

    //// html | div.reponse
    P2 est dans le réseau local L1, comme P1, relié à l’interface 1 de R1&nbsp;: `192.168.1.0/24`. Il faut une adresse de ce réseau qui ne soit ni l’adresse réseau (`.0`), ni celle de broadcast (`.255`), ni une adresse déjà utilisée (`.1` pour R1, `.10` pour P1). Par exemple&nbsp;: `192.168.1.11`.
    ////

1. Donner l’adresse du réseau local L2 ainsi que le nombre d’adresses possibles pour les ordinateurs portables P3 et P4.

    //// html | div.reponse
    L2 est relié à l’interface 3 de R9 (`192.168.18.1/24`)&nbsp;: son adresse réseau est **`192.168.18.0/24`**.

    Avec 8 bits pour la partie hôte, il y a $2^8 = 256$ adresses, moins l’adresse du réseau et celle de broadcast, soit 254 adresses de machines. L’une est déjà prise par l’interface de R9&nbsp;: il reste **253** adresses possibles pour P3 et P4.
    ////

</div>

### Partie B

Le graphe G, représenté ci-dessous, schématise l’architecture du réseau de la société. Les sommets représentent les routeurs et les arêtes représentent les liaisons.

![](assets/24-NSIJ1ME3-2.2.svg){ .center-img }
/// caption
Figure 2. Graphe non pondéré
///

<div class="sl-steps" start="3" markdown>

1. Donner l’implémentation Python des listes d’adjacence de ce graphe à l’aide d’un dictionnaire dont les clés sont les sommets et les valeurs la liste des sommets adjacents du sommet clé. On nomme `G` ce dictionnaire.

    Afin de faciliter la notation, on s’autorise à écrire chaque couple clé/valeur sur une nouvelle ligne.

    //// html | div.reponse
    ```python
    G = {'R1': ['R2', 'R3', 'R4', 'R6'],
         'R2': ['R1', 'R3', 'R5'],
         'R3': ['R1', 'R2', 'R5', 'R6'],
         'R4': ['R1', 'R6'],
         'R5': ['R2', 'R3', 'R6', 'R7'],
         'R6': ['R1', 'R3', 'R4', 'R5', 'R7', 'R8'],
         'R7': ['R5', 'R6', 'R8', 'R9'],
         'R8': ['R6', 'R7', 'R9'],
         'R9': ['R7', 'R8']}
    ```
    ////

</div>

On suppose que le protocole de routage RIP est utilisé.

<div class="sl-steps" start="4" markdown>

1. Recopier et compléter, en rajoutant autant de lignes que nécessaire, la table de routage simplifiée suivante du routeur R1.

    /// html | div.center-table
    | Destination | Suivant | Nombre de sauts |
    |:------------|:--------|:---------------:|
    | R2          | R2      | 1               |
    | R3          |         |                 |
    ///

    //// html | div.reponse
    /// html | div.center-table
    | Destination | Suivant | Nombre de sauts |
    |:------------|:--------|:---------------:|
    | R2          | R2      | 1               |
    | R3          | R3      | 1               |
    | R4          | R4      | 1               |
    | R5          | R2 (ou R3) | 2            |
    | R6          | R6      | 1               |
    | R7          | R6      | 2               |
    | R8          | R6      | 2               |
    | R9          | R6      | 3               |
    ///
    ////

</div>

L’ordinateur P1 envoie un paquet de données à l’ordinateur P3.

<div class="sl-steps" start="5" markdown>

1. Donner l’un des chemins empruntés par le paquet ainsi que le nombre de sauts.

    //// html | div.reponse
    P1 → S1 → **R1 → R6 → R7 → R9** → S2 → P3 (ou R1 → R6 → R8 → R9)&nbsp;: 3 sauts entre R1 et R9, conformément à la table de routage (4 routeurs traversés).
    ////

</div>

La société doit vérifier l’état physique de la fibre optique installée sur le réseau. Un robot inspecte toute la longueur de la fibre optique afin de s’assurer qu’elle ne présente pas de détérioration apparente.

On appelle `M` la matrice d’adjacence du graphe de la figure 2. Les sommets sont rangés par ordre croissant des numéros des routeurs (R1, R2, …, R9).

<div class="sl-steps" start="6" markdown>

1. Donner l’écriture en Python de cette matrice d’adjacence sous la forme d’une liste de listes.

    //// html | div.reponse
    ```python
    #     R1 R2 R3 R4 R5 R6 R7 R8 R9
    M = [[0, 1, 1, 1, 0, 1, 0, 0, 0],   # R1
         [1, 0, 1, 0, 1, 0, 0, 0, 0],   # R2
         [1, 1, 0, 0, 1, 1, 0, 0, 0],   # R3
         [1, 0, 0, 0, 0, 1, 0, 0, 0],   # R4
         [0, 1, 1, 0, 0, 1, 1, 0, 0],   # R5
         [1, 0, 1, 1, 1, 0, 1, 1, 0],   # R6
         [0, 0, 0, 0, 1, 1, 0, 1, 1],   # R7
         [0, 0, 0, 0, 0, 1, 1, 0, 1],   # R8
         [0, 0, 0, 0, 0, 0, 1, 1, 0]]   # R9
    ```
    ////

</div>

Le degré d’un sommet est le nombre d’arêtes dont ce sommet est une extrémité.

<div class="sl-steps" start="7" markdown>

1. Recopier et compléter les lignes 3, 5 et 6 de la fonction `degre` qui prend en paramètre la matrice d’adjacence d’un graphe donné sous forme d’une liste de listes et qui renvoie la liste des degrés de tous les sommets du graphe rangés dans le même ordre que les sommets de la matrice d’adjacence.

    ```python linenums="1"
    def degre(MATRICE):
        d = []
        for ... in ...:
            cpt = 0
            for ... in ...:
                cpt = cpt +...
            d.append(cpt)
        return d
    ```

    //// html | div.reponse
    Le degré d’un sommet est la somme des coefficients de sa ligne&nbsp;:

    ```python linenums="1" hl_lines="3 5 6"
    def degre(MATRICE):
        d = []
        for ligne in MATRICE:
            cpt = 0
            for valeur in ligne:
                cpt = cpt + valeur
            d.append(cpt)
        return d
    ```
    ////

1. Donner la liste renvoyée par `degre(M)`.

    //// html | div.reponse
    `[4, 3, 4, 2, 4, 6, 4, 3, 2]`
    ////

</div>

On appelle chaîne eulérienne d’un graphe non orienté un chemin qui passe une et une seule fois par toutes les arêtes du graphe. Un graphe connexe admet une chaîne eulérienne si et seulement si le graphe possède, au plus, deux sommets de degré impair.

<div class="sl-steps" start="9" markdown>

1. En utilisant le résultat de la question précédente et en admettant que le graphe est connexe, indiquer si le robot peut parcourir l’ensemble du réseau en suivant les fibres optiques et en empruntant chaque fibre optique une et une seule fois.

    //// html | div.reponse
    Seuls deux sommets sont de degré impair&nbsp;: R2 et R8 (degré 3). Le graphe étant connexe, il admet une chaîne eulérienne. Le robot **peut** donc inspecter chaque fibre une et une seule fois, à condition de partir de R2 et d’arriver en R8, ou l’inverse.
    ////

</div>

### Partie C

Le poids sur chaque arête représente la bande passante en megabits par seconde (Mb/s) de chaque liaison.

![](assets/24-NSIJ1ME3-2.3.svg){ .center-img }
/// caption
Figure 3. Graphe pondéré
///

Dans cette partie, on utilise le protocole de routage OSPF. Pour calculer le coût d’une liaison, on utilise la formule&nbsp;:

$$C = \frac{10^8}{BP}$$

où $BP$ est la bande passante en bits par seconde.

<div class="sl-steps" start="10" markdown>

1. Déterminer la route qui sera empruntée par le paquet pour aller de l’ordinateur P1 à l’ordinateur P3. Préciser le coût de ce trajet.

    //// html | div.reponse
    Coûts des liaisons&nbsp;: 100 Mb/s → $\dfrac{10^8}{10^8} = 1$&nbsp;; 50 Mb/s → 2&nbsp;; 10 Mb/s → 10.

    Avec l’algorithme de Dijkstra depuis R1&nbsp;: R2 à 1, R3 et R4 à 2, R5 à 2 (par R2), R6 à 3 (par R2, R5), R7 à 4 (par R6), R9 à 6 (par R7).

    La route empruntée est **R1 → R2 → R5 → R6 → R7 → R9**, de coût $1 + 1 + 1 + 1 + 2 = 6$. Les autres routes coûtent au moins 7 (par exemple R1 → R3 → R6 → R7 → R9).
    ////

</div>

## Exercice 3 – Numération maya

*Cet exercice porte sur les bases de numération, la structure de données PILE et la POO.*

La civilisation *Maya* est une ancienne civilisation de Mésoamérique principalement connue pour ses avancées dans les domaines de l’écriture, de l’art, de l’architecture, de l’agriculture, des mathématiques et de l’astronomie.

La numération *Maya* est une numération positionnelle de base 20 (dite vigésimale) utilisant trois symboles pour former les “chiffres”&nbsp;:

* une coquille pour le zéro,
* un point pour l’unité,
* un trait pour la valeur 5.

Les “chiffres” sont les suivants. Ils utilisent une numération additive&nbsp;:

![](assets/24-NSIJ1ME3-3.1.svg){ .center-img }
/// caption
Figure 1. Table des “chiffres” et valeurs correspondantes (source&nbsp;: Wikipédia)
///

Dans une version simplifiée de ce système, l’écriture d’un nombre se fait par empilement de “chiffres”. Chaque étage correspond à un chiffre de poids 20 fois supérieur au poids du chiffre de l’étage inférieur.

Ainsi la valeur du chiffre de l’étage le plus bas est multipliée par $20^0$ soit 1, du second étage par $20^1$, du troisième étage par $20^2$, et ainsi de suite.

Exemple&nbsp;: la représentation *Maya* de l’entier 407 est la suivante.

![](assets/24-NSIJ1ME3-3.2.svg){ .center-img }

<div class="sl-steps" markdown>

1. Compléter le tableau donné en annexe à rendre avec la copie.

    ![](assets/24-NSIJ1ME3-3.4.svg){ .center-img }
    /// caption
    Annexe – Exercice 3, question 1
    ///

    //// html | div.reponse
    ![](assets/24-NSIJ1ME3-3.4C.svg){ .center-img }
    ////

1. Justifier que l’écriture *Maya* de l’entier 3435 est&nbsp;:

    ![](assets/24-NSIJ1ME3-3.3.svg){ .center-img }
    /// caption
    Figure 2. Ecriture *Maya* de l’entier 3435
    ///

    //// html | div.reponse
    On décompose 3435 en base 20&nbsp;:

    * $3435 = 171 \times 20 + 15$&nbsp;;
    * $171 = 8 \times 20 + 11$&nbsp;;
    * $8 = 0 \times 20 + 8$.

    Donc $3435 = 8 \times 20^2 + 11 \times 20 + 15$. Les chiffres, de l’étage du haut vers celui du bas, sont 8 (trois points et un trait), 11 (un point et deux traits) et 15 (trois traits), ce qui correspond à la figure. On le vérifie avec le tableau de la question 1&nbsp;: $3200 + 220 + 15 = 3435$.
    ////

</div>

On **modélise l’écriture d’un entier** dans sa représentation *Maya* par une pile formée de listes. Chacune de ces listes est composée de trois entiers et modélise le “chiffre” d’un étage&nbsp;:

* le premier entier vaut 0 ou 1 suivant s’il y a ou non une coquille&nbsp;;
* le deuxième représente le nombre de points&nbsp;;
* le troisième représente le nombre de traits.

Ainsi, la modélisation *Maya* de l’entier 3435 est `[[0, 0, 3], [0, 1, 2], [0, 3, 1]]` et celle de l’entier 407 est `[[0, 2, 1], [1, 0, 0], [0, 1, 0]]`.

Le sommet de la pile se situe en fin de liste.

On dispose de la classe suivante&nbsp;:

```python linenums="1"
class Maya:
    def __init__(self):
        self.nombre = []

    def ajouter(self, chiffre):
        """ chiffre est une liste de longueur 3.
        La méthode empile le chiffre au sommet de la pile """
        self.nombre.append(chiffre)

    def retirer(self):
        """ depile et renvoie le chiffre qui etait au sommet de
            la pile """
        if not self.estVide():
            return self.nombre.pop()

    def estVide(self):
        return self.nombre == []

    def nbEtages(self) :
        """ renvoie le nombre de chiffres de la pile """
        ...

    def MayaToDec(self):
        """ renvoie le nombre entier correspondant a la
        modelisation Maya de l’instance courante """
        coeff = 20**...
        ch_Dec = 0
        while ... :
            ch_Maya = ...
            ch_Dec = ch_Dec + (valeurChiffre(ch_Maya)) * coeff
            coeff = ...
        return ch_Dec

    def multiplie(self):
        """ renvoie le resultat de la multiplication par 20 d’un
        nombre en modelisation Maya. """
        ...

    def somme(self, maya2):
        """ ajoute maya2 à l’instance courante et renvoie le
        resultat en modelisation Maya """
        if self.nbEtages() == maya2.nbEtages()
        ...
```

<div class="sl-steps" start="3" markdown>

1. Écrire une suite d’instructions permettant de créer une instance, nommée `M`, de la classe `Maya` qui modélise le nombre entier 3435.

    //// html | div.reponse
    On empile les chiffres de l’étage du bas (unités) vers celui du haut&nbsp;:

    ```python
    M = Maya()
    M.ajouter([0, 0, 3])
    M.ajouter([0, 1, 2])
    M.ajouter([0, 3, 1])
    ```
    ////

1. Écrire la méthode `nbEtages` de la classe `Maya`. Celle-ci renvoie le nombre de “chiffres” utilisés pour écrire le nombre correspondant en écriture *Maya*.

    //// html | div.reponse
    ```python
        def nbEtages(self):
            """ renvoie le nombre de chiffres de la pile """
            return len(self.nombre)
    ```
    ////

</div>

#### De l’écriture *Maya* à l’écriture décimale

<div class="sl-steps" start="5" markdown>

1. Écrire une fonction `valeurChiffre` ayant pour paramètre une liste `L`. Celle-ci renvoie la valeur de l’entier associé à la liste `L = [c, p, t]` où `c` (de valeur 0 ou 1) indique la présence d’une coquille, `p` est le nombre de points et `t` le nombre de traits composant un “chiffre” *Maya*.

    Exemple&nbsp;:

    ```pycon
    >>> valeurChiffre([0, 2, 3])
    17
    >>> valeurChiffre([1, 0, 0])
    0
    ```

    //// html | div.reponse
    Un point vaut 1, un trait vaut 5 et la coquille vaut 0&nbsp;:

    ```python
    def valeurChiffre(L):
        return L[1] + 5 * L[2]
    ```
    ////

1. Recopier et compléter les lignes 2, 4, 5 et 7 de la méthode `MayaToDec` suivante de la classe `Maya`. Cette méthode renvoie la valeur de l’entier associé à l’objet `Maya`. On pourra utiliser les méthodes `estVide`, `nbEtages` et `retirer`.

    ```python linenums="1"
    def MayaToDec(self):
        coeff = 20**...
        ch_Dec = 0
        while ... :
            ch_Maya = ...
            ch_Dec = ch_Dec + (valeurChiffre(ch_Maya)) * coeff
            coeff = ...
        return ch_Dec
    ```

    //// html | div.reponse
    Le sommet de la pile est l’étage le plus haut, de poids $20^{\mathrm{nbEtages} - 1}$. On dépile donc du poids le plus fort au plus faible, en divisant le coefficient par 20 à chaque étape&nbsp;:

    ```python linenums="1" hl_lines="2 4 5 7"
    def MayaToDec(self):
        coeff = 20**(self.nbEtages() - 1)
        ch_Dec = 0
        while not self.estVide():
            ch_Maya = self.retirer()
            ch_Dec = ch_Dec + (valeurChiffre(ch_Maya)) * coeff
            coeff = coeff // 20
        return ch_Dec
    ```

    Attention, cette méthode vide la pile de l’instance.
    ////

</div>

#### De l’écriture décimale vers sa modélisation *Maya*

On considère que la fonction `DecToVige` est déjà écrite. Celle-ci prend en paramètre un entier `n` et renvoie la décomposition en base 20 de celui-ci sous la forme d’une liste $[a_0, a_1, \ldots, a_p]$ telle que&nbsp;:

$$n = a_0 \times 20^0 + a_1 \times 20^1 + a_2 \times 20^2 + \ldots + a_p \times 20^p$$

Exemple&nbsp;:

```pycon
>>> DecToVige(3435)
[15, 11, 8]
>>> DecToVige(407)
[7, 0, 1]
```

<div class="sl-steps" start="7" markdown>

1. Écrire la fonction `decompChiffre` qui prend en paramètre un entier `n` compris entre 0 et 19 et renvoie la liste `[c, p, t]` où `c` vaut 0 ou 1 et indique la présence ou non d’une coquille, `p` est le nombre de points et `t` le nombre de traits composant le “chiffre” *Maya* correspondant.

    Exemple&nbsp;:

    ```pycon
    >>> decompChiffre(17)
    [0, 2, 3]
    >>> decompChiffre(0)
    [1, 0, 0]
    ```

    //// html | div.reponse
    Le nombre de traits est le quotient de `n` par 5, le nombre de points est le reste&nbsp;:

    ```python
    def decompChiffre(n):
        if n == 0:
            return [1, 0, 0]
        return [0, n % 5, n // 5]
    ```
    ////

1. Écrire la fonction `DecToMaya` qui prend en paramètre un entier `n` et renvoie la modélisation *Maya* d’un objet `M` de la classe `Maya` correspondant.

    Exemple&nbsp;:

    ```pycon
    >>> DecToMaya(3435).nombre
    [[0, 0, 3], [0, 1, 2], [0, 3, 1]]
    >>> DecToMaya(407).nombre
    [[0, 2, 1], [1, 0, 0], [0, 1, 0]]
    ```

    //// html | div.reponse
    `DecToVige` donne les chiffres du poids faible au poids fort, c’est-à-dire dans l’ordre où il faut les empiler&nbsp;:

    ```python
    def DecToMaya(n):
        M = Maya()
        for a in DecToVige(n):
            M.ajouter(decompChiffre(a))
        return M
    ```
    ////

</div>

#### Opérations sur les nombres en modélisation *Maya*

On souhaite additionner des nombres directement à partir de leur modélisation *Maya*.

<div class="sl-steps" start="9" markdown>

1. Écrire la méthode `multiplie` de la classe `Maya` qui renvoie le résultat de la multiplication par 20 d’un nombre en modélisation *Maya*.

    Exemple&nbsp;:

    ```pycon
    >>> M = Maya()
    >>> M.ajouter([0 ,0, 3])
    >>> M.ajouter([0, 1, 2])
    >>> M.multiplie().nombre
    [[1, 0, 0], [0, 0, 3], [0, 1, 2]]
    ```

    //// html | div.reponse
    Comme multiplier par 10 en base 10, multiplier par 20 revient à décaler tous les chiffres d’un étage vers le haut et à placer un zéro (une coquille) à l’étage du bas&nbsp;:

    ```python
        def multiplie(self):
            resultat = Maya()
            resultat.ajouter([1, 0, 0])
            for chiffre in self.nombre:
                resultat.ajouter(chiffre)
            return resultat
    ```
    ////

</div>

On donne la fonction `mystere` suivante&nbsp;:

```python linenums="1"
def mystere(m1, m2, ret):
    c = 0
    p = (m1[1] + m2[1] + ret)%5
        if m1[1] + m2[1] + ret >= 5:
            ret = 1
        else:
            ret = 0
    t = (m1[2] + m2[2] + ret)%4
    if m1[2] + m2[2] + ret < 4:
        ret = 0
    else:
        ret = 1
    if (m1[0] == 0 and m2[0] == 1) or (p + t = 0 and ret == 1):
        c = 1
    return ([c, p, t], ret)
```

<div class="sl-steps" start="10" markdown>

1. Donner les résultats renvoyés par les deux appels suivants&nbsp;:

    * `mystere([0, 1, 1], [0, 3, 1], 0)`
    * `mystere([0, 1, 1], [0, 4, 2], 0)`

    //// html | div.reponse
    Le code comporte des erreurs de syntaxe (indentation des lignes 4 à 7, `=` au lieu de `==` à la ligne 13)&nbsp;; on raisonne sur le code corrigé.

    * `mystere([0, 1, 1], [0, 3, 1], 0)`&nbsp;: $p = 4 \% 5 = 4$ et `ret` vaut 0&nbsp;; $t = 2 \% 4 = 2$ et `ret` vaut 0&nbsp;; `c` vaut 0. Résultat&nbsp;: `([0, 4, 2], 0)`, soit $6 + 8 = 14$ sans retenue.
    * `mystere([0, 1, 1], [0, 4, 2], 0)`&nbsp;: $p = 5 \% 5 = 0$ et `ret` vaut 1&nbsp;; $t = (1 + 2 + 1) \% 4 = 0$ et `ret` vaut 1&nbsp;; comme $p + t = 0$ et `ret == 1`, `c` vaut 1. Résultat&nbsp;: `([1, 0, 0], 1)`, soit $6 + 14 = 20$&nbsp;: un zéro (coquille) et une retenue de 1 pour l’étage supérieur.

    La fonction additionne donc deux chiffres *Maya* et une retenue, et renvoie le chiffre obtenu ainsi que la nouvelle retenue.
    ////

1. Écrire une méthode `somme` de la classe `Maya` permettant d’ajouter à l’instance courante un autre nombre `maya2` de même taille en modélisation *Maya*.

    //// html | div.reponse
    On additionne les chiffres étage par étage, du bas (indice 0) vers le haut, en propageant la retenue. Une retenue finale donne un étage supplémentaire valant 1&nbsp;:

    ```python
        def somme(self, maya2):
            """ ajoute maya2 à l’instance courante et renvoie le
            resultat en modelisation Maya """
            if self.nbEtages() == maya2.nbEtages():
                resultat = Maya()
                ret = 0
                for i in range(self.nbEtages()):
                    chiffre, ret = mystere(self.nombre[i], maya2.nombre[i], ret)
                    resultat.ajouter(chiffre)
                if ret == 1:
                    resultat.ajouter([0, 1, 0])
                return resultat
    ```

    On parcourt directement la liste `self.nombre` plutôt que de dépiler, pour ne pas détruire les deux nombres.
    ////

</div>
