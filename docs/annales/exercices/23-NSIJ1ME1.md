---
hide:
  - navigation
---

[:lucide-arrow-left: Retour aux sujets](../index.md#sujets-2023){ .retour }

# Sujet 2023 Métropole Jour 1

/// html | div.pdf-links
[:lucide-file-down: Sujet complet](../pdfs/23-NSIJ1ME1.pdf){ download="23-NSIJ1ME1.pdf" }
[:lucide-file-down: Exercice 1](../pdfs/23-NSIJ1ME1-1.pdf){ download="23-NSIJ1ME1-1.pdf" }
[:lucide-file-down: Exercice 2](../pdfs/23-NSIJ1ME1-2.pdf){ download="23-NSIJ1ME1-2.pdf" }
[:lucide-file-down: Exercice 3](../pdfs/23-NSIJ1ME1-3.pdf){ download="23-NSIJ1ME1-3.pdf" }
///


## Exercice 1 – Magasin de meubles

*Cet exercice porte sur la notion de base de données relationnelle et le langage SQL.*

On pourra utiliser les mots-clés SQL suivants&nbsp;: `AND`, `FROM`, `INSERT`, `INTO`, `JOIN`, `ON`, `SELECT`, `SET`, `UPDATE`, `VALUES`, `WHERE`.

Un grand magasin de meubles propose à ses clients un large choix de meubles. Les informations correspondantes sont rangées dans une base de données composée de trois relations.

Voici le schéma de deux de ces relations&nbsp;:

* `Clients` (<u>`id`</u>, `nom`, `prenom`, `adresse`, `ville`)
* `Commandes` (<u>`id`</u>, `#idClient`, `#idMeuble`, `quantite`, `date`)

Dans ce schéma&nbsp;:

* la clé primaire de chaque relation est définie par les attributs soulignés&nbsp;;
* les attributs précédés de # sont les clés étrangères.

La troisième relation est appelée `Meubles` et concerne les meubles du magasin. Le tableau de la figure 1 ci-dessous en présente un extrait&nbsp;:

<div class="center-table" markdown>

| id | intitule | prix  | stock | description                      |
|:--:|:--------:|:-----:|:-----:|:--------------------------------:|
| 62 | 'skap'   | 69.99 | 2     | 'Armoire blanche 3 portes'       |
| 63 | 'skap'   | 69.99 | 3     | 'Armoire noire 3 portes'         |
| 74 | 'stol'   | 39.99 | 10    | 'Chaise en bois avec tissu bleu' |
| 98 | 'hylla'  | 99.99 | 0     | 'Bibliothèque 5 étages blanche'  |

</div>

/// caption
Figure 1 – Extrait de la relation `Meubles`
///

<div class="sl-steps" markdown>

1. Dans cette question, on s’intéresse au modèle relationnel.

    **a.** Donner la caractéristique qu’un attribut doit avoir pour être choisi comme clé primaire.

    //// html | div.reponse
    Sa valeur doit être unique pour chaque enregistrement de la relation (et toujours renseignée), afin d’identifier chaque enregistrement sans ambiguïté.
    ////

    **b.** Expliquer le rôle des deux clés étrangères de la relation `Commandes`.

    //// html | div.reponse
    * `idClient` fait référence à la clé primaire `id` de la relation `Clients`&nbsp;: elle indique quel client a passé la commande.
    * `idMeuble` fait référence à la clé primaire `id` de la relation `Meubles`&nbsp;: elle indique quel meuble est commandé.

    Elles relient les relations entre elles et garantissent qu’une commande porte sur un client et un meuble qui existent (contrainte de référence).
    ////

    **c.** Donner le schéma relationnel de la relation `Meubles` en précisant la clé primaire et les éventuelles clés étrangères.

    //// html | div.reponse
    `Meubles` (<u>`id`</u>, `intitule`, `prix`, `stock`, `description`)

    La clé primaire est `id`&nbsp;; il n’y a pas de clé étrangère. On peut préciser les domaines&nbsp;: `id` et `stock` entiers, `prix` flottant, `intitule` et `description` chaînes de caractères.
    ////

1. En vous basant uniquement sur les données du tableau de la figure 1, donner le résultat de la requête suivante&nbsp;:

    ```sql
    SELECT id, stock, description
    FROM Meubles
    WHERE intitule = 'skap';
    ```

    //// html | div.reponse
    /// html | div.center-table
    | id | stock | description                |
    |:--:|:-----:|:--------------------------:|
    | 62 | 2     | 'Armoire blanche 3 portes' |
    | 63 | 3     | 'Armoire noire 3 portes'   |
    ///
    ////

1. Donner la requête SQL permettant d’afficher les noms et prénoms des clients habitant à Paris.

    //// html | div.reponse
    ```sql
    SELECT nom, prenom
    FROM Clients
    WHERE ville = 'Paris';
    ```
    ////

1. Le magasin vient de recevoir des meubles dont l’intitulé est `'hylla'` et dont l’attribut `id` dans la relation `Meubles` vaut 98. Le stock de ces meubles est alors de 50.

    Recopier et compléter la requête SQL ci-dessous qui permet de mettre à jour la base de données.

    ```sql
    UPDATE ...
    SET ...
    WHERE ...
    ```

    //// html | div.reponse
    ```sql
    UPDATE Meubles
    SET stock = 50
    WHERE id = 98;
    ```

    On utilise la clé primaire `id`&nbsp;: plusieurs meubles pourraient avoir l’intitulé `'hylla'`.
    ////

1. Le magasin vient d’ajouter à son catalogue un nouveau meuble dont les caractéristiques sont les suivantes&nbsp;:

    /// html | div.center-table
    | id | intitule | prix  | stock | description                |
    |:--:|:--------:|:-----:|:-----:|:--------------------------:|
    | 65 | 'matta'  | 95.99 | 25    | 'Tapis vert à pois rouges' |
    ///

    Donner la requête SQL qui permet d’ajouter cet article à la relation `Meubles`.

    //// html | div.reponse
    ```sql
    INSERT INTO Meubles
    VALUES (65, 'matta', 95.99, 25, 'Tapis vert à pois rouges');
    ```
    ////

1. Donner la requête SQL permettant de récupérer le nom et le prénom des différents clients qui ont passé une commande le 30 avril 2021.

    On précise que, dans la relation `Commandes`, les dates sont des chaînes de caractères, par exemple `'21/08/2002'`.

    //// html | div.reponse
    ```sql
    SELECT Clients.nom, Clients.prenom
    FROM Clients
    JOIN Commandes ON Clients.id = Commandes.idClient
    WHERE Commandes.date = '30/04/2021';
    ```

    Un client ayant passé plusieurs commandes ce jour-là apparaîtrait plusieurs fois&nbsp;; pour l’éviter, on peut écrire `SELECT DISTINCT` (mot-clé hors de la liste proposée).
    ////

</div>


## Exercice 2 – Réseau d’entreprise multisite

*Cet exercice porte sur les réseaux.*

Le réseau d’une entreprise dispose de quatre sites (SiteA, SiteB, SiteC et SiteD) et de cinq routeurs (R1, R2, R3, R4 et R5). La figure 1 en donne une représentation.

![](assets/23-NSIJ1ME1-2.1.svg){ .center-img }
/// caption
Figure 1 – Représentation du réseau de l’entreprise
///

<div class="sl-steps" markdown>

1. Justifier brièvement que ce réseau sera encore fonctionnel même si l’une des liaisons (Liaison1, Liaison2, …, Liaison6) est coupée.

    //// html | div.reponse
    Chaque liaison appartient à une boucle&nbsp;: Liaison1, Liaison3 et Liaison4 forment la boucle R1–R2–R3, et Liaison2, Liaison3, Liaison5 et Liaison6 forment la boucle R2–R3–R4–R5. Si une liaison est coupée, ses deux extrémités restent reliées par le reste de la boucle&nbsp;: tous les routeurs, donc tous les sites, peuvent encore communiquer.
    ////

1. Dans un premier temps, les tables de routage des routeurs sont configurées manuellement (voir figure 2).

    /// html | div.center-table
    | Routeur | SiteA | SiteB | SiteC | SiteD |
    |:-------:|:-----:|:-----:|:-----:|:-----:|
    | R1      | Local | R2    | R3    | R3    |
    | R2      | R1    | Local | R3    | R3    |
    | R3      | R1    | R2    | R4    | R4    |
    | R4      | R3    | R3    | R5    | Local |
    | R5      | R4    | R4    | Local | R4    |
    ///

    /// caption
    Figure 2 – Tables de routage des routeurs R1, R2, R3, R4 et R5 (chaque ligne donne, pour un routeur, le routeur suivant vers chaque destination)
    ///

    Indiquer le chemin suivi par les paquets lorsqu’une information est envoyée de SiteB à SiteC.

    //// html | div.reponse
    SiteB → R2 → R3 → R4 → R5 → SiteC.

    (R2 envoie vers R3 pour SiteC, R3 vers R4, R4 vers R5, et R5 est relié directement à SiteC.)
    ////

1. Afin d’optimiser la maintenance du réseau, les tables de routage sont configurées automatiquement en utilisant le protocole RIP.

    Pour le protocole RIP, le chemin est construit de façon à minimiser le nombre de routeurs traversés.

    Recopier et compléter la table de routage RIP du routeur R1 (voir figure 3).

    /// html | div.center-table
    | Destination | Suivant | Nombre de sauts |
    |:-----------:|:-------:|:---------------:|
    | SiteA       | Local   | 0               |
    | SiteB       |         |                 |
    | SiteC       |         |                 |
    | SiteD       |         |                 |
    ///

    /// caption
    Figure 3 – Table de routage RIP du routeur R1
    ///

    //// html | div.reponse
    * SiteB&nbsp;: R1 → R2, 1 saut.
    * SiteC&nbsp;: R1 → R2 → R5, 2 sauts (par R3, R1 → R3 → R4 → R5 en demande 3).
    * SiteD&nbsp;: R1 → R3 → R4, 2 sauts (par R2, R1 → R2 → R5 → R4 en demande 3).

    /// html | div.center-table
    | Destination | Suivant | Nombre de sauts |
    |:-----------:|:-------:|:---------------:|
    | SiteA       | Local   | 0               |
    | SiteB       | R2      | 1               |
    | SiteC       | R2      | 2               |
    | SiteD       | R3      | 2               |
    ///
    ////

1. La liaison Liaison2 a un débit très inférieur aux autres liaisons. Expliquer pourquoi le choix du protocole RIP n’est pas judicieux.

    //// html | div.reponse
    RIP ne tient compte que du nombre de sauts, pas du débit des liaisons. Ainsi, de SiteA vers SiteC, il choisit la route R1 → R2 → R5 (2 sauts), qui emprunte justement Liaison2, la liaison la plus lente, alors qu’une route plus longue mais bien plus rapide existe (R1 → R3 → R4 → R5).
    ////

1. On considère maintenant que les tables de routage sont configurées en utilisant le protocole OSPF.

    Pour le protocole OSPF, le chemin est construit de façon à minimiser le coût. Le coût d’un chemin est la somme des coûts des liaisons à parcourir. Pour une liaison, la relation entre le coût (sans unité) et le débit $D$ (en bit/s) est donnée par&nbsp;:

    $$\text{coût} = \frac{10^{10}}{D}$$

    Par convention, le coût d’une liaison directe entre un routeur et un site est 0.

    On donne le coût des liaisons dans la figure 4.

    /// html | div.center-table
    | Liaison  | Coût      |
    |:--------:|:---------:|
    | Liaison1 | 100 000   |
    | Liaison2 | 1 000 000 |
    | Liaison3 | 5         |
    | Liaison4 | 50 000    |
    | Liaison5 | 5         |
    | Liaison6 | 10        |
    ///

    /// caption
    Figure 4 – Table des coûts des liaisons
    ///

    **a.** Indiquer la liaison dont le débit est le plus faible.

    //// html | div.reponse
    Le coût est inversement proportionnel au débit&nbsp;: le débit le plus faible correspond au coût le plus élevé, celui de **Liaison2** (1&nbsp;000&nbsp;000, soit $D = 10^{10}/10^6 = 10^4$ bit/s).
    ////

    **b.** Donner la liste des quatre chemins possibles pour aller de SiteA à SiteC sans utiliser deux fois le même routeur et calculer le coût de chacun de ces chemins.

    //// html | div.reponse
    /// html | div.center-table
    | Chemin                          | Liaisons             | Coût      |
    |:-------------------------------:|:--------------------:|:---------:|
    | SiteA–R1–R2–R5–SiteC            | 1, 2                 | 1 100 000 |
    | SiteA–R1–R2–R3–R4–R5–SiteC      | 1, 3, 5, 6           | 100 020   |
    | SiteA–R1–R3–R2–R5–SiteC         | 4, 3, 2              | 1 050 005 |
    | SiteA–R1–R3–R4–R5–SiteC         | 4, 5, 6              | 50 015    |
    ///

    Le chemin de coût minimal est SiteA–R1–R3–R4–R5–SiteC.
    ////

    **c.** Recopier et compléter la table de routage OSPF du routeur R1 (voir figure 5).

    /// html | div.center-table
    | Destination | Suivant | Coût total du chemin |
    |:-----------:|:-------:|:--------------------:|
    | SiteA       | Local   | 0                    |
    | SiteB       |         |                      |
    | SiteC       |         |                      |
    | SiteD       |         |                      |
    ///

    /// caption
    Figure 5 – Table de routage OSPF du routeur R1
    ///

    //// html | div.reponse
    * SiteB&nbsp;: directement par Liaison1, le coût est 100&nbsp;000&nbsp;; par R3 (Liaison4 puis Liaison3), il n’est que de $50\,000+5=50\,005$.
    * SiteC&nbsp;: 50&nbsp;015 par R1–R3–R4–R5 (question précédente).
    * SiteD&nbsp;: R1–R3–R4 coûte $50\,000+5=50\,005$ (contre $100\,000+5+5=100\,010$ par R2).

    /// html | div.center-table
    | Destination | Suivant | Coût total du chemin |
    |:-----------:|:-------:|:--------------------:|
    | SiteA       | Local   | 0                    |
    | SiteB       | R3      | 50 005               |
    | SiteC       | R3      | 50 015               |
    | SiteD       | R3      | 50 005               |
    ///
    ////

</div>


## Exercice 3 – Coloration des régions

*Cet exercice traite de programmation orientée objet en Python et d’algorithmique.*

Un pays est composé de différentes régions. Deux régions sont voisines si elles ont au moins une frontière en commun. L’objectif est d’attribuer une couleur à chaque région sur la carte du pays sans que deux régions voisines aient la même couleur et en utilisant le moins de couleurs possibles.

La figure 1 ci-dessous donne un exemple de résultat de coloration des régions de la France métropolitaine.

![](assets/23-NSIJ1ME1-3.1.svg){ .center-img }
/// caption
Figure 1 – Carte coloriée des régions de France métropolitaine (représentation schématique&nbsp;: deux régions voisines sont reliées par un trait, les quatre teintes correspondent aux quatre couleurs de la carte)
///

On rappelle quelques fonctions et méthodes des tableaux (le type `list` en Python) qui pourront être utilisées dans cet exercice&nbsp;:

* `len(tab)`&nbsp;: renvoie le nombre d’éléments du tableau `tab`&nbsp;;
* `tab.append(elt)`&nbsp;: ajoute l’élément `elt` en fin de tableau `tab`&nbsp;;
* `tab.remove(elt)`&nbsp;: enlève la première occurrence de `elt` de `tab` si `elt` est dans `tab`. Provoque une erreur sinon.

Exemple&nbsp;:

* `len([1, 3, 12, 24, 3])` renvoie `5`&nbsp;;
* avec `tab = [1, 3, 12, 24, 3]`, l’instruction `tab.append(7)` modifie `tab` en `[1, 3, 12, 24, 3, 7]`&nbsp;;
* avec `tab = [1, 3, 12, 24, 3]`, l’instruction `tab.remove(3)` modifie `tab` en `[1, 12, 24, 3]`.

Les deux parties de cet exercice forment un ensemble. Cependant, il n’est pas nécessaire d’avoir répondu à une question pour aborder la suivante. En particulier, on pourra utiliser les méthodes des questions précédentes même quand elles n’ont pas été codées.

Pour chaque question, toute trace de réflexion sera prise en compte.

### Partie 1

On considère la classe `Region` qui modélise une région sur une carte et dont le début de l’implémentation est&nbsp;:

```python linenums="1"
class Region:
    '''Modélise une région d'un pays sur une carte.'''
    def __init__(self, nom_region):
        '''
        initialise une région
        : param nom_region (str) le nom de la région
        '''
        self.nom = nom_region
        # tableau des régions voisines, vide au départ
        self.tab_voisines = []
        # tableau des couleurs disponibles pour colorier la région
        self.tab_couleurs_disponibles = ['rouge', 'vert', 'bleu', 'jaune', 'orange', 'marron']
        # couleur attribuée à la région et non encore choisie au départ
        self.couleur_attribuee = None
```

<div class="sl-steps" markdown>

1. Associer, en vous appuyant sur l’extrait de code précédent, les noms `nom`, `tab_voisines`, `tab_couleurs_disponibles` et `couleur_attribuee` au terme qui leur correspond parmi&nbsp;: objet, attribut, méthode ou classe.

    //// html | div.reponse
    Ce sont quatre **attributs** de la classe `Region` (ils sont définis par `self.… = …` dans le constructeur).
    ////

1. Indiquer le type du paramètre `nom_region` de la méthode `__init__` de la classe `Region`.

    //// html | div.reponse
    Une chaîne de caractères (`str`), comme l’indique la docstring.
    ////

1. Donner une instruction permettant de créer une instance nommée `ge` de la classe `Region` correspondant à la région dont le nom est «&nbsp;Grand Est&nbsp;».

    //// html | div.reponse
    ```python
    ge = Region('Grand Est')
    ```
    ////

1. Recopier et compléter la ligne 6 de la méthode de la classe `Region` ci-dessous&nbsp;:

    ```python linenums="1"
    def renvoie_premiere_couleur_disponible(self):
        '''
        Renvoie la première couleur du tableau des couleurs disponibles supposé non vide.
        : return (str)
        '''
        return ...
    ```

    //// html | div.reponse
    ```python linenums="6"
        return self.tab_couleurs_disponibles[0]
    ```
    ////

1. Recopier et compléter la ligne 6 de la méthode de la classe `Region` ci-dessous&nbsp;:

    ```python linenums="1"
    def renvoie_nb_voisines(self) :
        '''
        Renvoie le nombre de régions voisines.
        : return (int)
        '''
        return ...
    ```

    //// html | div.reponse
    ```python linenums="6"
        return len(self.tab_voisines)
    ```
    ////

1. Compléter la méthode de la classe `Region` ci-dessous à partir de la ligne 6&nbsp;:

    ```python linenums="1"
    def est_coloriee(self):
        '''
        Renvoie True si une couleur a été attribuée à cette région et False sinon.
        : return (bool)
        '''
        ...
    ```

    //// html | div.reponse
    ```python linenums="6"
        return self.couleur_attribuee is not None
    ```
    ////

1. Compléter la méthode de la classe `Region` ci-dessous à partir de la ligne 8&nbsp;:

    ```python linenums="1"
    def retire_couleur(self, couleur):
        '''
        Retire couleur du tableau de couleurs disponibles de la région si elle est dans ce tableau. Ne fait rien sinon.
        : param couleur (str)
        : ne renvoie rien
        : effet de bord sur le tableau des couleurs disponibles
        '''
        ...
    ```

    //// html | div.reponse
    On teste la présence avant d’appeler `remove`, qui provoquerait sinon une erreur&nbsp;:

    ```python linenums="8"
        if couleur in self.tab_couleurs_disponibles:
            self.tab_couleurs_disponibles.remove(couleur)
    ```
    ////

1. Compléter la méthode de la classe `Region` ci-dessous, à partir de la ligne 7, en utilisant une boucle&nbsp;:

    ```python linenums="1"
    def est_voisine(self, region):
        '''
        Renvoie True si la region passée en paramètre est une voisine et False sinon.
        : param region (Region)
        : return (bool)
        '''
        ...
    ```

    //// html | div.reponse
    ```python linenums="7"
        for voisine in self.tab_voisines:
            if voisine == region:
                return True
        return False
    ```
    ////

</div>

### Partie 2

Dans cette partie&nbsp;:

* on considère qu’on dispose d’un ensemble d’instances de la classe `Region` pour lesquelles l’attribut `tab_voisines` a été renseigné&nbsp;;
* on pourra utiliser les méthodes de la classe `Region` évoquées dans les questions de la partie 1&nbsp;: `renvoie_premiere_couleur_disponible`, `renvoie_nb_voisines`, `est_coloriee`, `retire_couleur`, `est_voisine`.

On a créé une classe `Pays`&nbsp;:

* cette classe modélise la carte d’un pays composé de régions&nbsp;;
* l’unique attribut `tab_regions` de cette classe est un tableau (type `list` en Python) dont les éléments sont des instances de la classe `Region`.

<div class="sl-steps" start="9" markdown>

1. Recopier et compléter la méthode de la classe `Pays` ci-dessous à partir de la ligne 7&nbsp;:

    ```python linenums="1"
    def renvoie_tab_regions_non_coloriees(self):
        '''
        Renvoie un tableau dont les éléments sont les régions du pays sans couleur attribuée.
        : return (list) tableau d’instances de la classe
        Region
        '''
        ...
    ```

    //// html | div.reponse
    ```python linenums="7"
        tab = []
        for region in self.tab_regions:
            if not region.est_coloriee():
                tab.append(region)
        return tab
    ```
    ////

1. On considère la méthode de la classe `Pays` ci-dessous.

    ```python linenums="1"
    def renvoie_max(self):
        nb_voisines_max = -1
        region_max = None
        for reg in self.renvoie_tab_regions_non_coloriees():
            if reg.renvoie_nb_voisines() > nb_voisines_max:
                nb_voisines_max = reg.renvoie_nb_voisines()
                region_max = reg
        return region_max
    ```

    **a.** Expliquer dans quel cas cette méthode renvoie `None`.

    //// html | div.reponse
    Quand toutes les régions du pays sont déjà coloriées (ou que le pays n’a aucune région)&nbsp;: le tableau des régions non coloriées est vide, la boucle ne s’exécute pas et `region_max` garde sa valeur initiale `None`.
    ////

    **b.** Indiquer, dans le cas où cette méthode ne renvoie pas `None`, les deux particularités de la région renvoyée.

    //// html | div.reponse
    * Elle n’est pas encore coloriée.
    * Parmi les régions non coloriées, c’est celle qui a le plus de voisines (la première rencontrée dans `tab_regions` en cas d’égalité, puisque la comparaison est stricte).
    ////

1. Coder la méthode `colorie(self)` de la classe `Pays` qui choisit une couleur pour chaque région du pays de la façon suivante&nbsp;:

    * On récupère la région non coloriée qui possède le plus de voisines.
    * Tant que cette région existe&nbsp;:
        * La couleur attribuée à cette région est la première couleur disponible dans son tableau de couleurs disponibles.
        * Pour chaque région voisine de la région&nbsp;: si la couleur choisie est présente dans le tableau des couleurs disponibles de la région voisine alors on la retire de ce tableau.
        * On récupère à nouveau la région non coloriée qui possède le plus de voisines.

    //// html | div.reponse
    ```python linenums="1"
    def colorie(self):
        region = self.renvoie_max()
        while region is not None:
            couleur = region.renvoie_premiere_couleur_disponible()
            region.couleur_attribuee = couleur
            for voisine in region.tab_voisines:
                voisine.retire_couleur(couleur)
            region = self.renvoie_max()
    ```

    `retire_couleur` ne fait rien si la couleur n’est pas disponible pour la voisine&nbsp;: inutile de tester sa présence ici.
    ////

</div>
