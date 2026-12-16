---
hide:
  - navigation
---

[:lucide-arrow-left: Retour aux sujets](../index.md#sujets-2023){ .retour }

# Sujet 2023 Liban Jour 2

/// html | div.pdf-links
[:lucide-file-down: Sujet complet](../pdfs/23-NSIJ2LI1.pdf){ download="23-NSIJ2LI1.pdf" }
[:lucide-file-down: Exercice 1](../pdfs/23-NSIJ2LI1-1.pdf){ download="23-NSIJ2LI1-1.pdf" }
[:lucide-file-down: Exercice 2](../pdfs/23-NSIJ2LI1-2.pdf){ download="23-NSIJ2LI1-2.pdf" }
[:lucide-file-down: Exercice 3](../pdfs/23-NSIJ2LI1-3.pdf){ download="23-NSIJ2LI1-3.pdf" }
///


## Exercice 1 – Entreprise de travaux d’extérieur

*Cet exercice traite des bases de données.*

Pour gérer son activité, une petite entreprise de travaux d’extérieur à domicile utilise un système de gestion de base de données avec les relations suivantes&nbsp;:

<div class="center-table" markdown>

| id_prestation | id_client | date | heure_debut | duree | type | employe |
|:--:|:--:|:--:|:--:|:--:|:--:|:--:|
| 876272 | 5232 | 15/06/2020 | 15:00 | 2 | tonte | Didier |
| 876273 | 5231 | 15/06/2020 | 15:30 | 2 | tonte | Sylvie |
| 876274 | 5229 | 16/06/2020 | 09:00 | 2 | haies | Sylvie |
| 876275 | 5229 | 16/06/2020 | 11:00 | 1 | tonte | Sylvie |
| 876276 | 5233 | 16/06/2020 | 10:00 | 1 | tonte | Didier |
| 876277 | 5228 | 16/06/2020 | 14:00 | 2 | tonte | Didier |
| 876278 | 5230 | 16/06/2020 | 14:00 | 2 | tonte | Sylvie |
| 876279 | 5234 | 17/06/2020 | 09:00 | 3 | bucheronnage | Didier |
| 876935 | 5228 | 18/11/2020 | 09:00 | 2 | haies | Didier |
| 876936 | 5231 | 18/11/2020 | 10:00 | 1 | nettoyage | Sylvie |
| 876937 | 5228 | 18/11/2020 | 11:00 | 1 | nettoyage | Didier |
| 876938 | 5234 | 18/11/2020 | 14:00 | 4 | engazonnement | Sylvie |
| 876939 | 5233 | 18/11/2020 | 14:00 | 2 | plantations | Didier |
| 876940 | 5229 | 19/11/2020 | 09:00 | 2 | haies | Sylvie |
| 876941 | 5230 | 19/11/2020 | 09:00 | 3 | bucheronnage | Didier |
| 876942 | 5229 | 19/11/2020 | 11:00 | 1 | nettoyage | Sylvie |
| 876943 | 5235 | 19/11/2020 | 14:00 | 2 | haies | Didier |
| 876944 | 5232 | 19/11/2020 | 14:00 | 1 | haies | Sylvie |
| 876945 | 5232 | 19/11/2020 | 15:00 | 1 | plantations | Sylvie |

</div>

/// caption
Relation `prestations`
///

Remarque&nbsp;: la durée est un nombre entier d’heures.

<div class="center-table" markdown>

| id_client | nom | adresse | code_postal | ville | telephone |
|:--:|:--:|:--:|:--:|:--:|:--:|
| 5228 | Ouellet | 8, rue de Verdun | 26200 | Montélimar | 0475016031 |
| 5229 | Rouze | 29, rue Reine Elisabeth | 07400 | Meysse | 0475494977 |
| 5230 | Bonenfant | 58, rue des Soeurs | 26780 | Espeluche | 0475568463 |
| 5231 | Foucault | 67, rue Michel Ange | 26200 | Montélimar | 0475918885 |
| 5232 | Croteau | 98, rue du Gue Jacquet | 26200 | Montélimar | 0475460794 |
| 5233 | Therriault | 11, rue de l’Epeule | 26160 | Puygiron | 0475091013 |
| 5234 | Rivard | 15, rue des Coteaux | 26200 | Montélimar | 0475339127 |
| 5235 | Blanchard | 12, rue du Château | 26740 | Sauzet | 0475305408 |

</div>

/// caption
Relation `clients`
///

<div class="sl-steps" markdown>

1. On n’oubliera pas de justifier les réponses pour les questions a. et b.

    **a.** Identifier pour chacune de ces deux relations une clé primaire possible.

    //// html | div.reponse
    * `prestations`&nbsp;: `id_prestation`, dont la valeur est différente pour chaque prestation (contrairement à `id_client`, `date`, `employe`… qui se répètent)&nbsp;;
    * `clients`&nbsp;: `id_client`, qui identifie chaque client de manière unique.
    ////

    **b.** Identifier la relation qui possède une clé étrangère. Donner cette clé étrangère.

    //// html | div.reponse
    C’est la relation `prestations`&nbsp;: son attribut `id_client` fait référence à la clé primaire `id_client` de la relation `clients` (il indique chez quel client a lieu la prestation).
    ////

    **c.** Donner le type pour chacun des deux premiers attributs de la relation `clients`.

    //// html | div.reponse
    `id_client`&nbsp;: entier (`INT`)&nbsp;; `nom`&nbsp;: chaîne de caractères (`TEXT` ou `VARCHAR(30)`).
    ////

</div>

On manipule les données en utilisant le langage SQL.

<div class="sl-steps" start="2" markdown>

1. **a.** Donner les valeurs renvoyées par la requête suivante&nbsp;:

    ```sql
    SELECT nom, telephone
    FROM clients
    WHERE ville='Montélimar';
    ```

    //// html | div.reponse
    /// html | div.center-table
    | nom | telephone |
    |:--:|:--:|
    | Ouellet | 0475016031 |
    | Foucault | 0475918885 |
    | Croteau | 0475460794 |
    | Rivard | 0475339127 |
    ///
    ////

    **b.** Écrire la requête permettant d’obtenir la date et l’heure de début des prestations de plus d’une heure, réalisées par Didier.

    //// html | div.reponse
    ```sql
    SELECT date, heure_debut
    FROM prestations
    WHERE duree > 1 AND employe = 'Didier';
    ```
    ////

2. Avec les informations présentées en page précédente, donner les valeurs renvoyées par la requête suivante (le mot-clé `DISTINCT` permet d’éviter les doublons dans le résultat de la requête)&nbsp;:

    ```sql
    SELECT DISTINCT nom
    FROM clients JOIN prestations
    ON clients.id_client=prestations.id_client
    WHERE prestations.employe='Sylvie';
    ```

    //// html | div.reponse
    Sylvie est intervenue chez les clients 5231, 5229, 5230, 5234 et 5232&nbsp;:

    /// html | div.center-table
    | nom |
    |:--:|
    | Foucault |
    | Rouze |
    | Bonenfant |
    | Rivard |
    | Croteau |
    ///
    ////

3. Pour permettre au logiciel de préparer les factures, on souhaite ajouter le tarif horaire de chaque prestation dans ce jeu de données.

    **a.** Expliquer quel(s) problème(s) peuvent apparaître si on décide d’ajouter uniquement un attribut `tarif_horaire` à la relation `prestations`.

    //// html | div.reponse
    Le tarif horaire dépend du type de prestation&nbsp;: il serait répété dans toutes les lignes de même type (redondance, place perdue). Surtout, en cas de changement de tarif, il faudrait modifier toutes ces lignes, avec un risque d’incohérence (deux tontes facturées à des tarifs différents par erreur, anomalie de mise à jour).
    ////

    **b.** Proposer un schéma relationnel qui permet d’éviter ce(s) problème(s). On pourra donner la réponse sous la forme&nbsp;:

    ```
    Schéma relationnel :
    tarifs(premier attribut, deuxième attribut,…)
    prestations(premier attribut,…)
    clients(premier attribut,…)
    ```

    On indiquera explicitement pour chaque relation les attributs, la clé primaire et les éventuelles clés étrangères (on ne demande pas d’indiquer les types).

    //// html | div.reponse
    * `tarifs` (<u>`type`</u>, `tarif_horaire`)
    * `prestations` (<u>`id_prestation`</u>, `#id_client`, `date`, `heure_debut`, `duree`, `#type`, `employe`)
    * `clients` (<u>`id_client`</u>, `nom`, `adresse`, `code_postal`, `ville`, `telephone`)

    Les clés primaires sont soulignées&nbsp;; dans `prestations`, `id_client` fait référence à `clients.id_client` et `type` fait référence à `tarifs.type`.
    ////

</div>


## Exercice 2 – Grossiste en confiseries

*Cet exercice traite des réseaux, de la programmation Python et de l’algorithmique.*

<div class="sl-steps" markdown>

1. Pour vendre ses produits, un grossiste en confiseries utilise un service web. Son réseau local correspond au réseau ci-dessous dans lequel les nœuds A, B, C, D, E, F et G sont des routeurs pour lesquels on souhaite déterminer les tables de routage.

    ![](assets/23-NSIJ2LI1-2.1.svg){ .center-img }

    Selon le protocole RIP, la distance est le nombre de routeurs traversés par un chemin pour aller d’un routeur à un autre et le chemin choisi entre deux routeurs est celui qui minimise la distance. On exécute ce protocole sur ce réseau.

    Reproduire sur la copie et compléter la table suivante, qui indique pour chaque routeur la portion de la table de routage vers le routeur G.

    /// html | div.center-table
    | Routeur | destination | passerelle | interface | distance |
    |:--:|:--:|:--:|:--:|:--:|
    | A | G | C | eth0 | 2 |
    | B | G | | | |
    | C | G | | | |
    | D | G | | | |
    | E | G | | | |
    | F | G | | | |
    ///

    //// html | div.reponse
    D’après la ligne de A (chemin A → C → F → G, distance 2), la distance compte les routeurs traversés entre le départ et G.

    /// html | div.center-table
    | Routeur | destination | passerelle | interface | distance |
    |:--:|:--:|:--:|:--:|:--:|
    | A | G | C | eth0 | 2 |
    | B | G | C | eth2 | 2 |
    | C | G | F | eth0 | 1 |
    | D | G | E | eth1 | 2 |
    | E | G | F | eth1 | 1 |
    | F | G | G | eth1 | 0 |
    ///

    Pour B, le chemin B → C → F → G (2) est plus court que B → D → E → F → G (3)&nbsp;; pour D, D → E → F → G (2) est plus court que D → B → C → F → G (3). Pour F, G est directement relié (on peut aussi ne pas indiquer de passerelle).
    ////

</div>

Le grossiste propose à ses clients deux assortiments de 100 g chacun&nbsp;:

* le premier « `ToutFruit` » à base de bonbons de différents goûts&nbsp;;
* le second « `ToutChoc` » à base de chocolats.

Voici un exemple de commande réalisée par un confiseur&nbsp;:

<div class="center-table" markdown>

| Confiserie | Prix unitaire (€) | Quantité | Total (€) |
|:--:|:--:|:--:|:--:|
| `ToutFruit` | 7,00 | 1 | 7,00 |
| `ToutChoc` | 16,00 | 3 | 48,00 |
| | | **Montant commande (€)&nbsp;:** | **55,00** |

</div>

/// caption
Commande n°343
///

<div class="sl-steps" start="2" markdown>

1. Pour écouler ses stocks plus aisément, le grossiste propose à ses clients les réductions suivantes&nbsp;:

    * si le montant de la commande est supérieur ou égal à 100 € et strictement inférieur à 200 €, il applique une réduction de 10&nbsp;%&nbsp;;
    * si le montant de la commande est supérieur ou égal à 200 €, il applique une réduction de 20&nbsp;%.

    Écrire en les complétant les lignes de code, à partir de la ligne 13, de la fonction `calcul_montant` afin de respecter la spécification donnée ci-dessous.

    ```python linenums="1"
    def calcul_montant(prix_TF, quantite_TF, prix_TC, quantite_TC):
        """
        Renvoie le montant de la commande
        Entrées :
            prix_TF : prix de ToutFruit
            quantite_TF : quantite de ToutFruit
            prix_TC : prix de ToutChoc
            quantite_TC : quantite de ToutChoc
        Sortie :
            montant de la commande apres reduction eventuelle
        """
        montant = quantite_TF * prix_TF + quantite_TC * prix_TC
        if à compléter :
            montant = montant - montant*0.10
        elif à compléter :
            montant = à compléter
        return à compléter
    ```

    //// html | div.reponse
    ```python linenums="13"
        if montant >= 100 and montant < 200 :
            montant = montant - montant*0.10
        elif montant >= 200 :
            montant = montant - montant*0.20
        return montant
    ```
    ////

2. Le grossiste enregistre dans la liste `sommes` les montants des commandes, avant réduction, que des clients ont passées dans son magasin. Par exemple&nbsp;: `sommes = [140, 78, 115, 94, 46, 108, 55, 53]`

    Il va utiliser la méthode de tri-fusion pour trier la liste `sommes` dans l’ordre croissant.

    L’algorithme du tri-fusion est naturellement décrit de façon récursive (dans toute la suite, on supposera pour simplifier que le nombre d’éléments de la liste est une puissance de 2)&nbsp;:

    * si la liste n’a qu’un ou aucun élément, elle est déjà triée,
    * sinon,
        * on sépare la liste initiale en deux listes de même taille,
        * on applique récursivement l’algorithme sur ces deux listes,
        * on fusionne les deux listes triées obtenues en une seule liste triée.

    On trouve ci-dessous un exemple de déroulement de cet algorithme pour la liste `[140,78,115,94]` de 4 éléments&nbsp;:

    ![](assets/23-NSIJ2LI1-2.2.svg){ .center-img }

    **a.** Appliquer sur votre copie, de la même façon que dans l’exemple précédent, le déroulement de l’algorithme pour la liste suivante&nbsp;: `[46, 108, 55, 53]`

    //// html | div.reponse
    ![](assets/23-NSIJ2LI1-2.2C.svg){ .center-img }
    ////

    On rappelle que l’appel `L.append(x)` ajoute l’élément `x` à la fin de la liste `L` et que `len(L)` renvoie la taille de la liste `L`.

    **b.** La fonction `fusion` ci-dessous renvoie une liste de valeurs triées à partir des deux listes `liste1` et `liste2` préalablement triées.

    ```python linenums="1"
    def fusion(liste1, liste2):
        liste_finale = []
        i1, i2 = 0, 0
        à compléter
            if liste1[i1] <= liste2[i2]:
                liste_finale.append(liste1[i1])
                i1 = i1 + 1
            else:
                liste_finale.append(liste2[i2])
                i2 = i2 + 1
        while i1 < len(liste1):
            liste_finale.append(liste1[i1])
            i1 = i1 + 1
        while i2 < len(liste2):
            liste_finale.append(liste2[i2])
            i2 = i2 + 1
        return liste_finale
    ```

    Parmi les quatre propositions suivantes, écrire sur la copie l’instruction à placer à la ligne 4 du code de la fonction `fusion`&nbsp;:

    /// html | div.center-table
    | | |
    |:--|:--|
    | Proposition 1 | `while i1 < len(liste1) and i2 < len(liste2):` |
    | Proposition 2 | `while i1 < len(liste1) or i2 < len(liste2):` |
    | Proposition 3 | `while i1 + i2 < len(liste1) + len(liste2):` |
    | Proposition 4 | `while liste1[i1 + 1] < liste2[i2]):` |
    ///

    //// html | div.reponse
    **Proposition 1**&nbsp;: `while i1 < len(liste1) and i2 < len(liste2):`

    On compare les éléments tant qu’il en reste dans les deux listes&nbsp;; les deux boucles suivantes recopient ensuite le reste de la liste non épuisée. Avec les propositions 2 et 3, on accéderait à `liste1[i1]` ou `liste2[i2]` hors des limites (`IndexError`)&nbsp;; la proposition 4 est incorrecte (parenthèse en trop, mauvais indice).
    ////

    **c.** Recopier et compléter sur la copie la fonction récursive `tri_fusion` suivante, qui prend en paramètre une liste non triée et la renvoie sous la forme d’une nouvelle liste triée. On utilisera la fonction `fusion` de la question précédente.

    Exemple&nbsp;: `tri_fusion([140,115,78,94])` doit renvoyer `[78,94,115,140]`

    Aide Python&nbsp;: si `L` est une liste, l’instruction `L[i:j]` renvoie la liste constituée des éléments de `L` indexés de `i` à `j-1`. Par exemple, si `L=[5,4,8,7,3]`, `L[2:4]` vaut `[8,7]`.

    ```python linenums="1"
    def tri_fusion(liste):
        if len(liste) <= 1:
            return liste
        à compléter
        ...
    ```

    //// html | div.reponse
    ```python linenums="1"
    def tri_fusion(liste):
        if len(liste) <= 1:
            return liste
        milieu = len(liste) // 2
        gauche = tri_fusion(liste[0:milieu])
        droite = tri_fusion(liste[milieu:len(liste)])
        return fusion(gauche, droite)
    ```
    ////

</div>


## Exercice 3 – Arbres binaires de recherche

*Cet exercice traite des arbres et de l’algorithmique.*

Dans cet exercice, la taille d’un arbre est égale au nombre de ses nœuds et on convient que la hauteur d’un arbre ne contenant qu’un nœud vaut 1.

On utilisera la définition suivante&nbsp;: un arbre binaire de recherche est un arbre binaire, dans lequel

* on peut comparer les valeurs des nœuds&nbsp;: ce sont par exemple des nombres entiers, ou des lettres de l’alphabet&nbsp;;
* si `x` est un nœud de cet arbre et `y` est un nœud du sous-arbre gauche de `x`, alors il faut que `y.valeur < x.valeur`
* si `x` est un nœud de cet arbre et `y` est un nœud du sous-arbre droit de `x`, alors il faut que `y.valeur ≥ x.valeur`

<div class="sl-steps" markdown>

1. Parmi les trois arbres dessinés ci-dessous, recopier sur la copie le numéro correspondant à celui qui n’est pas un arbre binaire de recherche. Justifier.

    ![](assets/23-NSIJ2LI1-3.1.svg){ .center-img }
    /// caption
    Arbre 1
    ///

    ![](assets/23-NSIJ2LI1-3.2.svg){ .center-img }
    /// caption
    Arbre 2
    ///

    ![](assets/23-NSIJ2LI1-3.3.svg){ .center-img }
    /// caption
    Arbre 3
    ///

    //// html | div.reponse
    L’**arbre 3** n’est pas un ABR&nbsp;: le nœud 20 se trouve dans le sous-arbre droit de la racine 29 (sous 53 puis 46), alors que 20 &lt; 29.
    ////

</div>

Une classe `ABR`, qui implémente une structure d’arbre binaire de recherche, possède l’interface suivante&nbsp;:

```python linenums="1"
class ABR :
    def __init__(self, valeur, sa_gauche, sa_droit):
        self.valeur = valeur #valeur de la racine
        self.sa_gauche = sa_gauche #sous-arbre gauche
        self.sa_droit = sa_droit #sous-arbre droit

    def inserer_noeud(self, valeur):
        """Renvoie un nouvel ABR avec le nœud de valeur 'valeur'
        inséré comme nouvelle feuille à sa position correcte"""
        # code non étudié dans cet exercice
```

On prendra la valeur `None` pour représenter un sous-arbre vide.

<div class="sl-steps" start="2" markdown>

1. La construction d’un ABR se fait en insérant progressivement les valeurs à partir de la racine&nbsp;: la méthode `inserer_noeud` (dont le code n’est pas étudié dans cet exercice) place ainsi un nœud à sa "bonne place" comme feuille dans la structure, sans modifier le reste de la structure. On admet que la position de cette feuille est unique.

    **a.** En utilisant les méthodes de la classe `ABR`&nbsp;:

    * écrire l’instruction Python qui permet d’instancier un objet `a0`, de type `ABR`, ayant un seul nœud (la racine) de valeur 18.
    * écrire une séquence d’instructions qui permet ensuite d’insérer dans l’objet `a0` les deux feuilles de l’arbre de valeurs 12 et 36.

    ![](assets/23-NSIJ2LI1-3.4.svg){ .center-img }
    /// caption
    ABR `a0`
    ///

    //// html | div.reponse
    ```python
    a0 = ABR(18, None, None)
    a0 = a0.inserer_noeud(12)
    a0 = a0.inserer_noeud(36)
    ```

    `inserer_noeud` renvoie un nouvel ABR, d’où les affectations à `a0`.
    ////

    Selon l’ordre dans lequel les valeurs sont insérées, on construit des ABR ayant des structures différentes.

    Voilà par exemple ci-dessous un ABR (nommé `a1`) obtenu en créant une instance de type ABR ayant un seul nœud (la racine) de valeur 24 puis en insérant successivement les valeurs dans l’ordre suivant&nbsp;: 21&nbsp;; 35&nbsp;; 19&nbsp;; 23&nbsp;; 32&nbsp;; 39&nbsp;; 3&nbsp;; 20

    ![](assets/23-NSIJ2LI1-3.5.svg){ .center-img }
    /// caption
    ABR `a1`
    ///

    **b.** Dessiner sur la copie l’ABR (nommé `a2`) que l’on obtiendrait en créant une instance de type ABR ayant un seul nœud (la racine) de valeur 3 puis en insérant successivement les valeurs dans l’ordre suivant&nbsp;: 20&nbsp;; 19&nbsp;; 21&nbsp;; 23&nbsp;; 32&nbsp;; 24&nbsp;; 35&nbsp;; 39

    //// html | div.reponse
    ![](assets/23-NSIJ2LI1-3.5C.svg){ .center-img }
    ////

    **c.** Donner la hauteur des ABR `a1` et `a2`.

    //// html | div.reponse
    * `a1` a une hauteur de **4** (branche 24 – 21 – 19 – 3)&nbsp;;
    * `a2` a une hauteur de **7** (branche 3 – 20 – 21 – 23 – 32 – 35 – 39).
    ////

    **d.** On complète la classe `ABR` avec une méthode `calculer_hauteur` qui renvoie la hauteur de l’arbre.

    Recopier sur la copie les lignes 10 et 13 en les complétant par des commentaires et la ligne 14 en la complétant par une instruction dans le code ci-après de cette méthode.

    On pourra utiliser la fonction Python `max` qui prend en paramètres deux nombres et renvoie le maximum de ces deux nombres.

    ```python linenums="1"
    def calculer_hauteur(self):
        """ Renvoie la hauteur de l'arbre"""
        if self.sa_droit is None and self.sa_gauche is None:
        #l’arbre est réduit à une feuille
            return 1
        elif self.sa_droit is None
        #arbre avec une racine et seulement un sous-arbre gauche
            return 1 + self.sa_gauche.calculer_hauteur()
        elif self.sa_gauche is None:
        # à compléter
            return 1 + self.sa_droit.calculer_hauteur()
        else:
        # à compléter
            return à compléter
    ```

    //// html | div.reponse
    ```python linenums="10"
        #arbre avec une racine et seulement un sous-arbre droit
    ```

    ```python linenums="13"
        #arbre avec une racine et deux sous-arbres non vides
            return 1 + max(self.sa_gauche.calculer_hauteur(),
                           self.sa_droit.calculer_hauteur())
    ```

    (Il manque par ailleurs le `:` à la fin de la ligne 6.)
    ////

2. La différence de hauteur entre l’ABR `a1` et l’ABR `a2` aura des conséquences lors de la recherche d’une valeur dans l’ABR.

    **a.** Recopier et compléter sur la copie les lignes 6, 8, 11 et 13 du code ci-dessous de la méthode `rechercher_valeur`, qui permet de tester la présence ou l’absence d’une valeur donnée dans l’ABR&nbsp;:

    ```python linenums="1"
    def rechercher_valeur(self, v):
        """
        Renvoie True si la valeur v est trouvée dans l’ABR,
        False sinon
        """
        if à compléter
            return True
        elif à compléter and self.sa_gauche is not None:
            return self.sa_gauche.rechercher_valeur(v)
        elif v > self.valeur and self.sa_droit is not None:
            return à compléter
        else:
            return à compléter
    ```

    //// html | div.reponse
    ```python linenums="6"
        if v == self.valeur:
    ```

    ```python linenums="8"
        elif v < self.valeur and self.sa_gauche is not None:
    ```

    ```python linenums="11"
            return self.sa_droit.rechercher_valeur(v)
    ```

    ```python linenums="13"
            return False
    ```
    ////

    **b.** On admet que le nombre de fois où la méthode `rechercher_valeur` est appelée pour rechercher la valeur 39 dans l’ABR `a2` est 7.

    Donner le nombre de fois où la méthode `rechercher_valeur` est appelée pour rechercher la valeur 20 dans l’ABR `a1`.

    //// html | div.reponse
    La recherche passe par 24, 21, 19 puis 20&nbsp;: la méthode est appelée **4 fois**.
    ////

3. Il existe des algorithmes pour modifier la structure d’un ABR, afin par exemple de diminuer la hauteur d’un ABR&nbsp;; on s’intéresse aux algorithmes appelés rotation, consistant à faire "pivoter" une partie de l’arbre autour d’un de ses nœuds.

    L’exemple ci-dessous permet d’expliquer l’algorithme pour réaliser une rotation droite d’un ABR autour de sa racine&nbsp;:

    ![](assets/23-NSIJ2LI1-3.6a.svg){ .center-img }
    /// caption
    Avant la rotation droite
    ///

    ![](assets/23-NSIJ2LI1-3.6b.svg){ .center-img }
    /// caption
    Après la rotation droite
    ///

    * On appelle pivot le sous-arbre gauche de la racine de l’arbre&nbsp;:

        ![](assets/23-NSIJ2LI1-3.6p.svg){ .center-img }

    * Le sous-arbre droit du pivot (17) devient le sous-arbre gauche de la racine&nbsp;:

        ![](assets/23-NSIJ2LI1-3.6m.svg){ .center-img }

    * La racine ainsi modifiée devient le sous-arbre droit du pivot et la racine du pivot devient la nouvelle racine de l’ABR&nbsp;:

        ![](assets/23-NSIJ2LI1-3.6b.svg){ .center-img }

    On admet que ces transformations conservent la propriété d’ABR de l’arbre.

    La méthode `rotation_droite` ci-après renvoie une nouvelle instance de type `ABR`, correspondant à une rotation droite de l’objet de type `ABR` à partir duquel elle est appelée&nbsp;:

    ```python linenums="1"
    def rotation_droite(self):
        """ Renvoie une instance d’un ABR apres une rotation droite
            On suppose qu’il existe un sous-arbre gauche"""
        pivot = self.sa_gauche
        self.sa_gauche = pivot.sa_droit
        pivot.sa_droit = self
        return ABR(pivot.valeur,pivot.sa_gauche,pivot.sa_droit)
    ```

    Pour réaliser une rotation gauche, on suivra alors l’algorithme suivant&nbsp;:

    * on appelle pivot le sous-arbre droit de la racine de l’arbre,
    * le sous-arbre gauche du pivot devient le sous-arbre droit de la racine,
    * la racine ainsi modifiée devient le sous-arbre gauche du pivot et la racine du pivot devient la nouvelle racine de l’ABR

    **a.** En suivant les différentes étapes de cet algorithme, dessiner l’arbre obtenu après une rotation gauche de l’ABR suivant&nbsp;:

    ![](assets/23-NSIJ2LI1-3.7.svg){ .center-img }

    //// html | div.reponse
    Le pivot est le sous-arbre de racine 25&nbsp;; son sous-arbre gauche (22) devient le sous-arbre droit de 20, puis l’arbre de racine 20 devient le sous-arbre gauche de 25&nbsp;:

    ![](assets/23-NSIJ2LI1-3.7C.svg){ .center-img }
    ////

    **b.** Écrire le code d’une méthode Python `rotation_gauche` qui réalise la rotation gauche d’un ABR autour de sa racine.

    //// html | div.reponse
    ```python
    def rotation_gauche(self):
        """ Renvoie une instance d’un ABR apres une rotation gauche
            On suppose qu’il existe un sous-arbre droit"""
        pivot = self.sa_droit
        self.sa_droit = pivot.sa_gauche
        pivot.sa_gauche = self
        return ABR(pivot.valeur, pivot.sa_gauche, pivot.sa_droit)
    ```
    ////

</div>
