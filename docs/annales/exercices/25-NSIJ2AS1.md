---
hide:
  - navigation
---

[:lucide-arrow-left: Retour aux sujets](../index.md#sujets-2025){ .retour }

# Sujet 2025 Amérique du Sud Jour 2

/// html | div.pdf-links
[:lucide-file-down: Sujet complet](../pdfs/25-NSIJ2AS1.pdf){ download="25-NSIJ2AS1.pdf" }
[:lucide-file-down: Exercice 1](../pdfs/25-NSIJ2AS1-1.pdf){ download="25-NSIJ2AS1-1.pdf" }
[:lucide-file-down: Exercice 2](../pdfs/25-NSIJ2AS1-2.pdf){ download="25-NSIJ2AS1-2.pdf" }
[:lucide-file-down: Exercice 3](../pdfs/25-NSIJ2AS1-3.pdf){ download="25-NSIJ2AS1-3.pdf" }
///


## Exercice 1 – Prédiction météo

*Cet exercice porte sur les bases de données relationnelles, les requêtes SQL, la programmation en Python et la manipulation de listes.*

Dans cet exercice, on pourra utiliser les clauses du langage SQL pour&nbsp;:

* construire des requêtes d’interrogation à l’aide de `SELECT`, `FROM`, `WHERE` (avec les opérateurs logiques `AND` et `OR`) et `JOIN ... ON`&nbsp;;
* construire des requêtes d’insertion et de mise à jour à l’aide de `UPDATE`, `INSERT` et `DELETE`&nbsp;;
* affiner les recherches à l’aide de `DISTINCT` et `ORDER BY`.

Le but de cet exercice est d’établir une prédiction de la météo du jour en utilisant les observations du jour précédent de plusieurs stations météorologiques voisines.

### Partie A

Une version simplifiée des observations peut être représentée sous forme de tables dont la description est donnée ci-dessous. Les clés primaires ont été soulignées et les clés étrangères sont indiquées par un #&nbsp;:

![](assets/25-NSIJ2AS1-1.1.svg){ .center-img }
/// caption
Figure 1. Tables.
///

Dans cette partie, on considère les observations météorologiques de la Nouvelle Calédonie.

La table `station` contient l’identifiant `idStat`, le nom `nom` et les coordonnées géographiques de toutes les stations météorologiques.

La table `observation` contient l’identifiant `idStat` de l’observation, la date de l’observation `date`, la hauteur de précipitation `precip`, la force du vent `forceVent`, la direction du vent `dirVent` et la température `temp` heure par heure de toutes les stations.

<div class="center-table" markdown>

| idStat | nom | latitude | longitude | hauteur |
|:-:|:-:|:-:|:-:|:-:|
| … | … | … | … | … |
| 98818001 | NOUMEA | -22.276000 | 166.452833 | 69 |
| 98818002 | MAGENTA | -22.260333 | 166.473667 | 3 |
| … | … | … | … | … |

</div>
/// caption
Extrait table station
///

<div class="center-table" markdown>

| idObs | idStat | date | precip | forceVent | dirVent | temp |
|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
| … | … | … | … | … | … | … |
| 123456 | 98818001 | 2023123121 | 0.0 | 5.7 | 260 | 24.4 |
| 123457 | 98818001 | 2023123122 | 0.0 | 5.5 | 260 | 24.4 |
| 123458 | 98818001 | 2023123123 | 0.2 | 5.5 | 250 | 24.1 |
| 123459 | 98818002 | 2023010100 | 0.0 | 4.7 | 260 | 24.1 |
| 123460 | 98818002 | 2023010101 | 1.4 | 3.5 | 80 | 23.5 |
| 123461 | 98818002 | 2023010102 | 0.4 | 2.1 | 190 | 23.4 |
| 123462 | 98818002 | 2023010103 | 0.2 | 1.7 | 330 | 23.4 |
| 123463 | 98818002 | 2023123122 | 0.1 | 1.8 | 310 | 22.7 |
| … | … | … | … | … | … | … |

</div>
/// caption
Extrait de la table observation
///

<div class="sl-steps" markdown>

1. Donner le résultat de la requête ci-dessous en considérant les extraits de table fournis.

    ```sql
    SELECT nom
    FROM station
    WHERE latitude = -22.276000 AND longitude = 166.452833
    ```

    //// html | div.reponse
    /// html | div.center-table

    | nom |
    |:-:|
    | NOUMEA |

    ///
    ////

1. Écrire une requête permettant d’obtenir le nom de toutes les stations météorologiques triées par ordre alphabétique.

    //// html | div.reponse
    ```sql
    SELECT nom
    FROM station
    ORDER BY nom;
    ```
    ////

</div>

En SQL, la fonction d’agrégation `COUNT` permet de compter le nombre d’enregistrements dans une table. Pour connaître le nombre de lignes totales dans une colonne, la syntaxe est la suivante&nbsp;:

```sql
SELECT COUNT(nom_colonne)
FROM table
```

Par exemple pour compter le nombre de stations météorologiques de la Nouvelle Calédonie, la requête est la suivante&nbsp;:

```sql
SELECT COUNT(idStat)
FROM station
```

Dans la table `observation`, les relevés météorologiques sont effectués au même moment pour toutes les stations (date identique). Ainsi, chaque station a le même nombre de relevés.

<div class="sl-steps" start="3" markdown>

1. Écrire une requête permettant d’obtenir la force et la direction du vent à BOURAKE le 2 janvier 2023 à 14h.

    //// html | div.reponse
    ```sql
    SELECT forceVent, dirVent
    FROM observation
    JOIN station ON observation.idStat = station.idStat
    WHERE station.nom = 'BOURAKE' AND observation.date = '2023010214';
    ```
    ////

1. Écrire une requête permettant d’obtenir le nombre total de relevés en Nouvelle Calédonie.

    //// html | div.reponse
    ```sql
    SELECT COUNT(idObs)
    FROM observation;
    ```
    ////

</div>

On souhaite regrouper toutes les informations dans une seule table `meteo`.

<div class="sl-steps" start="5" markdown>

1. Écrire le schéma relationnel de la table `meteo` en supprimant les données `hauteur`, `precip`, `forceVent` et `dirVent`.

    //// html | div.reponse
    meteo(<u>idObs</u>&nbsp;: INT, idStat&nbsp;: INT, nom&nbsp;: TEXT, latitude&nbsp;: REAL, longitude&nbsp;: REAL, date&nbsp;: TEXT, temp&nbsp;: REAL)

    La clé primaire est `idObs`&nbsp;; il n’y a plus de clé étrangère puisqu’il n’y a plus qu’une seule table.
    ////

</div>

### Partie B

Les données collectées sont stockées dans un unique fichier texte au format csv (*Comma Separated Values*, valeurs séparées par des virgules). Le module Python `csv` implémente des classes pour lire et écrire des données tabulaires au format csv.

On fournit ci-dessous un extrait du fichier `observations.csv` qui donne heure par heure les précipitations en millimètre, la force du vent en mètre par seconde et la direction du vent en degré (de 0 à 360 degrés) ainsi que la température en degré Celsius de la journée du 01/01/2024 pour toutes les stations météorologiques de Nouvelle Calédonie&nbsp;:

```text
ID_STATION,NOM_STATION,LATITUDE,LONGITUDE,ALTITUDE,AAAAMMJJHH,PRECIPITATION, FORCE_VENT,DIR_VENT,TEMPERATURE
98801001,BELEP AEROD.,-19.719833,163.661000,88,2024010100,0.0,5.0,80,25.7
98801001,BELEP AEROD.,-19.719833,163.661000,88,2024010101,0.0,4.5,80,25.9
98801001,BELEP AEROD.,-19.719833,163.661000,88,2024010102,0.0,4.8,80,26.1
98801001,BELEP AEROD.,-19.719833,163.661000,88,2024010103,0.0,5.2,90,26.4
98801001,BELEP AEROD.,-19.719833,163.661000,88,2024010104,0.0,5.5,90,26.4
98801001,BELEP AEROD.,-19.719833,163.661000,88,2024010105,0.0,5.1,80,26.3
98801001,BELEP AEROD.,-19.719833,163.661000,88,2024010106,0.0,4.8,80,26.6
98801001,BELEP AEROD.,-19.719833,163.661000,88,2024010107,0.0,4.9,90,27.3
98801001,BELEP AEROD.,-19.719833,163.661000,88,2024010108,0.0,5.4,90,29.5
...
```
/// caption
Figure 2. Extrait fichier `observations.csv` (source&nbsp;: d’après meteo.data.gouv).
///

Pour la suite de l’exercice, on dispose du code Python donné en annexe ainsi que de la documentation suivante&nbsp;:

**Documentation&nbsp;:**

* `with open('mon_fichier.csv', 'r') as csvfile`, ouvre le fichier `mon_fichier.csv` en mode lecture (`r`)&nbsp;;
* `csv.reader(csvfile, delimiter=',')`, renvoie un objet lecteur, qui itérera sur les lignes de l’objet `csvfile` donné. Chaque ligne lue depuis le fichier csv est renvoyée comme une liste de chaînes de caractères.

Dans la console, on saisit la suite d’instructions suivante&nbsp;:

```pycon
>>> liste_obs = creation_liste_obs('observations.csv')
>>> liste_obs = supp_champs(liste_obs)
>>> transtype(liste_obs)
>>> liste_obs[0]
[98801001, 'BELEP AEROD.', -19.719833, 163.661, 88, 2024010100,
0.0, 5.0, 80, 25.7]
```

<div class="sl-steps" start="6" markdown>

1. Expliquer cette liste de commande et le résultat obtenu.

    //// html | div.reponse
    * `creation_liste_obs` lit le fichier csv et renvoie la liste de ses lignes, chaque ligne étant une liste de chaînes de caractères&nbsp;;
    * `supp_champs` renvoie la même liste privée de son premier élément, c’est-à-dire de la ligne d’en-tête (noms des champs)&nbsp;;
    * `transtype` convertit, en place, chaque champ dans le type adapté (entier, chaîne ou flottant).

    `liste_obs[0]` est donc la première observation&nbsp;: la station 98801001 (BELEP AEROD.), de latitude −19,719833, de longitude 163,661 et d’altitude 88, le 1^er^ janvier 2024 à 0&nbsp;h&nbsp;: 0&nbsp;mm de pluie, vent de 5&nbsp;m/s venant de 80°, température de 25,7&nbsp;°C.
    ////

</div>

Dans la suite de l’exercice, la variable `liste_obs` est initialisée avec les valeurs du fichier `observations.csv`.

La fonction `distance` renvoie la distance entre deux points définis par leur latitude et leur longitude. Cette fonction utilise des fonctions du module Python `math`.

<div class="sl-steps" start="7" markdown>

1. Donner la ligne de commande nécessaire à l’utilisation du module Python `math`.

    //// html | div.reponse
    ```python
    import math
    ```
    ////

</div>

On rappelle les informations relatives à une observation sont données dans l’ordre suivant&nbsp;:

```text
ID_STATION,NOM_STATION,LATITUDE,LONGITUDE,ALTITUDE,AAAAMMJJHH,PRECIPITATION,FORCE_VENT,DIR_VENT,TEMPERATURE
```

<div class="sl-steps" start="8" markdown>

1. Compléter les lignes 40 et 41 de la fonction `coord`, qui prend en paramètres une liste d’observations `l_obs` et un nom de station `stat_ref`, et qui renvoie un tuple composé de sa latitude et sa longitude.

    //// html | div.reponse
    ```python linenums="39"
      for obs in l_obs :
        if obs[1] == stat_ref :
          return obs[2], obs[3]
    ```
    ////

</div>

On considère la fonction `liste_stations` qui prend en paramètres une liste d’observations `l_obs`, un nom de station `stat_ref` et un flottant `dist` et qui renvoie la liste des identifiants `ID_STATION` des stations données dans la liste `l_obs` situées à une distance inférieure à `dist` de la station de référence `stat_ref`.

<div class="sl-steps" start="9" markdown>

1. Écrire un algorithme en pseudo-code de la fonction `liste_stations`.

    //// html | div.reponse
    ```text
    ref ← coord(l_obs, stat_ref)
    resultat ← liste vide
    pour chaque obs dans l_obs :
        si distance(ref, (obs[2], obs[3])) < dist
           et obs[0] n'est pas déjà dans resultat :
            ajouter obs[0] à resultat
    renvoyer resultat
    ```
    ////

1. Écrire une fonction `nettoyage` qui prend en paramètres une liste d’observations `l_obs` et station de référence `stat_ref` (nom de la station), et qui renvoie la liste des températures des stations données dans la liste d’observations `l_obs` situées à une distance inférieure à 2000 unités de la station de référence `stat_ref`.

    //// html | div.reponse
    ```python
    def nettoyage(l_obs, stat_ref):
        stations = liste_stations(l_obs, stat_ref, 2000)
        temperatures = []
        for obs in l_obs:
            if obs[0] in stations:
                temperatures.append(obs[9])
        return temperatures
    ```
    ////

1. Écrire la fonction `moyenne` qui calcule et renvoie la moyenne de toutes les valeurs de type `float` contenues dans la liste passée en paramètre.

    //// html | div.reponse
    ```python
    def moyenne(L):
        somme = 0
        for x in L:
            somme = somme + x
        return somme / len(L)
    ```
    ////

</div>

On considère maintenant le fichier `observations2.csv` donnant heure par heure les observations de la journée du 01/01/2024 pour toutes les stations météorologiques de France.

<div class="sl-steps" start="12" markdown>

1. Donner les commandes permettant d’obtenir la moyenne des températures des stations situées à moins de 2000 unités de la station Paris_11 le 1^er^ janvier 2024.

    //// html | div.reponse
    ```pycon
    >>> liste_obs2 = creation_liste_obs('observations2.csv')
    >>> liste_obs2 = supp_champs(liste_obs2)
    >>> transtype(liste_obs2)
    >>> moyenne(nettoyage(liste_obs2, 'Paris_11'))
    ```
    ////

</div>

**Annexe**

```python linenums="1"
import csv

def creation_liste_obs(fichier) :
  liste_obs=[]
  with open(fichier,'r') as csvfile:
    fic=csv.reader(csvfile,delimiter=',')
    for ligne in fic:
      liste_obs.append(ligne)
  return liste_obs

def supp_champs(L) :
  res = []
  for i in range(1,len(L)):
    res.append(L[i])
  return res

def transtype(L):
  i=0
  while i < len(L):
    L[i] = [int(L[i][0]),
    L[i][1],
    float(L[i][2]),
    float(L[i][3]),
    int(L[i][4]),
    int(L[i][5]),
    float(L[i][6]),
    float(L[i][7]),
    int(L[i][8]),
    float(L[i][9])]
    i = i + 1

def distance(p1, p2):
  """Renvoie la distance entre deux points définis par leur latitude et leur longitude. p1 et p2 sont des tuples (latitude,longitude)"""
  # Cette fonction n'est pas à compléter

def coord(l_obs , stat_ref):
  """Renvoie la latitude et la longitude données dans la liste d’observation l_obs de la station stat_ref"""
  # Cette fonction est à compléter à la question 8.
  for obs in l_obs :
    if ... :
      return ...,...

def liste_stations(l_obs, stat_ref, dist):
  """Renvoie la liste des identifiants ID_STATION des stations données dans la liste l_obs situées à une distance inférieure à dist de la station de référence stat_ref"""
  # Cette fonction n'est pas à compléter

def nettoyage(l_obs, stat_ref):
  """Renvoie la liste des températures des stations données dans la liste d’observations l_obs situées à une distance inférieure à 2000 unités de la station de référence stat_ref."""
  # Cette fonction est à compléter à la question 10.

def moyenne(L):
  """Calcule et renvoie la moyenne de tous les nombres contenus dans la liste passée en paramètre. L est une liste de flottants."""
  # Cette fonction est à compléter à la question 11.
```


## Exercice 2 – Défi Tubes

*Cet exercice porte sur la structure de pile, la programmation objet et l’algorithmique.*

**Défi Tubes** est un jeu à un joueur. Le joueur dispose de 4 tubes. Chaque tube peut contenir de 0 à 3 phases. Chaque phase possède une couleur. Il y a 3 couleurs possibles. On peut s’imaginer ces phases comme des palets de couleur dans le tube. Pour modéliser les couleurs, on utilisera les entiers 1, 2 et 3. Lorsqu’un tube contient 0 phase, on dit que le tube est vide. Lorsqu’il en a 3, on dit qu’il est plein. Lorsqu’un tube n’est pas vide, sa **dernière couleur** est la couleur de sa phase supérieure.

![](assets/25-NSIJ2AS1-2.1.svg){ .center-img }
/// caption
Figure 1. Exemple de tube.
///

Le jeu **Défi Tube** consiste à verser successivement la dernière couleur des tubes dans les autres tubes avec les contraintes suivantes&nbsp;:

* on ne peut rien verser dans un tube plein&nbsp;;
* pour verser un **tube 1** dans un **tube 2**, il faut que la dernière couleur du **tube 1** soit la même que celle du **tube 2** ou que le **tube 2** soit vide. Dans ces deux cas, on retire la dernière couleur du **tube 1** pour qu’elle devienne la dernière couleur du **tube 2**. On réitère cela tant que la dernière couleur du **tube 1** est la même et que le **tube 2** n’est pas plein.

Le jeu se termine lorsque 3 des 4 tubes sont pleins et que leurs 3 phases sont de même couleur.

Les figures 2, 3, 4 et 5 ci-après représentent un exemple de partie du jeu **Défi Tube**.

![](assets/25-NSIJ2AS1-2.2.svg){ .center-img }
/// caption
Figure 2. État initial du jeu.
///

![](assets/25-NSIJ2AS1-2.3.svg){ .center-img }
/// caption
Figure 3. On a versé le tube 1 dans le tube 2.
///

![](assets/25-NSIJ2AS1-2.4.svg){ .center-img }
/// caption
Figure 4. On a versé le tube 4 dans le tube 1.
///

![](assets/25-NSIJ2AS1-2.5.svg){ .center-img }
/// caption
Figure 5. On a versé le tube 3 dans le tube 4.
///

À la figure 5, la partie est terminée.

<div class="sl-steps" markdown>

1. Donner un exemple d’une autre séquence de versements qui aurait permis de terminer le jeu en partant de la situation de la figure 4.

    //// html | div.reponse
    Verser le tube 4 dans le tube 3&nbsp;: le tube 3 contient alors trois phases de couleur 2 et le tube 4 est vide. Les tubes 1, 2 et 3 sont pleins et homogènes&nbsp;: la partie est terminée.
    ////

</div>

Ainsi le déroulement du jeu n’est pas unique.

### Partie A&nbsp;: Les tubes

Pour modéliser le jeu **Défi Tube**, chaque tube sera représenté par une pile finie de taille maximale 3. Les tubes sont modélisés par des objets de la classe `tube` dont le code est donné ci-dessous.

```python linenums="1"
class tube:
    def __init__(self):
        self.taille = 0
        self.contenu = [0, 0, 0]

    def est_vide(self):
        return self.taille == 0

    def empiler(self, couleur):
        if self.taille < 3:
            self.contenu[self.taille] = couleur
            self.taille = self.taille + 1

    def depiler(self):
        if self.taille > 0:
            self.taille = self.taille - 1
            couleur = self.contenu[...]
            self.contenu[self.taille] = 0
            return ...
        else:
            return ...
```

Chaque instance de la classe `tube` a deux attributs&nbsp;:

* l’attribut `taille` représente le nombre d’éléments non nuls dans le tube&nbsp;;
* l’attribut `contenu` représente la liste (de taille 3) des éléments du tube. Lorsqu’une phase n’est pas vide, elle contiendra une couleur 1, 2, ou 3. Lorsqu’une phase est vide, sa valeur est 0.

Par exemple, le tube suivant&nbsp;:

![](assets/25-NSIJ2AS1-2.6.svg){ .center-img }
/// caption
Figure 6. `tube1`.
///

sera modélisé avec la classe `tube` par le code&nbsp;:

```python linenums="1"
t = tube()
t.taille = 2
t.contenu = [1, 3, 0]
```

<div class="sl-steps" start="2" markdown>

1. Expliquer ce qu’est la structure de pile en précisant ce que sont les méthodes `empiler` et `depiler`.

    //// html | div.reponse
    Une pile est une structure de données linéaire de type LIFO (*Last In, First Out*)&nbsp;: le dernier élément ajouté est le premier retiré, comme une pile d’assiettes.

    * `empiler` ajoute un élément au sommet de la pile&nbsp;;
    * `depiler` retire l’élément situé au sommet de la pile et le renvoie.
    ////

1. Expliquer les lignes 11 et 12 du code de la classe `tube`.

    //// html | div.reponse
    `self.taille` est l’indice de la première case libre du tube. La ligne 11 place la couleur dans cette case (au-dessus des phases existantes) et la ligne 12 augmente la taille de 1, puisque le tube contient une phase de plus.
    ////

1. Recopier et compléter le code de la méthode `depiler` précédente. Lorsque le tube est vide, la méthode `depiler` doit renvoyer `-1`.

    //// html | div.reponse
    ```python linenums="14"
        def depiler(self):
            if self.taille > 0:
                self.taille = self.taille - 1
                couleur = self.contenu[self.taille]
                self.contenu[self.taille] = 0
                return couleur
            else:
                return -1
    ```
    ////

1. Écrire une méthode `est_plein` de la classe `tube`. Cette méthode renvoie `True` si le tube est plein et `False` si le tube n’est pas plein.

    //// html | div.reponse
    ```python
        def est_plein(self):
            return self.taille == 3
    ```
    ////

1. Écrire une méthode `est_homogene` de la classe `tube` qui renvoie `True` si le tube est plein et si son contenu est composé de trois fois la même couleur, et qui renvoie `False` sinon.

    //// html | div.reponse
    ```python
        def est_homogene(self):
            return (self.est_plein()
                    and self.contenu[0] == self.contenu[1] == self.contenu[2])
    ```
    ////

1. Écrire une méthode `derniere_couleur` de la classe `tube` qui renvoie le numéro de la dernière couleur du tube. Si le tube est vide, la méthode renverra la valeur `-1`.

    //// html | div.reponse
    ```python
        def derniere_couleur(self):
            if self.est_vide():
                return -1
            return self.contenu[self.taille - 1]
    ```
    ////

</div>

Le code incomplet d’une méthode `verser` de la classe `tube` est donné ci-dessous&nbsp;:

```python linenums="1"
def verser(self, other):
    while ...
        couleur = self.depiler()
        other.empiler(couleur)
```

<div class="sl-steps" start="8" markdown>

1. Recopier et compléter le code de cette méthode `verser` afin de verser l’instance `self` de la classe `tube` dans l’instance `other`. On veillera à vérifier toutes les conditions nécessaires au bon déroulement de cette opération.

    //// html | div.reponse
    On verse tant que `self` n’est pas vide, que `other` n’est pas plein et que `other` est vide ou a la même dernière couleur que `self`&nbsp;:

    ```python linenums="1"
    def verser(self, other):
        while (not self.est_vide() and not other.est_plein()
               and (other.est_vide()
                    or self.derniere_couleur() == other.derniere_couleur())):
            couleur = self.depiler()
            other.empiler(couleur)
    ```
    ////

</div>

### Partie B&nbsp;: Le jeu

Pour modéliser le jeu, on appellera état du jeu une liste de 4 tubes. Le code suivant permet de représenter l’état de la figure 2.

```python linenums="1"
tube1 = tube()
tube1.contenu = [1, 3, 0]
tube1.taille = 2
tube2 = tube()
tube2.contenu = [3, 3, 0]
tube2.taille = 2
tube3 = tube()
tube3.contenu = [2, 2, 0]
tube3.taille = 2
tube4 = tube()
tube4.contenu = [1, 1, 2]
tube4.taille = 3
etat = [tube1, tube2, tube3, tube4]
```

<div class="sl-steps" start="9" markdown>

1. En utilisant la méthode `verser` et la variable `etat` représentant la figure 2, écrire un code permettant de faire passer la variable `etat` de la représentation en figure 2 à celle de la figure 3.

    //// html | div.reponse
    ```python
    etat[0].verser(etat[1])
    ```
    ////

1. Écrire une fonction `gagne` qui prend comme argument un état et qui renvoie `True` si la partie est terminée et `False` sinon.

    //// html | div.reponse
    ```python
    def gagne(etat):
        nb = 0
        for t in etat:
            if t.est_homogene():
                nb = nb + 1
        return nb >= 3
    ```
    ////

</div>


## Exercice 3 – Antennes radio

*Cet exercice porte sur la programmation Python, les graphes et les réseaux.*

### Partie A

On considère un réseau d’antennes radios, représenté dans la figure 1, où les disques représentent la zone d’émission de chaque antenne. Pour éviter toute interférence, deux antennes «&nbsp;proches&nbsp;» géographiquement doivent émettre à des fréquences différentes.

![](assets/25-NSIJ2AS1-3.1.svg){ .center-img }
/// caption
Figure 1. Réseau d’antennes.
///

On modélise ainsi le réseau d’antennes par un graphe non orienté, appelé graphe d’interférences, dont les sommets sont les antennes numérotées de 1 à n, n étant un entier naturel supérieur ou égal à 1, et les sommets sont reliés par une arête si leurs zones d’émission s’intersectent.

Soit `G` le graphe associé au réseau d’antennes précédent&nbsp;:

![](assets/25-NSIJ2AS1-3.2.svg){ .center-img }
/// caption
Figure 2. Modélisation du réseau sous la forme d’un graphe G.
///

Les fréquences à allouer sont associées à des couleurs comme rouge, vert, jaune, bleu, etc. Pour éviter les interférences, la coloration doit être une coloration propre&nbsp;: deux sommets adjacents ne peuvent recevoir la même couleur.

Dans cet exercice on représente le graphe `G` par un dictionnaire de listes d’adjacence dont les clefs sont les sommets de type `int` et les valeurs sont des listes de voisins du sommet clef, chaque liste contenant des éléments de type `int`.

<div class="sl-steps" markdown>

1. Donner la valeur associée à la clé `1` dans ce dictionnaire.

    //// html | div.reponse
    Le sommet 1 est relié aux sommets 2 et 5&nbsp;: la valeur est `[2, 5]`.
    ////

1. Écrire une fonction `voisins`, qui prend en paramètres un dictionnaire et un entier, telle que `voisins(graphe, k)` renvoie une liste contenant les voisins du sommet `k` dans le graphe qui est modélisé par le dictionnaire de listes d’adjacence `graphe`.

    Exemple&nbsp;:

    ```pycon
    >>> voisins(G, 2)
    [1, 3, 4, 5]
    ```

    //// html | div.reponse
    ```python
    def voisins(graphe, k):
        return graphe[k]
    ```
    ////

</div>

L’algorithme de Welsh et Powell consiste à colorer séquentiellement le graphe en visitant les sommets par ordre de degrés décroissants. Le degré d’un sommet d’un graphe non orienté est le nombre d’arêtes dont le sommet est une extrémité. L’idée est que les sommets ayant beaucoup de voisins sont plus difficiles à colorer&nbsp;: il faut les colorier en premier.

<div class="sl-steps" start="3" markdown>

1. Écrire la fonction `degre_du_sommet` qui prend en paramètres un graphe modélisé par le dictionnaire de listes d’adjacence `graphe` et un sommet `sommet` et qui renvoie le degré du sommet `sommet`.

    Exemple&nbsp;:

    ```pycon
    >>> degre_du_sommet(G, 2)
    4
    ```

    //// html | div.reponse
    ```python
    def degre_du_sommet(graphe, sommet):
        return len(graphe[sommet])
    ```
    ////

1. Écrire la fonction `degre_sommets` qui prend en paramètre un graphe modélisé par le dictionnaire de listes d’adjacence `graphe` et qui renvoie la liste des tuples `(sommet,degre)` de chaque sommet du graphe.

    Exemple&nbsp;:

    ```pycon
    >>> degre_sommets(G)
    [(1, 2), (2, 4), (3, 3), (4, 4), (5, 5), (6, 2), (7, 1),
    (8, 2), (9, 1)]
    ```

    //// html | div.reponse
    ```python
    def degre_sommets(graphe):
        return [(s, degre_du_sommet(graphe, s)) for s in graphe]
    ```
    ////

</div>

On définit la fonction `tri_liste` ci-après&nbsp;:

```python linenums="1"
def tri_liste(l_deg):
  """l_deg : liste de tuples (sommets,degré).
  Trie la liste l_deg par degrés décroissants"""
  for i in range(len(l_deg)+1):
    som_max = i
    deg_max = l_deg[i][1]

    for j in range(i+1, len(l_deg)):
      if deg_max < l_deg[j][1]:
        som_max = j
        deg_max = l_deg[j][1]
    temp = l_deg[i]
    l_deg[i] = l_deg[som_max]
    l_deg[som_max] = temp
  return l_deg
```

À l’exécution, `tri_liste([(1, 2), (2, 2), (3, 3)])` renvoie l’erreur suivante&nbsp;:

```pycon
IndexError: list index out of range
```

<div class="sl-steps" start="5" markdown>

1. Commenter puis corriger cette erreur.

    //// html | div.reponse
    La boucle de la ligne 4 fait prendre à `i` les valeurs de 0 à `len(l_deg)` inclus. Pour `i = len(l_deg)` (ici 3), l’accès `l_deg[i]` de la ligne 6 sort de la liste, dont les indices vont de 0 à 2. Il faut écrire&nbsp;:

    ```python linenums="4"
      for i in range(len(l_deg)):
    ```
    ////

1. Choisir parmi les tris proposés celui qui correspond à la fonction `tri_liste`&nbsp;: tri par insertion, tri par sélection, tri fusion, tri bulle.

    //// html | div.reponse
    C’est un **tri par sélection**&nbsp;: à chaque étape, on cherche l’élément de plus grand degré parmi les éléments restants et on l’échange avec l’élément d’indice `i`.
    ////

1. Écrire une fonction `tri_sommets` qui prend en paramètre un graphe `graphe` et qui ne renvoie que la liste des sommets du graphe `graphe` triés par degré décroissant. On pourra utiliser les fonctions définies dans les questions précédentes.

    Exemple&nbsp;:

    ```pycon
    >>> tri_sommets(G)
    [5, 2, 4, 3, 1, 6, 8, 7, 9]
    ```

    //// html | div.reponse
    ```python
    def tri_sommets(graphe):
        l_deg = tri_liste(degre_sommets(graphe))
        return [sommet for (sommet, degre) in l_deg]
    ```
    ////

</div>

On suppose que le graphe est planaire, c’est-à-dire qu’il existe une représentation de ce graphe dans un plan pour laquelle les arêtes ne se croisent pas, et on définit la fonction `coloration` ci-après.

```python linenums="1"
def coloration(g):
    """Renvoie une coloration du graphe g"""
    # Algorithme de Welsh-Powell, limité à 4 couleurs

    couleur = ['Rouge', 'Bleu', 'Vert', 'Jaune']
    coloration_sommets = {}
    for s_i in g:
        coloration_sommets[s_i] = None
    for s_i in tri_sommets(g):
        couleurs_voisins_s_i = [coloration_sommets[s_j] for s_j in voisins(g, s_i)]
        k = 0
        while couleur[k] in couleurs_voisins_s_i :
            k = k + 1
        coloration_sommets[s_i] = couleur[k]
    return coloration_sommets
```

<div class="sl-steps" start="8" markdown>

1. Donner le type et le contenu de la variable `coloration_sommets` de la fonction `coloration` ci-dessus pour le graphe `G`, après exécution de la boucle des lignes 7 et 8.

    //// html | div.reponse
    C’est un dictionnaire dont chaque sommet est associé à `None` (aucune couleur attribuée)&nbsp;:

    ```python
    {1: None, 2: None, 3: None, 4: None, 5: None, 6: None, 7: None, 8: None, 9: None}
    ```
    ////

1. Recopier et compléter le retour de la fonction `coloration` appliquée au graphe `G` donné plus haut.

    `{1: 'Vert', 2: ..., ...}`

    //// html | div.reponse
    On colore dans l’ordre 5, 2, 4, 3, 1, 6, 8, 7, 9 en prenant la première couleur non utilisée par les voisins&nbsp;: 5 → Rouge, 2 → Bleu, 4 → Vert, 3 → Rouge, 1 → Vert, 6 → Bleu, 8 → Bleu, 7 → Bleu, 9 → Rouge.

    ```python
    {1: 'Vert', 2: 'Bleu', 3: 'Rouge', 4: 'Vert', 5: 'Rouge',
     6: 'Bleu', 7: 'Bleu', 8: 'Bleu', 9: 'Rouge'}
    ```
    ////

</div>

### Partie B

On s’intéresse maintenant à un réseau informatique.

![](assets/25-NSIJ2AS1-3.3.svg){ .center-img }
/// caption
Figure 3. Réseau entreprise.
///

Dans cette partie, les adresses IP sont composées de 4 octets, soit 32 bits. Elles sont notées X1.X2.X3.X4, où X1, X2, X3 et X4 sont les représentations décimales des 4 octets. La notation X1.X2.X3.X4/n signifie que les n premiers bits de l’adresse IP représentent la partie «&nbsp;réseau&nbsp;», les bits suivants représentent la partie «&nbsp;hôte&nbsp;».

On fournit les données suivantes concernant le réseau de cette entreprise.

Réseau local L1&nbsp;:

* Adresse IP de l’ordinateur P1&nbsp;: 190.12.10.25/24
* S1&nbsp;: switch

Réseau local L2&nbsp;:

* Adresse réseau&nbsp;: 12.128.0.0
* Masque de sous réseau&nbsp;: 255.255.0.0
* S2&nbsp;: switch
* P2&nbsp;: ordinateur

Extrait de l’arborescence du système de fichiers de l’ordinateur P2&nbsp;:

![](assets/25-NSIJ2AS1-3.4.svg){ .center-img }
/// caption
Figure 4. Arborescence.
///

Extrait du manuel de la commande `cp`&nbsp;:

```console
[root@localhost ~]# man cp
CP(1)                       User Commands                       CP(1)

NAME
       cp - copy files and directories

SYNOPSIS
       cp [OPTION]... [-T] SOURCE DEST
       cp [OPTION]... SOURCE... DIRECTORY
       cp [OPTION]... -t DIRECTORY SOURCE...

DESCRIPTION
       Copy SOURCE to DEST, or multiple SOURCE(s) to DIRECTORY.
```
/// caption
Figure 5. Manuel de la commande `cp`.
///

<div class="sl-steps" start="10" markdown>

1. Donner une commande en ligne qui permet de copier le fichier `prog1.py` dans le répertoire `TP` lorsqu’on se trouve dans le répertoire nommé `important`.

    //// html | div.reponse
    ```console
    cp prog1.py ../travail/TP/
    ```

    (ou, avec un chemin absolu, `cp prog1.py /home/timothee/travail/TP/`).
    ////

1. Donner la commande qui permet de vérifier si l’ordinateur P1 est accessible lorsque l’on travaille sur l’ordinateur P2.

    //// html | div.reponse
    ```console
    ping 190.12.10.25
    ```
    ////

1. Donner une adresse possible pour l’ordinateur P2 du réseau local L2.

    //// html | div.reponse
    Le masque 255.255.0.0 laisse libres les deux derniers octets&nbsp;: par exemple `12.128.0.1` (toute adresse de 12.128.0.1 à 12.128.255.254 convient, l’adresse réseau 12.128.0.0 et l’adresse de diffusion 12.128.255.255 étant exclues).
    ////

</div>

Dans le cadre du protocole RIP, le chemin emprunté par les informations est celui qui aura la distance la plus petite en nombre de sauts. Dans le cadre du protocole OSPF, le chemin emprunté par les informations est celui qui aura le coût total minimal.

Extraits des tables de routage&nbsp;:

<div class="center-table" markdown>

| Routeur | Destination | Passerelle |
|:-:|:-:|:-:|
| R1 | R9 | R2 |
| R2 | R9 | R3 |
| R3 | R9 | R8 |
| R4 | R9 | R3 |
| R5 | R9 | R4 |
| R6 | R9 | R4 |
| R7 | R9 | R5 |
| R8 | R9 | R9 |
| R9 | R9 | LOCALHOST |

</div>

<div class="sl-steps" start="13" markdown>

1. Donner le chemin emprunté par un paquet de données allant de l’ordinateur P1 à l’ordinateur P2, en utilisant l’extrait de la table de routage.

    //// html | div.reponse
    P1 → S1 → R1 → R2 → R3 → R8 → R9 → S2 → P2.
    ////

1. Donner le nom du protocole de routage qui semble être utilisé.

    //// html | div.reponse
    Le protocole **RIP**&nbsp;: les routes choisies minimisent le nombre de sauts (par exemple 4 sauts de R1 à R9 par R2, R3, R8), sans tenir compte des débits (la liaison R2 – R3 n’est qu’à 100&nbsp;Mb/s).
    ////

</div>

Dans les questions suivantes, on utilise le protocole de routage OSPF.

Pour calculer le coût $C$ d’une liaison, on utilise la formule&nbsp;: $C = \dfrac{10^8}{BP}$ où BP est la bande passante en bits par seconde.

<div class="sl-steps" start="15" markdown>

1. Calculer les coûts pour des liaisons de 100 Mbits/s, 1 Gbits/s et 10 Gbits/s.

    //// html | div.reponse
    * 100&nbsp;Mbit/s = 10^8^&nbsp;bit/s&nbsp;: $C = 1$&nbsp;;
    * 1&nbsp;Gbit/s = 10^9^&nbsp;bit/s&nbsp;: $C = 0{,}1$&nbsp;;
    * 10&nbsp;Gbit/s = 10^10^&nbsp;bit/s&nbsp;: $C = 0{,}01$.
    ////

1. Déterminer la route qui sera empruntée par le paquet de données envoyé de l’ordinateur P1 à l’ordinateur P2, en respectant le protocole OSPF.

    //// html | div.reponse
    Toute route passant par une liaison à 100&nbsp;Mb/s coûte au moins 1. En n’utilisant que des liaisons rapides&nbsp;:

    * R1 → R5 → R6 → R4 → R3 → R8 → R9&nbsp;: 0,01 + 0,01 + 0,01 + 0,1 + 0,01 + 0,1 = **0,24**&nbsp;;
    * R1 → R5 → R4 → R3 → R8 → R9&nbsp;: 0,01 + 0,1 + 0,1 + 0,01 + 0,1 = 0,32&nbsp;;
    * R1 → R2 → … coûte au moins 0,1 + 1 (les liaisons depuis R2 vers R3, R4, R5 sont à 100&nbsp;Mb/s).

    La route empruntée est donc P1 → S1 → R1 → R5 → R6 → R4 → R3 → R8 → R9 → S2 → P2.
    ////

</div>
