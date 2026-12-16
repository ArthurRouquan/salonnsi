---
hide:
  - navigation
---

[:lucide-arrow-left: Retour aux sujets](../index.md#sujets-2023){ .retour }

# Sujet 2023 La Réunion Jour 1

/// html | div.pdf-links
[:lucide-file-down: Sujet complet](../pdfs/23-NSIJ1LR1.pdf){ download="23-NSIJ1LR1.pdf" }
[:lucide-file-down: Exercice 1](../pdfs/23-NSIJ1LR1-1.pdf){ download="23-NSIJ1LR1-1.pdf" }
[:lucide-file-down: Exercice 2](../pdfs/23-NSIJ1LR1-2.pdf){ download="23-NSIJ1LR1-2.pdf" }
[:lucide-file-down: Exercice 3](../pdfs/23-NSIJ1LR1-3.pdf){ download="23-NSIJ1LR1-3.pdf" }
///


## Exercice 1 – Adressage IP et routage

*Cet exercice porte sur les réseaux et les protocoles de routages.*

!!! note "Quelques rappels"
    Une adresse IPv4 est composée de 4 octets X1.X2.X3.X4 qui peuvent être écrits en notation binaire ou décimale.

    La notation CIDR X1.X2.X3.X4/n signifie que les n premiers bits de poids forts de l’adresse IP représentent la partie « réseau », les bits suivants la partie « hôte » (machine).

<div class="sl-steps" markdown>

1. **a.** Donner le nombre de bits formant un octet.

    //// html | div.reponse
    Un octet est formé de **8 bits**.
    ////

    **b.** Déterminer l’écriture décimale de l’adresse IPv4 correspondant à l’écriture binaire&nbsp;: `11000000.10101000.00000100.11110001`

    //// html | div.reponse
    * `11000000` = 128 + 64 = 192
    * `10101000` = 128 + 32 + 8 = 168
    * `00000100` = 4
    * `11110001` = 128 + 64 + 32 + 16 + 1 = 241

    L’adresse est **192.168.4.241**.
    ////

2. On considère la machine d’adresse IPv4 172.20.1.242 / 24.

    **a.** Donner la notation décimale du masque de sous-réseau de cette machine.

    //// html | div.reponse
    24 bits à 1 puis 8 bits à 0&nbsp;: **255.255.255.0**.
    ////

    **b.** Donner l’adresse décimale de ce réseau.

    //// html | div.reponse
    On met à 0 les 8 bits de la partie hôte&nbsp;: **172.20.1.0**.
    ////

    **c.** Donner le nombre maximal de machines que l’on peut connecter sur ce réseau.

    //// html | div.reponse
    2^8^ = 256 adresses, moins l’adresse du réseau (172.20.1.0) et l’adresse de diffusion (172.20.1.255)&nbsp;: **254** machines (en comptant l’interface du routeur).
    ////

3. On considère le réseau représenté ci-dessous&nbsp;:

    ![](assets/23-NSIJ1LR1-1.1.svg){ .center-img }
    /// caption
    Figure 1 – Schéma du réseau
    ///

    Le protocole RIP (Routing Information Protocol) est un protocole de routage qui cherche à minimiser le nombre de routeurs traversés (ce qui correspond à la distance ou au nombre de sauts).

    Le réseau est composé de 7 routeurs&nbsp;: R1, R2, R3, R4, R5, R6 et R7 et utilise le protocole RIP. Le routeur R1 doit transmettre des données au routeur R5.

    **a.** Déterminer le parcours pouvant être emprunté par ces données en vous aidant des tables de routage ci-dessous.

    /// html | div.center-table
    | Destination | passe par |
    |:--:|:--:|
    | R2 | R2 |
    | R3 | R6 |
    | R4 | R2 |
    | R5 | R6 |
    | R6 | R6 |
    | R7 | R7 |
    ///

    /// caption
    Table de routage de R1
    ///

    /// html | div.center-table
    | Destination | passe par |
    |:--:|:--:|
    | R1 | R1 |
    | R3 | R3 |
    | R4 | R4 |
    | R5 | R4 |
    | R6 | R3 |
    | R7 | R1 |
    ///

    /// caption
    Table de routage de R2
    ///

    /// html | div.center-table
    | Destination | passe par |
    |:--:|:--:|
    | R1 | R6 |
    | R2 | R2 |
    | R4 | R2 |
    | R5 | R6 |
    | R6 | R6 |
    | R7 | R6 |
    ///

    /// caption
    Table de routage de R3
    ///

    /// html | div.center-table
    | Destination | passe par |
    |:--:|:--:|
    | R1 | R2 |
    | R2 | R2 |
    | R3 | R2 |
    | R5 | R5 |
    | R6 | R5 |
    | R7 | R2 |
    ///

    /// caption
    Table de routage de R4
    ///

    /// html | div.center-table
    | Destination | passe par |
    |:--:|:--:|
    | R1 | R6 |
    | R2 | R4 |
    | R3 | R6 |
    | R4 | R4 |
    | R6 | R6 |
    | R7 | R6 |
    ///

    /// caption
    Table de routage de R5
    ///

    /// html | div.center-table
    | Destination | passe par |
    |:--:|:--:|
    | R1 | R1 |
    | R2 | R3 |
    | R3 | R3 |
    | R4 | R5 |
    | R5 | R5 |
    | R7 | R7 |
    ///

    /// caption
    Table de routage de R6
    ///

    /// html | div.center-table
    | Destination | passe par |
    |:--:|:--:|
    | R1 | R1 |
    | R2 | R1 |
    | R3 | R6 |
    | R4 | R7 |
    | R5 | R6 |
    | R6 | R6 |
    ///

    /// caption
    Table de routage de R7
    ///

    //// html | div.reponse
    La table de R1 indique que, pour aller vers R5, il faut passer par R6&nbsp;; la table de R6 indique que R5 est atteint directement. Le parcours est **R1 → R6 → R5**.

    (La table de R7 contient une erreur&nbsp;: R4 ne peut pas être atteint « en passant par R7 »&nbsp;; il faudrait R1 ou R6.)
    ////

    Pour les deux questions suivantes, on suppose que la liaison entre R1 et R6 est coupée.

    **b.** Donner une nouvelle table de routage possible pour R1.

    //// html | div.reponse
    R1 n’a plus que R2 et R7 comme voisins&nbsp;:

    /// html | div.center-table
    | Destination | passe par | distance |
    |:--:|:--:|:--:|
    | R2 | R2 | 1 |
    | R3 | R2 | 2 |
    | R4 | R2 | 2 |
    | R5 | R2 | 3 |
    | R6 | R7 | 2 |
    | R7 | R7 | 1 |
    ///

    Pour R5, passer par R7 (R1 → R7 → R6 → R5) donne aussi 3 sauts&nbsp;; pour R6, R1 → R2 → R3 → R6 en compte 3.
    ////

    **c.** En déduire le parcours que suivront les données pour aller du routeur R1 au routeur R5.

    //// html | div.reponse
    Avec la table précédente&nbsp;: R1 → R2, puis R2 envoie vers R4 (table de R2), puis R4 vers R5&nbsp;: **R1 → R2 → R4 → R5**.
    ////

4. Pour la suite de l’exercice, on considère que la liaison entre R1 et R6 a été rétablie et on applique désormais le protocole de routage OSPF attribuant un coût à chaque liaison afin de trouver le chemin permettant une transmission plus rapide. Le coût d’une liaison est défini par la relation&nbsp;:

    $$\text{coût} = \frac{10^8}{d}$$

    où $d$ représente le débit en bit·s^-1^.

    **a.** Recopier et compléter le tableau suivant&nbsp;:

    /// html | div.center-table
    | Liaison | Débit | Coût |
    |:--:|:--:|:--:|
    | Ethernet | | 10 |
    | Fast-Ethernet | 10^8^ | |
    | Fibre | 10^9^ | 0,1 |
    ///

    //// html | div.reponse
    /// html | div.center-table
    | Liaison | Débit | Coût |
    |:--:|:--:|:--:|
    | Ethernet | **10^7^** | 10 |
    | Fast-Ethernet | 10^8^ | **1** |
    | Fibre | 10^9^ | 0,1 |
    ///
    ////

    **b.** Reproduire la Figure 2, ci-dessous, en faisant apparaître le coût de chacune des liaisons.

    ![](assets/23-NSIJ1LR1-1.2.svg){ .center-img }
    /// caption
    Figure 2 – Représentation du réseau
    ///

    //// html | div.reponse
    D’après les types de liaisons de la figure 1&nbsp;:

    ![](assets/23-NSIJ1LR1-1.2C.svg){ .center-img }
    ////

    Le coût d’un chemin est la somme des coûts des liaisons empruntées.

    **c.** Donner les 6 chemins possibles ainsi que leur coût lors de l’envoi d’un paquet depuis le routeur R1 vers le routeur R5.

    //// html | div.reponse
    /// html | div.center-table
    | Chemin | Coût |
    |:--|:--:|
    | R1 → R6 → R5 | 10 + 10 = 20 |
    | R1 → R7 → R6 → R5 | 1 + 0,1 + 10 = 11,1 |
    | R1 → R2 → R4 → R5 | 0,1 + 0,1 + 1 = 1,2 |
    | R1 → R2 → R3 → R6 → R5 | 0,1 + 0,1 + 1 + 10 = 11,2 |
    | R1 → R6 → R3 → R2 → R4 → R5 | 10 + 1 + 0,1 + 0,1 + 1 = 12,2 |
    | R1 → R7 → R6 → R3 → R2 → R4 → R5 | 1 + 0,1 + 1 + 0,1 + 0,1 + 1 = 3,3 |
    ///
    ////

    **d.** Déduire, en respectant le protocole OSPF, le chemin le moins coûteux lors de l’envoi d’un paquet depuis le routeur R1 vers le routeur R5. Préciser le coût minimal.

    //// html | div.reponse
    Le chemin retenu est **R1 → R2 → R4 → R5**, de coût minimal **1,2**.
    ////

</div>


## Exercice 2 – Valeurs nutritionnelles

*Cet exercice porte sur la programmation orientée objet et les dictionnaires.*

Dans le tableau ci-dessous, on donne les caractéristiques nutritionnelles, pour une quantité de 100 grammes, de quelques aliments.

<div class="center-table" markdown>

| | Lait entier UHT | Farine de blé | Huile de tournesol |
|:--|:--:|:--:|:--:|
| Énergie (kcal) | 65.1 | 343 | 900 |
| Protéines (grammes) | 3.32 | 11.7 | 0 |
| Glucides (grammes) | 4.85 | 69.3 | 0 |
| Lipides (grammes) | 3.63 | 0.8 | 100 |

</div>

/// caption
Figure 1 – Caractéristiques nutritionnelles
///

Pour chaque aliment, on souhaite stocker les informations dans un objet de la classe `Aliment` définie ci-dessous, où `e`, `p`, `g` et `l` sont de type `float` et désignent respectivement les quantités d’énergie, de protéines, de glucides et de lipides de l’aliment.

```python linenums="1"
class Aliment:
  def __init__(self, e, p, g, l):
    self.energie = e
    self.proteines = p
    self.glucides = g
    self.lipides = l
```

<div class="sl-steps" markdown>

1. **a.** Écrire, à l’aide du tableau des caractéristiques nutritionnelles de la Figure 1, l’instruction en langage Python pour instancier l’objet `lait`.

    //// html | div.reponse
    ```python
    lait = Aliment(65.1, 3.32, 4.85, 3.63)
    ```
    ////

    **b.** Donner l’instruction qui permet d’obtenir la valeur 65.1 de l’objet `lait` instancié dans la question précédente.

    //// html | div.reponse
    ```python
    lait.energie
    ```
    ////

    Une erreur s’est introduite dans le tableau de la Figure 1&nbsp;: la masse de protéines dans le lait est 3.4 au lieu de 3.32.

    **c.** Donner l’instruction qui modifie la masse de protéines de l’objet `lait` instancié dans la question 1.a.

    //// html | div.reponse
    ```python
    lait.proteines = 3.4
    ```
    ////

</div>

On souhaite ajouter une méthode `energie_reelle` à la classe `Aliment` qui calcule l’énergie en kcal d’un aliment en fonction d’une masse donnée.

Par exemple&nbsp;: pour 245 grammes de lait, l’énergie réelle sera 245 × 65.1 ÷ 100 = 159.495 kcal. L’instruction `lait.energie_reelle(245)` renvoie alors `159.495`.

<div class="sl-steps" start="2" markdown>

1. Recopier et compléter les lignes n°1 et n°2 dans la méthode ci-dessous.

    ```python linenums="1"
    def energie_reelle(…………, masse):
        return ………………
    ```

    //// html | div.reponse
    ```python linenums="1"
    def energie_reelle(self, masse):
        return masse * self.energie / 100
    ```
    ////

2. On regroupe les caractéristiques nutritionnelles du tableau de la Figure 1 dans le dictionnaire suivant, les clés étant des chaînes de caractères donnant le nom de l’aliment et les valeurs associées des objets de la classe `Aliment`&nbsp;:

    ```python
    nutrition = {'lait' : Aliment(65.1,3.4,4.85,3.63),
                 'farine' : Aliment(343,11.7,69.3,0.8),
                 'huile' : Aliment(900,0,0,100)
                }
    ```

    **a.** Donner l’instruction qui permet d’obtenir la valeur énergétique en kcal du lait à partir des données de ce dictionnaire.

    //// html | div.reponse
    ```python
    nutrition['lait'].energie
    ```
    ////

    **b.** Donner l’instruction qui permet d’obtenir la valeur énergétique réelle de 220 grammes de lait à partir des données de ce dictionnaire.

    //// html | div.reponse
    ```python
    nutrition['lait'].energie_reelle(220)
    ```
    ////

    Une recette de gâteau (sans œuf) utilise les ingrédients suivants&nbsp;:

    * 230 g de farine&nbsp;;
    * 220 g de lait&nbsp;;
    * 100 g d’huile.

    Les quantités d’ingrédients, en grammes, sont regroupées dans le dictionnaire suivant&nbsp;:

    ```python
    recette_gateau={'lait' : 220, 'farine' :230, 'huile':100}
    ```

3. Écrire, en utilisant la classe `Aliment` et la méthode `energie_reelle`, les instructions nécessaires pour calculer l’énergie réelle totale du gâteau.

    //// html | div.reponse
    ```python
    total = 0
    for ingredient in recette_gateau:
        masse = recette_gateau[ingredient]
        total = total + nutrition[ingredient].energie_reelle(masse)
    ```

    On obtient 143.22 + 788.9 + 900 = 1832.12 kcal (aux arrondis de calcul flottant près).
    ////

</div>


## Exercice 3 – Orchestre

*Cet exercice porte sur les bases de données relationnelles et le langage SQL.*

L’énoncé de cet exercice utilise les mots-clefs du langage SQL suivants&nbsp;: `SELECT`, `FROM`, `WHERE`, `JOIN…ON`, `UPDATE…SET`, `INSERT INTO…VALUES`.

Un orchestre souhaite créer une base de données relationnelle contenant la table de ses membres et celle des instruments joués. Pour cela, il est choisi d’utiliser le langage SQL. Une relation `musiciens` est créée. Elle contient également les informations d’inscription ainsi que leur ancienneté au sein de l’orchestre.

`id_mus` est la clé primaire de la relation `musiciens`.

`Code_instrument` est la clé primaire de la relation `instruments`.

<div class="center-table" markdown>

| id_mus | Nom | Prenom | Mail | Anciennete | Code_instrument |
|:--:|:--:|:--:|:--:|:--:|:--:|
| 1 | Dupont | Claudine | cDupont@mail.fr | 5 | 1 |
| 2 | Leclerc | Jean | leclerc.jean@mail.fr | 2 | 2 |
| 3 | M'bake | Doume | doubake@mail.fr | 7 | 5 |
| 4 | Descarte | Hugo | Hugo.arnaque@mail.fr | 4 | 1 |
| 5 | Tourelle | Charlène | char.tour@mail.fr | 1 | 7 |
| 6 | Dupuis | Alice | dupuis.Alice@mail.fr | 9 | 4 |
| 7 | Tourelle | Phillipe | filoutou@mail.fr | 1 | 4 |
| 8 | Fernandez | Kader | kader454@mail.fr | 4 | 1 |
| 9 | Dujardin | Laure | dujardin.laure@mail.fr | 1 | 6 |
| 10 | Lefevre | Marie | lefevre.marie@mail.fr | 2 | 2 |

</div>

/// caption
Extrait de la relation `musiciens`
///

Afin de compléter les informations personnelles, la relation `instruments` est créée&nbsp;:

<div class="center-table" markdown>

| Code_instrument | type_ins |
|:--:|:--:|
| 1 | Violon |
| 2 | Violon |
| 3 | Alto |
| 4 | Alto |
| 5 | Violoncelle |
| 6 | Contrebasse |
| 7 | Harpe |

</div>

/// caption
Extrait de la relation `instruments`
///

<div class="sl-steps" markdown>

1. **a.** Donner la clé étrangère de la relation `musiciens` en justifiant la réponse.

    //// html | div.reponse
    `Code_instrument`&nbsp;: dans `musiciens`, cet attribut fait référence à la clé primaire `Code_instrument` de la relation `instruments` (il indique l’instrument joué par le musicien).
    ////

    **b.** Écrire le schéma relationnel des relations `musiciens` et `instruments`.

    //// html | div.reponse
    * `musiciens` (<u>`id_mus`</u>, `Nom`, `Prenom`, `Mail`, `Anciennete`, `#Code_instrument`)
    * `instruments` (<u>`Code_instrument`</u>, `type_ins`)
    ////

2. **a.** Écrire le résultat de la requête suivante&nbsp;:

    ```sql
    SELECT Nom, Prenom FROM musiciens WHERE
    Code_instrument=4;
    ```

    //// html | div.reponse
    /// html | div.center-table
    | Nom | Prenom |
    |:--:|:--:|
    | Dupuis | Alice |
    | Tourelle | Phillipe |
    ///
    ////

    **b.** Écrire une requête permettant d’afficher les noms et prénoms de tous les musiciens membres depuis 5 ans ou plus.

    //// html | div.reponse
    ```sql
    SELECT Nom, Prenom FROM musiciens WHERE Anciennete >= 5;
    ```
    ////

3. **a.** Donner la requête permettant de modifier l’adresse mail de Tourelle Charlène par tour.char@mail.fr.

    //// html | div.reponse
    Il y a deux musiciens nommés Tourelle&nbsp;: on utilise la clé primaire.

    ```sql
    UPDATE musiciens
    SET Mail = 'tour.char@mail.fr'
    WHERE id_mus = 5;
    ```
    ////

    **b.** Écrire la requête permettant d’afficher le nom et prénom de tous les musiciens violonistes à l’aide d’une jointure.

    //// html | div.reponse
    ```sql
    SELECT Nom, Prenom
    FROM musiciens
    JOIN instruments ON musiciens.Code_instrument = instruments.Code_instrument
    WHERE instruments.type_ins = 'Violon';
    ```
    ////

4. Afin de gérer la partie administrative, une nouvelle relation `Admin` est créée. Elle contient un intitulé du poste en clé primaire, l’identifiant du musicien associé et son ancienneté dans le poste.

    /// html | div.center-table
    | Poste | id_mus | Anciennete_poste |
    |:--:|:--:|:--:|
    | Archiviste | 8 | 1 |
    | Chef d'Orchestre | 4 | 4 |
    | Président | 6 | 7 |
    ///

    /// caption
    Extrait de la relation `Admin`
    ///

    **a.** Insérer le poste Trésorier qui vient d’être créé par l’orchestre et dont le rôle vient d’être attribué à Leclerc Jean dans la table `Admin`.

    //// html | div.reponse
    Leclerc Jean a pour `id_mus` 2 et son ancienneté dans ce nouveau poste est 0&nbsp;:

    ```sql
    INSERT INTO Admin VALUES ('Trésorier', 2, 0);
    ```
    ////

    **b.** Écrire la requête permettant d’afficher l’instrument joué par le Président, en utilisant des jointures.

    //// html | div.reponse
    ```sql
    SELECT instruments.type_ins
    FROM Admin
    JOIN musiciens ON Admin.id_mus = musiciens.id_mus
    JOIN instruments ON musiciens.Code_instrument = instruments.Code_instrument
    WHERE Admin.Poste = 'Président';
    ```

    Sur l’extrait, on obtient « Alto » (le président est Alice Dupuis, code instrument 4).
    ////

</div>
