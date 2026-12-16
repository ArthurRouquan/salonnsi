---
hide:
  - navigation
---

[:lucide-arrow-left: Retour aux sujets](../index.md#sujets-2024){ .retour }

# Sujet 2024 Centres étrangers (sujet bis)

/// html | div.pdf-links
[:lucide-file-down: Sujet complet](../pdfs/24-NSIG11BIS.pdf){ download="24-NSIG11BIS.pdf" }
[:lucide-file-down: Exercice 1](../pdfs/24-NSIG11BIS-1.pdf){ download="24-NSIG11BIS-1.pdf" }
[:lucide-file-down: Exercice 2](../pdfs/24-NSIG11BIS-2.pdf){ download="24-NSIG11BIS-2.pdf" }
[:lucide-file-down: Exercice 3](../pdfs/24-NSIG11BIS-3.pdf){ download="24-NSIG11BIS-3.pdf" }
///


## Exercice 1 – Solitaire bulgare

*Cet exercice porte sur les listes de listes ainsi que la programmation orientée objet.*

Le solitaire bulgare est un jeu de cartes dans lequel on forme des piles de cartes dont seul le nombre de cartes est important. On dispose au départ les cartes sur une seule pile. À chaque tour, on prend une carte de chaque pile et on forme une nouvelle pile à l’aide de ces cartes. Quand une pile a été vidée, on considère qu’elle disparait.

L’ensemble des tailles des piles est appelé l’état et on peut le représenter par une liste triée d’entiers dans l’ordre croissant.

Par exemple, si les piles contiennent respectivement 4, 6 et 10 cartes, elles seront représentées par la liste `[4, 6, 10]`. Pour passer à l’étape d’après, on pioche la carte au sommet de chacune de ces piles. On pioche ainsi trois cartes et les piles sont de tailles respectives 3, 5 et 9. On ajoute les trois cartes sur une nouvelle pile et on obtient alors quatre piles de tailles 3, 3, 5 et 9, représentées par la liste `[3, 3, 5, 9]`.

On pourra noter `[4, 6, 10] → [3, 3, 5, 9]` cet enchainement d’état.

Si le jeu de départ comporte 15 cartes, on commence avec une unique pile représentée par `[15]`. On ne peut piocher qu’une carte, ce qui amène aux deux piles `[1, 14]`. En continuant, on pioche deux cartes, ce faisant la pile de taille 1 est vidée alors qu’on rajoute une pile de taille 2. La situation est alors `[2, 13]`. On a donc l’enchainement `[15] → [1, 14] → [2, 13]`.

Si on continue, la partie se déroule ainsi&nbsp;:

```text
[15] → [1, 14] → [2, 13] → [1, 2, 12] → [1, 3, 11] →
[2, 3, 10] → [1, 2, 3, 9] → [1, 2, 4, 8] → [1, 3, 4, 7] →
[2, 3, 4, 6] → [1, 2, 3, 4, 5] → [1, 2, 3, 4, 5] etc.
```

On constate que l’état `[1, 2, 3, 4, 5]` se réduit sur lui-même&nbsp;: on pioche cinq cartes, on vide ainsi la première pile et on se ramène à des piles de taille 1, 2, 3 et 4 auxquelles on rajoute cette nouvelle pile de cinq cartes. On retombe alors sur `[1, 2, 3, 4, 5]`. On dit que l’état `[1, 2, 3, 4, 5]` est stable.

**Un deuxième exemple à la main**

<div class="sl-steps" markdown>

1. Vérifier qu’avec 10 cartes, la partie se termine de nouveau avec un état stable.

    //// html | div.reponse
    ```text
    [10] → [1, 9] → [2, 8] → [1, 2, 7] → [1, 3, 6] → [2, 3, 5] → [1, 2, 3, 4] → [1, 2, 3, 4]
    ```

    À partir de `[1, 2, 3, 4]`, on pioche 4 cartes&nbsp;: les piles deviennent 0, 1, 2, 3 (la première disparaît) et on ajoute une pile de 4&nbsp;: on retrouve `[1, 2, 3, 4]`. L’état est stable.
    ////

</div>

Par ailleurs, il est également possible que la partie se termine par un cycle comme la partie commençant avec 12 cartes&nbsp;:

```text
[12] → [1, 11] → [2, 10] → [1, 2, 9] → [1, 3, 8] → [2, 3, 7] →
[1, 2, 3, 6] → [1, 2, 4, 5] → [1, 3, 4, 4] → [2, 3, 3, 4] →
[1, 2, 2, 3, 4] → [1, 1, 2, 3, 5] → [1, 2, 4, 5] → [1, 3, 4, 4] etc.
```

Avec 12 cartes, la partie aboutit au bout de 12 itérations par un cycle&nbsp;: les piles suivantes sont les mêmes que celles que l’on avait calculées à partir de la 8^e^ itération.

**Un troisième exemple à la main**

<div class="sl-steps" start="2" markdown>

1. Vérifier qu’avec 9 cartes, la partie se termine avec un cycle.

    //// html | div.reponse
    ```text
    [9] → [1, 8] → [2, 7] → [1, 2, 6] → [1, 3, 5] → [2, 3, 4] → [1, 2, 3, 3] →
    [1, 2, 2, 4] → [1, 1, 3, 4] → [2, 3, 4] → [1, 2, 3, 3] etc.
    ```

    On retombe sur l’état `[2, 3, 4]` déjà rencontré (6^e^ état)&nbsp;: la partie entre dans le cycle `[2, 3, 4] → [1, 2, 3, 3] → [1, 2, 2, 4] → [1, 1, 3, 4] → [2, 3, 4]` de longueur 4. Ce n’est pas un état stable.
    ////

</div>

On souhaite maintenant écrire un programme permettant de savoir si le solitaire bulgare se termine par un état stable ou par un cycle.

**Une classe pour la partie**

```python linenums="1"
class Partie:
    def __init__(self, nb_cartes):
        """
            self.courant est l'état actuel
            self.precedents est la liste des états précédents
        """
        self.courant = [nb_cartes] # état initial
        self.precedents = []

    def suivante(self):
        """
            place l'état courant dans la liste des états précédents
            calcule le nouvel état courant et le remplace
        """
        self.precedents.append(...)
        valeurs = self.courant
        suiv = [len(valeurs)]
        for v in valeurs:
            if v > 1:
                suiv.append(v-1)
        suiv.sort() # tri des valeurs dans l'ordre croissant
        self.courant = ...

    def est_stable(self):
        ...

    def est_cyclique(self):
        """
            renvoie True si l'état courant a déjà été rencontré
        """
        return self.courant in self.precedents
```

<div class="sl-steps" start="3" markdown>

1. Compléter les lignes 15 et 22 de la méthode appelée `suivante` qui permet de passer d’un état de la partie à l’état suivant.

    //// html | div.reponse
    ```python linenums="15"
            self.precedents.append(self.courant)
    ```

    ```python linenums="22"
            self.courant = suiv
    ```

    `suiv` est une nouvelle liste&nbsp;: l’état placé dans `precedents` n’est donc pas modifié par la suite.
    ////

1. Compléter la méthode `est_stable` qui renvoie `True` si l’état courant est le même que le dernier état précédent et `False` sinon.

    //// html | div.reponse
    ```python linenums="24"
        def est_stable(self):
            return len(self.precedents) > 0 and self.courant == self.precedents[-1]
    ```

    Le test de longueur évite une erreur au tout début de la partie, quand il n’y a pas encore d’état précédent.
    ////

1. Écrire une fonction `partie_stable` prenant en paramètre `nb_cartes` et qui renvoie `True` si la partie finit par un état stable et `False` si la partie finit par un état cyclique.
On pourra suivre l’algorithme suivant&nbsp;: créer une instance de partie avec le bon nombre de cartes puis tant que la partie n’est ni stable ni cyclique, passer à l’état suivant.

    //// html | div.reponse
    ```python linenums="1"
    def partie_stable(nb_cartes):
        partie = Partie(nb_cartes)
        while not partie.est_stable() and not partie.est_cyclique():
            partie.suivante()
        return partie.est_stable()
    ```

    Un état stable est aussi «&nbsp;cyclique&nbsp;» au sens de `est_cyclique` (il figure dans `precedents`)&nbsp;: c’est pourquoi on renvoie le résultat de `est_stable` et non `not partie.est_cyclique()`.
    ////

1. Proposer des tests pour vérifier si votre fonction `partie_stable` semble correcte.

    //// html | div.reponse
    On utilise les exemples de l’énoncé&nbsp;:

    ```python
    assert partie_stable(15)        # se termine sur [1, 2, 3, 4, 5]
    assert partie_stable(10)        # se termine sur [1, 2, 3, 4]
    assert not partie_stable(12)    # cycle
    assert not partie_stable(9)     # cycle
    assert partie_stable(1)         # [1] est stable dès le départ
    ```
    ////

1. Dans la méthode `suivante`, on trie une liste qui est déjà triée sauf éventuellement la valeur `len(valeurs)`. Donner, en le justifiant, un tri classique qui serait plus efficace dans ce cas.

    //// html | div.reponse
    Le **tri par insertion**. Sur une liste presque triée, chaque élément n’est décalé que d’un nombre très limité de positions&nbsp;: ici, seul `len(valeurs)` est mal placé, et chaque insertion ne fait qu’un nombre constant de comparaisons et d’échanges. Le tri est donc de coût linéaire, alors que le tri par sélection reste quadratique quelle que soit la liste.

    On pourrait même se contenter d’insérer `len(valeurs)` à sa place dans la liste triée des `v - 1`, ce qui revient à une seule étape du tri par insertion.
    ////

</div>


## Exercice 2 – Réseau d’entreprise

*Cet exercice traite d’architecture réseaux et de routage.*

On s’intéresse au réseau informatique d’une entreprise.

Le parc informatique de cette entreprise est constitué des quatre réseaux interconnectés suivants&nbsp;:

* réseau A d’adresse de réseau 192.168.64.0 et de masque 255.255.248.0&nbsp;;
* réseau B d’adresse de réseau 192.168.192.0 et de masque 255.255.255.0&nbsp;;
* réseau C d’adresse de réseau 192.168.193.0 et de masque 255.255.255.0&nbsp;;
* réseau D d’adresse de réseau 192.168.128.0 et de masque 255.255.254.0.

On rappelle qu’un réseau d’adresse 192.168.0.0 et de masque 255.255.0.0 couvre les adresses allant de 192.168.0.1 à 192.168.255.254. L’adresse 192.168.0.0 est réservée en tant qu’adresse de réseau et l’adresse 192.168.255.255 en tant qu’adresse de diffusion.

<div class="sl-steps" markdown>

1. Indiquer à quel réseau (A, B, C, D ou AUCUN) appartient chacune de ces quatre adresses de postes de travail&nbsp;:
    * 192.168.129.3
    * 192.168.194.2
    * 192.168.192.7
    * 192.168.72.25

    //// html | div.reponse
    Seul le troisième octet varie. Le masque 255.255.248.0 (/21) de A laisse libres les 3 derniers bits du troisième octet&nbsp;: A couvre les troisièmes octets 64 à 71. Le masque 255.255.254.0 (/23) de D couvre 128 et 129. B et C couvrent respectivement 192 et 193.

    * 192.168.129.3&nbsp;: réseau **D**&nbsp;;
    * 192.168.194.2&nbsp;: **AUCUN**&nbsp;;
    * 192.168.192.7&nbsp;: réseau **B**&nbsp;;
    * 192.168.72.25&nbsp;: **AUCUN** (72 > 71).
    ////

1. Indiquer, pour les réseaux A et D, le nombre de machines qu’ils peuvent effectivement contenir au maximum.

    //// html | div.reponse
    * Réseau A&nbsp;: partie machine de 32 − 21 = 11 bits, soit 2^11^ − 2 = **2&nbsp;046** machines.
    * Réseau D&nbsp;: partie machine de 32 − 23 = 9 bits, soit 2^9^ − 2 = **510** machines.

    (On retire l’adresse du réseau et l’adresse de diffusion. Les interfaces des routeurs font partie de ces machines.)
    ////

</div>

Les réseaux sont agencés comme indiqué sur la figure 1, et interconnectés par trois routeurs R1 à R3. Les deux adresses IP de R2 sont indiquées, ainsi que l’une des deux adresses de R1 et l’une des deux adresses de R3.

![](assets/24-NSIG11BIS-2.1.svg){ .center-img }
/// caption
Figure 1. Quatre réseaux interconnectés par trois routeurs.
///

<div class="sl-steps" start="3" markdown>

1. Choisir les deux adresses IP manquantes pour R1 dans le réseau A et pour R3 dans le réseau B. Prendre la plus petite adresse IP disponible qui convienne à chaque fois.

    //// html | div.reponse
    * R1 dans le réseau A&nbsp;: la plus petite adresse est 192.168.64.1, et elle est libre (R2 a 192.168.64.2)&nbsp;: **192.168.64.1**.
    * R3 dans le réseau B&nbsp;: 192.168.192.1 est déjà prise par R2&nbsp;: **192.168.192.2**.
    ////

</div>

Les tables de routage de R1 et R3 sont les suivantes&nbsp;:

<div class="center-table" markdown>

| Réseau        | Masque        | Passerelle        | Hops/Sauts |
|:--------------|:--------------|:------------------|:----------:|
| 192.168.64.0  | 255.255.248.0 | 0.0.0.0           | 0          |
| 192.168.192.0 | 255.255.255.0 | 192.168.64.2 (R2) | 1          |
| 192.168.193.0 | 255.255.255.0 | 192.168.64.2 (R2) | 2          |
| 192.168.128.0 | 255.255.254.0 | 0.0.0.0           | 0          |

</div>
/// caption
Table de routage de R1
///

<div class="center-table" markdown>

| Réseau        | Masque        | Passerelle         | Hops/Sauts |
|:--------------|:--------------|:-------------------|:----------:|
| 192.168.64.0  | 255.255.248.0 | 192.168.192.1 (R2) | 1          |
| 192.168.192.0 | 255.255.255.0 | 0.0.0.0            | 0          |
| 192.168.193.0 | 255.255.255.0 | 0.0.0.0            | 0          |
| 192.168.128.0 | 255.255.254.0 | 192.168.192.1 (R2) | 2          |

</div>
/// caption
Table de routage de R3
///

<div class="sl-steps" start="4" markdown>

1. Compléter la table de routage de R2&nbsp;:

    /// html | div.center-table
    | Réseau       | Masque        | Passerelle | Hops/Sauts |
    |:-------------|:--------------|:----------:|:----------:|
    | 192.168.64.0 | 255.255.248.0 | 0.0.0.0    | 0          |
    | …            | …             | …          | …          |
    | …            | …             | …          | …          |
    | …            | …             | …          | …          |
    ///

    //// html | div.reponse
    R2 est directement relié à A et B&nbsp;; il atteint C par R3 et D par R1.

    /// html | div.center-table
    | Réseau        | Masque        | Passerelle         | Hops/Sauts |
    |:--------------|:--------------|:-------------------|:----------:|
    | 192.168.64.0  | 255.255.248.0 | 0.0.0.0            | 0          |
    | 192.168.192.0 | 255.255.255.0 | 0.0.0.0            | 0          |
    | 192.168.193.0 | 255.255.255.0 | 192.168.192.2 (R3) | 1          |
    | 192.168.128.0 | 255.255.254.0 | 192.168.64.1 (R1)  | 1          |
    ///
    ////

</div>

Afin de désengorger le réseau, un quatrième routeur (R4) est ajouté (figure 2) et ses adresses IP sont connues.

![](assets/24-NSIG11BIS-2.2.svg){ .center-img }
/// caption
Figure 2. Les réseaux sont maintenant reliés par quatre routeurs.
///

Initialement, la table de routage de R4 est&nbsp;:

<div class="center-table" markdown>

| Réseau        | Masque        | Passerelle | Hops/Sauts |
|:--------------|:--------------|:----------:|:----------:|
| 192.168.193.0 | 255.255.255.0 | 0.0.0.0    | 0          |
| 192.168.128.0 | 255.255.254.0 | 0.0.0.0    | 0          |

</div>

Le protocole RIP est maintenant utilisé pour construire dynamiquement les tables de routage des quatre routeurs en partant des tables statiques précédentes.

<div class="sl-steps" start="5" markdown>

1. Après que chaque routeur aura communiqué une seule fois sa table de routage aux routeurs voisins, le routeur R4 aura reçu les tables de routage de R1 et R3. Donner la nouvelle table de routage de R4 après ces échanges (présenter les tables comme aux questions précédentes).

    //// html | div.reponse
    Pour chaque route reçue, R4 ajoute 1 au nombre de sauts et ne la garde que si elle est meilleure que celle qu’il connaît&nbsp;:

    * de R1 (192.168.128.1)&nbsp;: A à 0 + 1 = 1 saut (nouveau), B à 1 + 1 = 2 sauts (nouveau), C et D moins bons que les routes directes&nbsp;;
    * de R3 (192.168.193.1)&nbsp;: B à 0 + 1 = 1 saut (meilleur que 2), A à 1 + 1 = 2 sauts (moins bon que 1), D moins bon.

    /// html | div.center-table
    | Réseau        | Masque        | Passerelle          | Hops/Sauts |
    |:--------------|:--------------|:--------------------|:----------:|
    | 192.168.193.0 | 255.255.255.0 | 0.0.0.0             | 0          |
    | 192.168.128.0 | 255.255.254.0 | 0.0.0.0             | 0          |
    | 192.168.64.0  | 255.255.248.0 | 192.168.128.1 (R1)  | 1          |
    | 192.168.192.0 | 255.255.255.0 | 192.168.193.1 (R3)  | 1          |
    ///
    ////

</div>

Un poste de travail est ajouté dans le réseau B. Son adresse IP est 192.168.192.17 et sa table de routage est statique (pas d’utilisation du protocole RIP sur le poste de travail)&nbsp;:

<div class="center-table" markdown>

| Réseau        | Masque        | Passerelle         |
|:--------------|:--------------|:-------------------|
| 192.168.192.0 | 255.255.255.0 | 0.0.0.0            |
| 0.0.0.0       | 0.0.0.0       | 192.168.192.1 (R2) |

</div>

<div class="sl-steps" start="6" markdown>

1. Le poste 192.168.192.17 ci-dessus essaie de joindre les nœuds 192.168.193.17, 192.168.129.17, 192.168.65.17 et 192.168.192.27. Dans chaque cas, indiquer quels seront les routeurs traversés, dans l’ordre, par les datagrammes IP.

    //// html | div.reponse
    Tout ce qui sort du réseau B passe d’abord par R2 (route par défaut du poste)&nbsp;:

    * 192.168.193.17 (réseau C)&nbsp;: **R2 puis R3**&nbsp;;
    * 192.168.129.17 (réseau D)&nbsp;: **R2 puis R1** (1 saut, contre 2 en passant par R3 et R4)&nbsp;;
    * 192.168.65.17 (réseau A)&nbsp;: **R2** seulement, directement relié à A&nbsp;;
    * 192.168.192.27 (réseau B)&nbsp;: **aucun routeur**, le destinataire est sur le même réseau local.
    ////

1. À présent, le réseau D doit être découpé en deux sous-réseaux de tailles égales. Indiquer l’adresse IP et le masque associés à chacun des deux sous-réseaux.

    //// html | div.reponse
    On allonge le masque d’un bit (/23 → /24)&nbsp;:

    * **192.168.128.0**, masque **255.255.255.0**&nbsp;;
    * **192.168.129.0**, masque **255.255.255.0**.
    ////

</div>

De ces deux sous-réseaux, celui dont le troisième octet est le plus faible est relié à R1 et R4. L’autre est uniquement relié à R1.

<div class="sl-steps" start="8" markdown>

1. En supposant que les tables de routage aient été retouchées suite à cette modification, indiquer quelles seront les nouvelles tables de routage de R1 et R4 après qu’elles auront été stabilisées par le protocole RIP. Si des adresses IP manquent, choisir des adresses possibles.

    //// html | div.reponse
    R1 garde 192.168.128.1 et R4 garde 192.168.128.2 dans le sous-réseau 192.168.128.0. R1 a besoin d’une nouvelle interface dans 192.168.129.0&nbsp;: on choisit **192.168.129.1**.

    /// html | div.center-table
    | Réseau        | Masque        | Passerelle         | Hops/Sauts |
    |:--------------|:--------------|:-------------------|:----------:|
    | 192.168.64.0  | 255.255.248.0 | 0.0.0.0            | 0          |
    | 192.168.128.0 | 255.255.255.0 | 0.0.0.0            | 0          |
    | 192.168.129.0 | 255.255.255.0 | 0.0.0.0            | 0          |
    | 192.168.192.0 | 255.255.255.0 | 192.168.64.2 (R2)  | 1          |
    | 192.168.193.0 | 255.255.255.0 | 192.168.128.2 (R4) | 1          |
    ///
    /// caption
    Table de routage de R1
    ///

    /// html | div.center-table
    | Réseau        | Masque        | Passerelle         | Hops/Sauts |
    |:--------------|:--------------|:-------------------|:----------:|
    | 192.168.193.0 | 255.255.255.0 | 0.0.0.0            | 0          |
    | 192.168.128.0 | 255.255.255.0 | 0.0.0.0            | 0          |
    | 192.168.64.0  | 255.255.248.0 | 192.168.128.1 (R1) | 1          |
    | 192.168.129.0 | 255.255.255.0 | 192.168.128.1 (R1) | 1          |
    | 192.168.192.0 | 255.255.255.0 | 192.168.193.1 (R3) | 1          |
    ///
    /// caption
    Table de routage de R4
    ///

    Pour R1, le réseau C passe désormais par R4 (1 saut) plutôt que par R2 (2 sauts). Pour R4, le réseau B à 1 saut peut passer par R3, mais aussi par R1 → R2, qui ferait 2 sauts.
    ////

</div>


## Exercice 3 – Trace GPS d’un trail

*Cet exercice porte sur la programmation Python (listes…), le traitement de données en table et les bases de données relationnelles.*

*Les deux parties sont indépendantes.*

### Partie A

Un trail est une course à pied en milieu naturel.

Une trace (ou trace GPS) est une liste d’au moins deux positions géographiques représentant un parcours.

Dans cet exercice, on souhaite réaliser un programme qui produit des statistiques intéressantes à partir d’une trace de trail.

La trace d’une course est stockée dans un fichier au format csv. Chaque ligne du fichier contient, dans cet ordre, la latitude en degrés Nord, la longitude en degrés Est (tous deux des nombres à virgule) puis l’altitude en mètres, et enfin une valeur d’horodatage ou *timestamp* (tous deux des entiers).

Voici un extrait typique de fichier csv&nbsp;:

```text
46.03494, 7.09953, 1457, 1689008478
46.03522, 7.09947, 1447, 1689008481
46.03588, 7.09885, 1440, 1689008484
46.03635, 7.09819, 1439, 1689008487
46.03695, 7.09812, 1433, 1689008490
...
```

La lecture du fichier est effectuée par le programme Python suivant (il n’est pas nécessaire de comprendre ce code pour pouvoir faire le sujet)&nbsp;:

```python
import csv
def lecture_trace_csv(filename):
    """
    Prend une chaîne de caractère (nom du fichier) en entrée
    et renvoie une liste contenant les données lues
    """
    tab_trace = []
    with open(filename, 'r') as f:
        csvreader = csv.reader(f, delimiter=',')
        for ligne in csvreader:
            tab_trace.append(ligne)
    return tab_trace
```

Ce code peut être utilisé ainsi&nbsp;:

```pycon
>>> tab_trace = lecture_trace_csv('track.csv')
>>> print(tab_trace)
[['46.03494', '7.09953', '1457', '1689008478'],
 ['46.03522', '7.09947', '1447', '1689008481'],
 ['46.03588', '7.09885', '1440', '1689008484'],
 ['46.03635', '7.09819', '1439', '1689008487'],
 ['46.03695', '7.09812', '1433', '1689008490']]
```

La variable `tab_trace` est donc une liste contenant des listes de quatre chaînes de caractères.

<div class="sl-steps" markdown>

1. L’altitude du premier point est `'1457'`. Cette chaîne peut être affichée ainsi&nbsp;: `print(tab_trace[0][2])`. Donner l’instruction permettant d’afficher la longitude du dernier point uniquement.

    //// html | div.reponse
    ```python
    print(tab_trace[-1][1])
    ```

    ou `print(tab_trace[len(tab_trace) - 1][1])`.
    ////

</div>

Pour réaliser des calculs sur les données de la trace, il est nécessaire de convertir les différentes valeurs en nombres (`float` pour la latitude et la longitude et `int` pour l’altitude et le timestamp).

Pour cela, on écrit une fonction `creation_trace`, prenant en paramètre une liste similaire à `tab_trace` et renvoyant une liste de dictionnaires, chaque dictionnaire contenant une position horodatée (avec les quatre clés `lat`, `lon`, `alt`, `tsp`)&nbsp;:

```pycon
>>> trace = creation_trace(tab_trace)
>>> for k in range(4):
        print(trace[k])
{'lat': 46.03494, 'lon': 7.09953, 'alt': 1457, 'tsp': 1689008478}
{'lat': 46.03522, 'lon': 7.09947, 'alt': 1447, 'tsp': 1689008481}
{'lat': 46.03588, 'lon': 7.09885, 'alt': 1440, 'tsp': 1689008484}
{'lat': 46.03635, 'lon': 7.09819, 'alt': 1439, 'tsp': 1689008487}
```

Noter que dans les dictionnaires, la latitude et la longitude sont des nombres à virgule flottante, alors que l’altitude et le timestamp sont des entiers.

<div class="sl-steps" start="2" markdown>

1. Compléter les lignes 6 à 8 de la fonction `creation_trace` ci-après.

    ```python linenums="1"
    def creation_trace(tab_trace):
        trace = []
        for enregistrement in tab_trace:
            pt = {}
            pt['lat'] = float(enregistrement[0])
            pt['lon'] = ...
            ...
            ...
            trace.append(pt)
        return trace
    ```

    //// html | div.reponse
    ```python linenums="6"
            pt['lon'] = float(enregistrement[1])
            pt['alt'] = int(enregistrement[2])
            pt['tsp'] = int(enregistrement[3])
    ```
    ////

</div>

Une nouvelle fonction doit prendre en paramètre une liste renvoyée par `creation_trace` et renvoyer une liste contenant les altitudes successives. Elle devra satisfaire l’assertion suivante (sur les données d’exemple)&nbsp;:

```pycon
# Calcul des altitudes pour les 4 premiers éléments de trace seulement
>>> alti = valeurs_altitude(trace)
>>> assert alti[0] == 1457
>>> assert alti[1] == 1447
>>> assert alti[2] == 1440
>>> assert alti[3] == 1439
```

<div class="sl-steps" start="3" markdown>

1. Compléter la fonction suivante, qui prend en paramètre une trace et renvoie la liste des altitudes successives&nbsp;:

    ```python linenums="1"
    def valeurs_altitude(trace):
        # Compléter avec autant de lignes que nécessaire
        ...
        ...
    ```

    //// html | div.reponse
    ```python linenums="1"
    def valeurs_altitude(trace):
        altitudes = []
        for pt in trace:
            altitudes.append(pt['alt'])
        return altitudes
    ```

    ou, par compréhension&nbsp;: `return [pt['alt'] for pt in trace]`.
    ////

</div>

On appelle **segment** d’une trace *t* tout couple *(p1, p2)* où *p1* et *p2* sont 2 points consécutifs de *t*. Ainsi, les *n* points d’une trace déterminent *n - 1* segments.

Le **dénivelé d’un segment** est la différence d’altitude entre le point final d’un segment et le point initial.

On appelle **dénivelé cumulé positif** d’une trace la somme des dénivelés pour les segments dont le dénivelé est positif et **dénivelé cumulé négatif** la somme des valeurs absolues des segments dont le dénivelé est négatif (voir figure 1).

![](assets/24-NSIG11BIS-3.1.svg){ .center-img }
/// caption
Figure 1. Calcul des dénivelés cumulés positif (pointillés épais) et négatif (traits pleins fins).
///

<div class="sl-steps" start="4" markdown>

1. Donner le code de la fonction `denivele` qui prend en paramètre une liste d’altitudes et renvoie un tuple contenant le dénivelé cumulé positif et le dénivelé cumulé négatif, qui sont tous deux des nombres positifs&nbsp;:

    ```pycon
    >>> denivele([1400, 1420, 1450, 1450, 1440, 1390, 1380, 1420])
    (90, 70)
    ```

    //// html | div.reponse
    ```python linenums="1"
    def denivele(altitudes):
        positif, negatif = 0, 0
        for i in range(len(altitudes) - 1):
            d = altitudes[i + 1] - altitudes[i]
            if d > 0:
                positif = positif + d
            else:
                negatif = negatif - d
        return (positif, negatif)
    ```

    (Quand `d` est négatif, `-d` est sa valeur absolue&nbsp;; quand `d` est nul, on ajoute 0.)
    ////

</div>

Les valeurs des horodatages (*timestamps*) sont des valeurs en secondes, exprimées à partir d’une date référence (1^er^ janvier 1970). La différence entre deux horodatages donne donc le temps écoulé entre les deux mesures en secondes.

Afin de refléter la difficulté d’un parcours, on souhaite disposer d’une nouvelle fonction qui prendra en paramètre une trace (liste renvoyée par `creation_trace`) et renverra un tuple de trois valeurs entières contenant&nbsp;: le nombre de secondes d’ascension, le nombre de secondes de descente, et le nombre de secondes sur plat, dans cet ordre.

Cette fonction pourra être utilisée ainsi (elle indique ici 190 secondes de montée, 233 secondes de descente et 22 secondes de plat)&nbsp;:

```pycon
>>> asc_desc(trace)
(190, 233, 22)
```

<div class="sl-steps" start="5" markdown>

1. Donner le code de la fonction `asc_desc`.

    //// html | div.reponse
    Pour chaque segment, on ajoute sa durée au compteur qui correspond au signe de son dénivelé&nbsp;:

    ```python linenums="1"
    def asc_desc(trace):
        montee, descente, plat = 0, 0, 0
        for i in range(len(trace) - 1):
            p1, p2 = trace[i], trace[i + 1]
            duree = p2['tsp'] - p1['tsp']
            if p2['alt'] > p1['alt']:
                montee = montee + duree
            elif p2['alt'] < p1['alt']:
                descente = descente + duree
            else:
                plat = plat + duree
        return (montee, descente, plat)
    ```
    ////

</div>

Soient deux points $A$ et $B$ définis par leur latitude et leur longitude. La distance qui les sépare à la surface du globe (sans tenir compte de l’altitude) est donnée par la formule&nbsp;:

$$
d = R \times \arccos\big(\sin(lat_A) \times \sin(lat_B) + \cos(lat_A) \times \cos(lat_B) \times \cos(long_A - long_B)\big)
$$

avec $R$ le rayon de la Terre en mètres (on pourra prendre 6371000 m), tous les angles exprimés en radians et $\arccos$ la fonction *arccosinus* (fonction réciproque de *cosinus*).

<div class="sl-steps" start="6" markdown>

1. Écrire une fonction nommée `distance(p1: dict, p2: dict)` qui prend en paramètre deux *points* (deux dictionnaires donc) et renvoie la distance qui les sépare en mètres.

    Les fonctions suivantes, du module `math`, peuvent être utiles&nbsp;:

    * `math.cos(a)`&nbsp;: renvoie le cosinus de l’angle `a` exprimé en radians&nbsp;;
    * `math.sin(a)`&nbsp;: renvoie le sinus de l’angle `a` exprimé en radians&nbsp;;
    * `math.acos(v)`&nbsp;: renvoie l’arc cosinus de `v`, en radians&nbsp;;
    * `math.radians(a)`&nbsp;: renvoie la valeur en radians d’un angle `a` donné en degrés.

    //// html | div.reponse
    Les latitudes et longitudes sont en degrés&nbsp;: il faut les convertir en radians.

    ```python linenums="1"
    import math

    def distance(p1: dict, p2: dict):
        R = 6371000
        lat_a, lat_b = math.radians(p1['lat']), math.radians(p2['lat'])
        lon_a, lon_b = math.radians(p1['lon']), math.radians(p2['lon'])
        v = (math.sin(lat_a) * math.sin(lat_b)
             + math.cos(lat_a) * math.cos(lat_b) * math.cos(lon_a - lon_b))
        return R * math.acos(v)
    ```

    (En pratique, les erreurs d’arrondi peuvent donner une valeur `v` très légèrement supérieure à 1 pour deux points identiques&nbsp;; on peut prendre `min(v, 1)` pour éviter une erreur de `math.acos`.)
    ////

1. En utilisant le théorème de Pythagore, proposer le code d’une fonction `distance_precise(p1: dict, p2: dict)` qui tient en plus compte de l’altitude des deux points pour le calcul de la distance (voir figure 2).

    ![](assets/24-NSIG11BIS-3.2.svg){ .center-img }
    /// caption
    Figure 2. Calcul de la distance en tenant compte de l’altitude.
    ///

    //// html | div.reponse
    La distance au sol et la différence d’altitude sont les deux côtés de l’angle droit&nbsp;; la distance cherchée est l’hypoténuse.

    ```python linenums="1"
    def distance_precise(p1: dict, p2: dict):
        d = distance(p1, p2)
        h = p2['alt'] - p1['alt']
        return math.sqrt(d ** 2 + h ** 2)
    ```
    ////

</div>

### Partie B

Des fichiers csv et les différentes fonctions écrites précédemment sont utilisés pour alimenter une base de données relationnelle. Cette base ne contient qu’une relation, nommée `trails`, dont voici un échantillon (les dénivelés sont en mètres, la distance est en kilomètres, et le temps est en heures)&nbsp;:

<div class="center-table" markdown>

| id | lieu          | dist | temps | denivele_p | denivele_n |
|:--:|:-------------:|:----:|:-----:|:----------:|:----------:|
| 1  | Mont Blanc    | 21.3 | 3     | 1919       | 1898       |
| 5  | Saint Pardoux | 24   | 2     | 40         | 40         |
| 2  | Mont Blanc    | 171  | 30    | 10000      | 10000      |
| 6  | Ile de Ré     | 92   | 7.5   | 320        | 320        |
| …  | …             | …    | …     | …          | …          |

</div>
/// caption
Relation trails
///

<div class="sl-steps" start="8" markdown>

1. Donner le résultat de la requête suivante dans le cas où la relation ne contient que les quatre enregistrements ci-dessus&nbsp;:

    ```sql
    SELECT lieu, dist FROM trails WHERE denivele_p > 1000;
    ```

    //// html | div.reponse
    /// html | div.center-table
    | lieu       | dist |
    |:----------:|:----:|
    | Mont Blanc | 21.3 |
    | Mont Blanc | 171  |
    ///
    ////

1. Donner la requête SQL permettant d’obtenir uniquement les `id` et les lieux (colonne `lieu`) des trails dont la distance dépasse 50 km.

    //// html | div.reponse
    ```sql
    SELECT id, lieu FROM trails WHERE dist > 50;
    ```
    ////

1. On suppose que si les dénivelés positifs et négatifs sont égaux, alors la course est une balade parfaite. En utilisant cette idée, donner une requête SQL permettant d’afficher le lieu et la distance, et uniquement cela, de toutes les courses qui ne sont pas des balades parfaites.

    //// html | div.reponse
    ```sql
    SELECT lieu, dist FROM trails WHERE denivele_p <> denivele_n;
    ```

    (`!=` est aussi accepté par la plupart des SGBD.) Sur l’échantillon, seule la course 1 (Mont Blanc, 21.3) est renvoyée.
    ////

1. Donner la requête SQL affichant la distance cumulée de tous les trails dont le dénivelé cumulé positif est supérieur à 1000 m (sur l’échantillon de tableau ci-dessus, la réponse serait 192.3).

    N.B.&nbsp;: on rappelle que si `c` est une colonne d’une relation contenant des données numériques, la requête suivante&nbsp;: `SELECT sum(c) FROM rel` renvoie la somme des valeurs figurant dans la colonne `c` de la relation `rel`.

    //// html | div.reponse
    ```sql
    SELECT SUM(dist) FROM trails WHERE denivele_p > 1000;
    ```

    Sur l’échantillon&nbsp;: 21.3 + 171 = 192.3.
    ////

</div>
