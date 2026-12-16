---
hide:
  - navigation
---

[:lucide-arrow-left: Retour aux sujets](../index.md#sujets-2023){ .retour }

# Sujet 2023 La Réunion Jour 2

/// html | div.pdf-links
[:lucide-file-down: Sujet complet](../pdfs/23-NSIJ2LR1.pdf){ download="23-NSIJ2LR1.pdf" }
[:lucide-file-down: Exercice 1](../pdfs/23-NSIJ2LR1-1.pdf){ download="23-NSIJ2LR1-1.pdf" }
[:lucide-file-down: Exercice 2](../pdfs/23-NSIJ2LR1-2.pdf){ download="23-NSIJ2LR1-2.pdf" }
[:lucide-file-down: Exercice 3](../pdfs/23-NSIJ2LR1-3.pdf){ download="23-NSIJ2LR1-3.pdf" }
///


## Exercice 1 – Code Morse

*Cet exercice porte sur les arbres binaires de recherche, la programmation orientée objet et la récursivité.*

Le code Morse doit son nom à Samuel Morse, l’un des inventeurs du télégraphe. Il a été conçu pour transférer rapidement des messages en utilisant une série de points et de tirets.

Pour cet exercice, les points seront représentés par le caractère `"o"` et les tirets par le caractère `"-"`.

Chaque caractère du message que l’on veut transmettre est constitué d’une série de 1 à 5 points ou tirets. Le code a été conçu en tenant compte de la fréquence de chaque caractère dans la langue anglaise, de sorte que les caractères les plus fréquents, tels que E et T, ne comportent qu’un seul point ou tiret (E = `"o"`, T = `"-"`), tandis que les caractères moins fréquents peuvent comporter 4 à 5 points ou tirets (par exemple, Q = `"- - o -"` et J = `"o - - -"`).

Pour connaître le code morse de chaque caractère, on peut utiliser l’arbre binaire ci-dessous. En partant de la racine de l’arbre, la succession des branches reliant le nœud racine au caractère recherché nous donne le code morse de ce caractère en considérant que&nbsp;:

* une branche gauche correspond à un point (`"o"`)&nbsp;;
* une branche droite correspond à un tiret (`"-"`).

Par exemple, le code morse de la lettre P est `"o - - o"` comme expliqué sur ce schéma&nbsp;:

![](assets/23-NSIJ2LR1-1.1.svg){ .center-img }
/// caption
Figure 1 – Extrait de l’arbre binaire du code Morse
///

<div class="sl-steps" markdown>

1. Déterminer le code morse du message "NSI", à l’aide de la figure de l’arbre binaire, en laissant un espace entre le code de chaque lettre.

    //// html | div.reponse
    N = `-o` (droite puis gauche), S = `ooo`, I = `oo`&nbsp;: **`-o ooo oo`**.
    ////

2. Représenter le sous-arbre binaire pour les lettres M, G, O, Z et Q à l’aide de l’extrait de la table du code morse international&nbsp;:

    /// html | div.center-table
    | G | M | O | Q | Z |
    |:--:|:--:|:--:|:--:|:--:|
    | `--o` | `--` | `---` | `--o-` | `--oo` |
    ///

    //// html | div.reponse
    M (`--`) est la racine du sous-arbre&nbsp;; G (`--o`) est son fils gauche et O (`---`) son fils droit&nbsp;; Z (`--oo`) et Q (`--o-`) sont les fils gauche et droit de G&nbsp;:

    ![](assets/23-NSIJ2LR1-1.2C.svg){ .center-img }
    ////

</div>

On donne la déclaration de la classe et un extrait de la définition de l’arbre binaire&nbsp;:

```python linenums="1"
class Noeud:
  def __init__(self, valeur, gauche=None, droite=None):
    self.valeur = valeur
    self.gauche = gauche
    self.droite = droite

arbre = Noeud("Racine")
arbre.gauche = Noeud("E")
arbre.droite = Noeud("T")
arbre.gauche.gauche = Noeud("I")
arbre.gauche.droite = Noeud("A")
arbre.droite.gauche = Noeud("N")
arbre.droite.droite = Noeud("M")
```

<div class="sl-steps" start="3" markdown>

1. Écrire les instructions à placer en ligne 14 et 15 permettant de créer les nœuds pour les lettres K et S.

    //// html | div.reponse
    K = `-o-` et S = `ooo`&nbsp;:

    ```python linenums="14"
    arbre.droite.gauche.droite = Noeud("K")
    arbre.gauche.gauche.gauche = Noeud("S")
    ```
    ////

2. La fonction `est_present(n, car)` permet de tester si le caractère `car` est présent ou non dans l’arbre `n` de type `Noeud`.

    ```python linenums="1"
    def est_present(n, car) :
        if n == ………… :
            return False
        elif n.valeur == ………… :
            return True
        else :
            return est_present(n.droite, car) or …………
    ```

    **a.** Recopier le code et compléter les lignes 2, 4 et 7 de la fonction `est_present`.

    //// html | div.reponse
    ```python linenums="1"
    def est_present(n, car) :
        if n == None :
            return False
        elif n.valeur == car :
            return True
        else :
            return est_present(n.droite, car) or est_present(n.gauche, car)
    ```
    ////

    **b.** La fonction `est_present` est-elle récursive&nbsp;? Justifier votre réponse.

    //// html | div.reponse
    Oui&nbsp;: elle s’appelle elle-même (deux fois) à la ligne 7.
    ////

    **c.** Déterminer quel type de parcours utilise la fonction `est_present`.

    //// html | div.reponse
    Un parcours en profondeur préfixe&nbsp;: on teste d’abord la racine, puis on explore entièrement un sous-arbre (ici le droit) avant l’autre.
    ////

3. La fonction `code_morse(n, car)` permet de traduire un caractère `car` présent dans l’arbre `n` et renvoie son code morse sous forme d’une chaîne de caractères.

    ```python linenums="8"
    def code_morse(n, car):
        if n.valeur == car :
            return …………
        elif est_present(…………) :
            return "-" + code_morse(n.droite, car)
        else :
            return …………
    ```

    **a.** Recopier et compléter les `…………` des lignes 10, 11 et 14 de la fonction `code_morse`.

    //// html | div.reponse
    ```python linenums="8"
    def code_morse(n, car):
        if n.valeur == car :
            return ""
        elif est_present(n.droite, car) :
            return "-" + code_morse(n.droite, car)
        else :
            return "o" + code_morse(n.gauche, car)
    ```
    ////

    **b.** Écrire une fonction `morse_message` qui reçoit un arbre de code morse et un message sous forme d’une chaîne de caractères et renvoie le message codé où chaque lettre est séparée par un trait vertical. Par exemple&nbsp;:

    ```pycon
    >>> morse_message(arbre, 'PYTHON')
    o--o|-o--|-|oooo|---|-o|
    ```

    //// html | div.reponse
    ```python
    def morse_message(arbre, message):
        res = ""
        for car in message:
            res = res + code_morse(arbre, car) + "|"
        return res
    ```
    ////

</div>


## Exercice 2 – Réseau d’un ensemble scolaire

*Cet exercice porte sur les réseaux et les protocoles de routage.*

Un extrait de l’architecture réseau d’un ensemble scolaire « Etablissement » est présenté ci-dessous. Plusieurs sites de cet ensemble scolaire y sont représentés&nbsp;: l’Administration, l’école primaire, le collège, le lycée général et le lycée professionnel. Les différents postes de ce réseau sont reliés entre eux par des commutateurs (switchs) eux-mêmes reliés à des routeurs.

Au sein de ce réseau, R1, R2, R3, R4, R5 et R6 correspondent aux routeurs de l’Etablissement.

![](assets/23-NSIJ2LR1-2.1.svg){ .center-img }

!!! note "Rappels"
    Une adresse IPv4 est composée de 4 octets, soit 32 bits. Elle est notée A.B.C.D où A, B, C et D représentent les 4 octets de l’adresse.

    La notation A.B.C.D/n signifie que les n premiers bits de l’adresse IP représentent la partie "réseau", les bits qui suivent représentent la partie "hôte". Les n premiers bits du masque sont donc égaux à 1 et les autres à 0.

    L’adresse IPv4 dont tous les bits de la partie "hôte" sont à 0 est appelée "adresse du réseau".

    L’adresse IPv4 dont tous les bits de la partie "hôte" sont à 1 est appelée "adresse de diffusion".

Le poste PC LG 03 de la salle informatique du Lycée général a pour adresse IPV4&nbsp;: 192.168.162.4. On donne ci-dessous le début de l’écriture binaire de cette adresse.

<div class="sl-steps" markdown>

1. Recopier et compléter cette adresse IP&nbsp;: `11000000.10101000.xxxxxxxx.xxxxxxxx`

    //// html | div.reponse
    162 = 128 + 32 + 2 = `10100010` et 4 = `00000100`&nbsp;:

    `11000000.10101000.10100010.00000100`
    ////

2. Le poste PC Admin 02 du secteur "Administration" a pour adresse IPv4&nbsp;: 192.168.16.12/24.

    **a.** Donner l’adresse du réseau local dédié au secteur "Administration" et son masque de sous-réseau.

    //// html | div.reponse
    Adresse du réseau&nbsp;: **192.168.16.0**&nbsp;; masque&nbsp;: **255.255.255.0** (24 bits à 1).
    ////

    **b.** Donner l’adresse de diffusion (appelée aussi broadcast) de ce réseau.

    //// html | div.reponse
    Tous les bits de la partie hôte à 1&nbsp;: **192.168.16.255**.
    ////

    **c.** Donner le nombre maximal de machines que l’on peut connecter sur ce réseau.

    //// html | div.reponse
    2^8^ − 2 = **254** machines (on retire l’adresse du réseau et l’adresse de diffusion).
    ////

3. L’administrateur réseau s’intéresse désormais à la performance des protocoles de routage au sein de l’établissement. En particulier, il porte son attention sur la transmission de paquets de données numériques du secteur "Administration" vers le secteur "Collège". Son analyse portera donc sur les chemins entre les routeurs R6 et R3.

    Le protocole RIP (Routing Information Protocol) permet de construire les tables de routage des différents routeurs, en indiquant pour chaque routeur la distance, en nombre de sauts, qui le sépare d’un autre routeur.

    **a.** On donne ci-dessous les tables de routage des routeurs R1, R2, R3 et R4 obtenues par ce protocole. Donner les tables de routage des routeurs R5 et R6.

    /// html | div.center-table
    | Destination | passe par | Distance |
    |:--:|:--:|:--:|
    | R2 | R5 | 2 |
    | R3 | R5 | 2 |
    | R4 | R6 | 2 |
    | R5 | R5 | 1 |
    | R6 | R6 | 1 |
    ///

    /// caption
    Table de routage de R1
    ///

    /// html | div.center-table
    | Destination | passe par | Distance |
    |:--:|:--:|:--:|
    | R1 | R5 | 2 |
    | R3 | R3 | 1 |
    | R4 | R3 | 2 |
    | R5 | R5 | 1 |
    | R6 | R5 | 3 |
    ///

    /// caption
    Table de routage de R2
    ///

    /// html | div.center-table
    | Destination | passe par | Distance |
    |:--:|:--:|:--:|
    | R1 | R5 | 2 |
    | R2 | R2 | 1 |
    | R4 | R4 | 1 |
    | R5 | R5 | 1 |
    | R6 | R4 | 2 |
    ///

    /// caption
    Table de routage de R3
    ///

    /// html | div.center-table
    | Destination | passe par | Distance |
    |:--:|:--:|:--:|
    | R1 | R6 | 2 |
    | R2 | R3 | 2 |
    | R3 | R3 | 1 |
    | R5 | R5 | 1 |
    | R6 | R6 | 1 |
    ///

    /// caption
    Table de routage de R4
    ///

    //// html | div.reponse
    R5 est relié à R1, R2, R3 et R4&nbsp;; R6 est relié à R1 et R4.

    /// html | div.center-table
    | Destination | passe par | Distance |
    |:--:|:--:|:--:|
    | R1 | R1 | 1 |
    | R2 | R2 | 1 |
    | R3 | R3 | 1 |
    | R4 | R4 | 1 |
    | R6 | R1 (ou R4) | 2 |
    ///

    /// caption
    Table de routage de R5
    ///

    /// html | div.center-table
    | Destination | passe par | Distance |
    |:--:|:--:|:--:|
    | R1 | R1 | 1 |
    | R2 | R1 (ou R4) | 3 |
    | R3 | R4 | 2 |
    | R4 | R4 | 1 |
    | R5 | R1 (ou R4) | 2 |
    ///

    /// caption
    Table de routage de R6
    ///
    ////

    On souhaite transmettre un paquet de données depuis le poste PC Admin 01 vers le poste PC CLG 01.

    **b.** Déterminer le parcours emprunté par ce paquet, en utilisant les tables de routage données précédemment.

    //// html | div.reponse
    PC Admin 01 → switch Administration → **R6 → R4 → R3** → switch Collège → PC CLG 01 (R6 envoie vers R4 pour atteindre R3, et R4 est directement relié à R3).
    ////

    Suite à une panne, le routeur R4 est déconnecté.

    **c.** Déterminer alors une nouvelle route pouvant être empruntée par les données depuis le secteur "Administration" vers le Collège en effectuant le moins de sauts possibles.

    //// html | div.reponse
    R6 n’a plus que R1 comme voisin&nbsp;: la route la plus courte est **R6 → R1 → R5 → R3** (3 sauts).
    ////

4. Le routeur R4 est réparé et reconnecté au réseau. On applique désormais le protocole de routage OSPF (Open Shortest Path First) attribuant un coût à chaque liaison afin de privilégier le choix de certaines routes plus rapides.

    Le coût d’une liaison est défini par la relation&nbsp;:

    $$\text{coût} = \frac{10^8}{d}$$

    où $d$ représente le débit en bit/s.

    **a.** Recopier et compléter le tableau suivant&nbsp;:

    /// html | div.center-table
    | Liaison | Débit | Coût |
    |:--:|:--:|:--:|
    | Ethernet | | 10 |
    | Fast-Ethernet | 10^8^ | |
    | Fibre | 10^9^ | |
    ///

    //// html | div.reponse
    /// html | div.center-table
    | Liaison | Débit | Coût |
    |:--:|:--:|:--:|
    | Ethernet | **10^7^** | 10 |
    | Fast-Ethernet | 10^8^ | **1** |
    | Fibre | 10^9^ | **0,1** |
    ///
    ////

    **b.** Recopier le schéma ci-dessous et indiquer le coût de chacune des liaisons connues.

    ![](assets/23-NSIJ2LR1-2.2.svg){ .center-img }
    /// caption
    Figure 2 – Représentation du réseau
    ///

    //// html | div.reponse
    ![](assets/23-NSIJ2LR1-2.2C.svg){ .center-img }

    Le type de la liaison R6 – R4 n’est pas indiqué (« ? »).
    ////

    On sait que le parcours R6 – R4 – R5 – R2 a un coût de 11,1.

    **c.** Déterminer le type de liaison entre R6 et R4.

    //// html | div.reponse
    coût(R6 – R4) + 10 + 0,1 = 11,1 donc coût(R6 – R4) = 1&nbsp;: c’est une liaison **Fast-Ethernet**.
    ////

    On souhaite acheminer un paquet de données depuis le Secteur "Administration" vers le réseau du Lycée Général en utilisant le protocole OSPF.

    **d.** **Déterminer** alors la route empruntée par un paquet de données pour aller du poste PC Admin 01 vers le poste ayant pour adresse PC LG 01.

    //// html | div.reponse
    Il faut aller de R6 à R2&nbsp;:

    * R6 → R1 → R5 → R2&nbsp;: 1 + 1 + 0,1 = **2,1**&nbsp;;
    * R6 → R1 → R5 → R3 → R2&nbsp;: 1 + 1 + 1 + 0,1 = 3,1&nbsp;;
    * R6 → R4 → R5 → R2&nbsp;: 1 + 10 + 0,1 = 11,1&nbsp;;
    * R6 → R4 → R3 → R2&nbsp;: 1 + 10 + 0,1 = 11,1.

    Route empruntée&nbsp;: PC Admin 01 → switch Administration → **R6 → R1 → R5 → R2** → switch Lycée général → PC LG 01.
    ////

</div>


## Exercice 3 – Location de voitures

*Cet exercice porte sur les bases de données relationnelles et le langage SQL.*

Dans cet exercice, on pourra utiliser les mots clés suivants du langage SQL&nbsp;: `SELECT`, `FROM`, `WHERE`, `JOIN…ON`, `INSERT INTO…VALUES`, `UPDATE…SET`, `COUNT`, `ORDER BY`.

On pourra également utiliser la requête `SELECT COUNT(*) FROM table` qui renvoie le nombre d’enregistrements de la relation `table`.

Le gestionnaire d’une agence de locations de voitures a mis en place une base de données relationnelle afin de pouvoir gérer au mieux son parc automobile et ses locations.

Pour cela, il crée trois relations (`vehicule`, `utilisateur` et `location`) dont on donne un extrait ci-dessous&nbsp;:

<div class="center-table" markdown>

| id_vehicule | immatriculation | marque | modele | type | carburant |
|:--:|:--:|:--:|:--:|:--:|:--:|
| 1 | AB – 135 – YZ | Peugeot | 208 | citadine | diesel |
| 2 | EC – 246 – TP | Renault | Zoe | citadine | electrique |
| 3 | LC – 231 – MG | Tesla | Model X | SUV | electrique |
| 4 | ML – 128 – VM | Citroën | C3 | citadine | essence |
| 5 | CL – 142 – CE | Citroën | C5 | berline | diesel |
| 6 | JL – 526 – LM | Peugeot | 508 | berline | diesel |
| ... | ... | ... | ... | ... | ... |

</div>

/// caption
Relation `vehicule`
///

<div class="center-table" markdown>

| id_utilisateur | nom | prenom | permis | adresse | ville |
|:--:|:--:|:--:|:--:|:--:|:--:|
| 131 | MARTIN | Jeanne | 106566874 | 2 place de l'Etoile | Paris |
| 132 | PETIT | Pierre | 75625569 | 6 rue d'Alsace | Lille |
| 133 | DUBOIS | Louise | 1448526 | 52 rue de la Liberté | Rennes |
| 134 | DUPONT | Paul | 1288638 | 4 boulevard Jaurès | Paris |
| 135 | MOREAU | Violette | 14081221926 | 14 rue du 8 mai | Rouen |
| 136 | DURAND | Kevin | 19262316811 | 20 avenue Curie | Caen |
| ... | ... | ... | ... | ... | ... |

</div>

/// caption
Relation `utilisateur`
///

<div class="center-table" markdown>

| id_location | id_utilisateur | id_vehicule | date_debut | date_fin |
|:--:|:--:|:--:|:--:|:--:|
| 1 | 135 | 4 | 2022-04-14 | 2022-05-14 |
| 2 | 131 | 2 | 2022-06-21 | 2022-06-28 |
| 3 | 136 | 5 | 2022-06-21 | 2022-06-22 |
| ... | ... | ... | ... | ... |

</div>

/// caption
Relation `location`
///

L’attribut `id_vehicule` de la relation `vehicule`, l’attribut `id_utilisateur` de la relation `utilisateur` et l’attribut `id_location` de la relation `location` sont des clés primaires.

Les attributs `date_debut` et `date_fin` sont de type `DATE` sous forme AAAA-MM-JJ où AAAA correspond à l’année, MM correspond au mois et JJ au jour du mois.

<div class="sl-steps" markdown>

1. **a.** Écrire le résultat de la requête suivante&nbsp;:

    ```sql
    SELECT id_vehicule
    FROM vehicule WHERE type = 'citadine';
    ```

    //// html | div.reponse
    Sur l’extrait&nbsp;: 1, 2 et 4.
    ////

    **b.** Écrire une requête permettant d’afficher les immatriculations des véhicules diesel.

    //// html | div.reponse
    ```sql
    SELECT immatriculation FROM vehicule WHERE carburant = 'diesel';
    ```
    ////

    **c.** Écrire le résultat de la requête suivante&nbsp;:

    ```sql
    SELECT immatriculation, modele
    FROM vehicule ORDER BY marque ;
    ```

    //// html | div.reponse
    Sur l’extrait (l’ordre entre deux véhicules de même marque n’est pas déterminé)&nbsp;:

    /// html | div.center-table
    | immatriculation | modele |
    |:--:|:--:|
    | ML – 128 – VM | C3 |
    | CL – 142 – CE | C5 |
    | AB – 135 – YZ | 208 |
    | JL – 526 – LM | 508 |
    | EC – 246 – TP | Zoe |
    | LC – 231 – MG | Model X |
    ///
    ////

    **d.** Écrire une requête permettant de calculer le nombre de véhicules dans la table `vehicule`.

    //// html | div.reponse
    ```sql
    SELECT COUNT(*) FROM vehicule;
    ```
    ////

    **e.** Écrire une requête permettant d’afficher les noms et prénoms des utilisateurs par ordre alphabétique du nom.

    //// html | div.reponse
    ```sql
    SELECT nom, prenom FROM utilisateur ORDER BY nom;
    ```
    ////

2. **a.** Citer, en justifiant, les clés étrangères de la table `location`.

    //// html | div.reponse
    * `id_utilisateur`, qui fait référence à la clé primaire `id_utilisateur` de `utilisateur` (le client qui loue)&nbsp;;
    * `id_vehicule`, qui fait référence à la clé primaire `id_vehicule` de `vehicule` (le véhicule loué).
    ////

    **b.** Écrire un schéma relationnel des relations `vehicule`, `utilisateur` et `location`.

    //// html | div.reponse
    * `vehicule` (<u>`id_vehicule`</u>, `immatriculation`, `marque`, `modele`, `type`, `carburant`)
    * `utilisateur` (<u>`id_utilisateur`</u>, `nom`, `prenom`, `permis`, `adresse`, `ville`)
    * `location` (<u>`id_location`</u>, `#id_utilisateur`, `#id_vehicule`, `date_debut`, `date_fin`)
    ////

    **c.** Expliquer pourquoi la requête suivante produit une erreur&nbsp;:

    ```sql
    INSERT INTO location
    VALUES (1, 132, 4, '2022-05-10', '2022-05-12');
    ```

    //// html | div.reponse
    La valeur 1 de la clé primaire `id_location` est déjà utilisée par une autre location&nbsp;: la contrainte d’unicité de la clé primaire (contrainte d’entité) serait violée.
    ////

3. Une erreur s’est glissée dans la relation `utilisateur`&nbsp;: Louise DUBOIS habite au numéro 50 de la rue de la Liberté, et non pas au 52.

    **a.** Écrire une requête permettant de modifier cette information.

    //// html | div.reponse
    ```sql
    UPDATE utilisateur
    SET adresse = '50 rue de la Liberté'
    WHERE id_utilisateur = 133;
    ```
    ////

    Un nouveau client souhaite louer une voiture. Ses informations sont les suivantes&nbsp;:

    /// html | div.center-table
    | NOM | Prénom | n° de permis | adresse | ville |
    |:--:|:--:|:--:|:--:|:--:|
    | LEFEBVRE | Gabriel | 124689 | 30 ruelle des champs | Amiens |
    ///

    **b.** Écrire une requête permettant d’ajouter ce nouvel utilisateur. On lui affectera un `id_utilisateur` de 137.

    //// html | div.reponse
    ```sql
    INSERT INTO utilisateur
    VALUES (137, 'LEFEBVRE', 'Gabriel', 124689, '30 ruelle des champs', 'Amiens');
    ```
    ////

    Une nouvelle location de véhicule a été effectuée&nbsp;: Pierre PETIT souhaite louer le véhicule de marque Tesla entre le 21 juin 2022 et le 23 juin 2022.

    **c.** Écrire une requête permettant d’ajouter cette information à la table `location`. On lui donnera un `id_location` égal à 4.

    //// html | div.reponse
    Pierre PETIT a pour identifiant 132 et la Tesla a pour identifiant 3&nbsp;:

    ```sql
    INSERT INTO location
    VALUES (4, 132, 3, '2022-06-21', '2022-06-23');
    ```
    ////

4. Écrire une requête permettant de lister les modèles et les immatriculations des véhicules dont les locations ont débuté le 21 juin 2022 ainsi que les noms et prénoms des utilisateurs correspondants.

    //// html | div.reponse
    ```sql
    SELECT vehicule.modele, vehicule.immatriculation,
           utilisateur.nom, utilisateur.prenom
    FROM location
    JOIN vehicule ON location.id_vehicule = vehicule.id_vehicule
    JOIN utilisateur ON location.id_utilisateur = utilisateur.id_utilisateur
    WHERE location.date_debut = '2022-06-21';
    ```
    ////

</div>
