---
hide:
  - navigation
---

[:lucide-arrow-left: Retour aux sujets](../index.md#sujets-2025){ .retour }

# Sujet 2025 Métropole Jour 1 (remplacement)

/// html | div.pdf-links
[:lucide-file-down: Sujet complet](../pdfs/25-NSIJ1ME3.pdf){ download="25-NSIJ1ME3.pdf" }
[:lucide-file-down: Exercice 1](../pdfs/25-NSIJ1ME3-1.pdf){ download="25-NSIJ1ME3-1.pdf" }
[:lucide-file-down: Exercice 2](../pdfs/25-NSIJ1ME3-2.pdf){ download="25-NSIJ1ME3-2.pdf" }
[:lucide-file-down: Exercice 3](../pdfs/25-NSIJ1ME3-3.pdf){ download="25-NSIJ1ME3-3.pdf" }
///


## Exercice 1 – Adressage IP et routage

*Cet exercice porte sur la programmation, les réseaux et les protocoles de routage.*

**Rappels&nbsp;:**

Une adresse IPv4 est composée de 4 octets, soit 32 bits. Elle est notée `a.b.c.d`, où `a`, `b`, `c` et `d` sont les écritures décimales des valeurs des 4 octets. Cette écriture est nommée notation décimale pointée.

La notation `a.b.c.d/n` est appelée notation CIDR (Classless Inter Domain Routing), l’entier `n` représentant le masque du réseau. Les `n` premiers bits à gauche dans l’adresse IP représentent la partie réseau, les bits à droite qui suivent représentent la partie machine.

* L’adresse IPv4 dont tous les bits de la partie machine sont à 0 est appelée adresse du réseau.
* L’adresse IPv4 dont tous les bits de la partie machine sont à 1 est appelée adresse de diffusion.
* Le masque du réseau est composé de 4 octets&nbsp;: les `n` premiers bits à gauche sont égaux à 1 et les bits à droite qui suivent sont égaux à 0.

Dans un réseau informatique, lorsqu’une machine cherche à transmettre des données à une autre machine, elle les transmet sans passer par un routeur si le destinataire fait partie du même réseau, sinon, elle transmet les données à un routeur qui fait office de passerelle entre les différents réseaux.

Dans le schéma réseau de la figure 1, toutes les machines du réseau `192.168.1.0/24` ont pour adresse de passerelle celle de l’interface `G0` du routeur `R1`, soit `192.168.1.254`.

![](assets/25-NSIJ1ME3-1.1.svg){ .center-img }
/// caption
Figure 1. Réseau.
///

<div class="sl-steps" markdown>

1. Donner le nom, ainsi que l’interface, du routeur qui constitue la passerelle pour les machines du réseau `192.168.2.0/24`.

    //// html | div.reponse
    Le routeur **R2**, par son interface **G0**.
    ////

</div>

La politique d’attribution des adresses IP dans les réseaux nous impose de choisir la dernière adresse IP disponible dans le réseau pour la passerelle. Ainsi, dans le réseau `192.168.1.0/24`, la passerelle a pour adresse IP `192.168.1.254`.

<div class="sl-steps" start="2" markdown>

2. Donner l’adresse IP à attribuer à la passerelle du réseau `172.16.0.0/16`.

    //// html | div.reponse
    Les deux derniers octets forment la partie machine. L’adresse de diffusion est 172.16.255.255, donc la dernière adresse disponible est **172.16.255.254**.
    ////

</div>

Dans le réseau `50.50.50.4/30`, l’interface `G2` du routeur `R1` a pour adresse IP `50.50.50.5`.

<div class="sl-steps" start="3" markdown>

3. Lister les quatre adresses du réseau `50.50.50.4/30` et attribuer une adresse IP à l’interface `G0` du routeur `R4`.

    //// html | div.reponse
    Avec un masque /30, il reste 2 bits pour la partie machine, soit 4 adresses&nbsp;:

    * 50.50.50.4&nbsp;: adresse du réseau&nbsp;;
    * 50.50.50.5&nbsp;: interface G2 de R1&nbsp;;
    * 50.50.50.6&nbsp;: seule adresse restante, à attribuer à l’interface **G0 de R4**&nbsp;;
    * 50.50.50.7&nbsp;: adresse de diffusion.
    ////

</div>

Pour choisir la bonne interface de sortie, la passerelle utilise une table de routage qui identifie une interface par où sortir pour trouver le réseau de destination des données et un nombre appelé métrique qui représente le coût de la liaison. Cette métrique dépend du type de routage mis en œuvre, manuel (statique) ou automatique (protocoles RIP, OSPF, …). Dans le cas d’un routage automatique utilisant le protocole RIP, la métrique correspond au nombre minimum de routeurs à traverser pour joindre le réseau de destination.

<div class="sl-steps" start="4" markdown>

4. Recopier et compléter les lignes manquantes de la table de routage du routeur R1 dans le cas d’un routage automatique utilisant le protocole RIP. En cas d’égalité de métrique, on choisira l’interface de numéro le plus faible.

    /// html | div.center-table
    | Réseau de destination | Interface de sortie | Métrique |
    |:---:|:---:|:---:|
    | 192.168.1.0/24 | G0 | 0 |
    | 192.168.2.0/24 | | |
    | 192.168.3.0/24 | | |
    | 172.16.0.0/16 | G2 | 2 |
    | 10.0.0.0/8 | G1 | 1 |
    | 50.50.50.0/30 | G1 | 0 |
    | 50.50.50.4/30 | G2 | 0 |
    | 50.50.50.8/30 | G3 | 0 |
    | 50.50.50.12/30 | G2 | 1 |
    | 50.50.50.16/30 | G3 | 1 |
    | 50.50.50.20/30 | | |
    | 50.50.50.24/30 | | |
    ///

    //// html | div.reponse
    /// html | div.center-table
    | Réseau de destination | Interface de sortie | Métrique |
    |:---:|:---:|:---:|
    | 192.168.2.0/24 | G3 | 1 |
    | 192.168.3.0/24 | G3 | 2 |
    | 50.50.50.20/30 | G1 | 1 |
    | 50.50.50.24/30 | G2 | 1 |
    ///

    * 192.168.2.0/24 est relié à R2 (accessible par G3), et 192.168.3.0/24 à R3, derrière R2.
    * 50.50.50.20/30 relie R4 et R5&nbsp;: on l’atteint en traversant un routeur par G1 (R5) ou par G2 (R4)&nbsp;; on choisit G1.
    * 50.50.50.24/30 relie R4 et R6&nbsp;: on l’atteint par R4 (G2).
    ////

</div>

On décide de modéliser la table de routage du routeur R1 par un tableau de triplets contenant l’adresse du réseau de destination et son masque en notation CIDR (sous forme d’un quintuplet), le nom de l’interface de sortie vers le réseau de destination et la métrique.

<div class="sl-steps" start="5" markdown>

5. Recopier et compléter les lignes manquantes pour définir le tableau `t_routage` pour qu’il modélise complètement la table de routage du routeur R1 (vous écrirez les numéros de lignes complétées).

    ```python linenums="1"
    t_routage = [ ((192, 168, 1, 0, 24), 'G0', 0),
                  ...,
                  ...,
                  ((172, 16, 0, 0, 16), 'G2', 2),
                  ((10,    0, 0, 0, 8), 'G1', 1),
                  ((50,   50, 50, 0, 30), 'G1', 0),
                  ((50,   50, 50, 4, 30), 'G2', 0),
                  ((50,   50, 50, 8, 30), 'G3', 0),
                  ((50,   50, 50, 12, 30), 'G2', 1),
                  ((50,   50, 50, 16, 30), 'G3', 1),
                  ...,
                  ...
                ]
    ```

    //// html | div.reponse
    ```python linenums="2"
                  ((192, 168, 2, 0, 24), 'G3', 1),
                  ((192, 168, 3, 0, 24), 'G3', 2),
    ```

    ```python linenums="11"
                  ((50,   50, 50, 20, 30), 'G1', 1),
                  ((50,   50, 50, 24, 30), 'G2', 1)
    ```
    ////

</div>

On trouve l’adresse du réseau auquel appartient une adresse IP en appliquant un opérateur ET bit à bit entre l’adresse IP et le masque de sous-réseau.

Par exemple, pour trouver le réseau auquel appartient l’adresse IP `192.168.1.10/24` on fait&nbsp;:

```text
adresse IP :        11000000.10101000.00000001.00001010
masque     :        11111111.11111111.11111111.00000000
           &        -----------------------------------
                    11000000.10101000.00000001.00000000
```

On peut conclure que l’adresse IP `192.168.1.10/24` appartient au réseau `192.168.1.0/24`.

On dispose d’une fonction `et_bit_a_bit` qui renvoie le résultat de l’opération ET bit à bit entre deux entiers. Ainsi `et_bit_a_bit(10, 252)` renverra 8 car $8 = (0000\,1000)_2$, $10 = (0000\,1010)_2$ et $252 = (1111\,1100)_2$.

De plus, on dispose d’une fonction `mask_for_size(size)` qui prend en paramètre un entier `size` qui représente un masque de sous-réseau en notation CIDR et le renvoie en notation décimale sous la forme d’un quadruplet $(a, b, c, d)$ d’entiers compris entre 0 et 255.

Exemples&nbsp;:

```pycon
>>> mask_for_size(24)
(255, 255, 255, 0)
>>> mask_for_size(26)
(255, 255, 255, 192)
```

<div class="sl-steps" start="6" markdown>

6. Donner la sortie de l’exécution du code suivant.

    ```pycon
    >>> mask_for_size(30)
    ```

    //// html | div.reponse
    ```pycon
    (255, 255, 255, 252)
    ```

    Le dernier octet vaut `11111100`, soit 252.
    ////

7. Déterminer à quel réseau appartient l’adresse IP `50.50.50.6/30` en écrivant l’opération ET bit à bit effectuée. On convertira 50 et 6 en binaire.

    //// html | div.reponse
    50 = 32 + 16 + 2 s’écrit `00110010` et 6 s’écrit `00000110`&nbsp;:

    ```text
    adresse IP :        00110010.00110010.00110010.00000110
    masque     :        11111111.11111111.11111111.11111100
               &        -----------------------------------
                        00110010.00110010.00110010.00000100
    ```

    L’adresse appartient au réseau **50.50.50.4/30**.
    ////

8. Recopier et compléter la fonction `is_in_network(address, network)` qui prend en paramètres une adresse IP `address` et l’adresse d’un réseau `network`, chacune fournie sous la forme d’un tuple, et qui renvoie `#!py True` si l’adresse IP appartient au réseau, et `#!py False` sinon.

    Exemples&nbsp;:

    ```pycon
    >>> is_in_network((192, 168, 1, 1), (192, 168, 1, 0, 24))
    True
    >>> is_in_network((192, 168, 1, 1), (192, 168, 2, 0, 24))
    False
    ```

    ```python linenums="1"
    def is_in_network(address, network):
        network_mask = mask_for_size(...)
        for i in range(4):
            if et_bit_a_bit(network_mask[i], address[i]) != ...:
                return ...
        return ...
    ```

    //// html | div.reponse
    ```python linenums="1"
    def is_in_network(address, network):
        network_mask = mask_for_size(network[4])
        for i in range(4):
            if et_bit_a_bit(network_mask[i], address[i]) != network[i]:
                return False
        return True
    ```
    ////

</div>

Le routeur sélectionne l’interface de sortie vers le réseau auquel appartient l’adresse IP de destination.

<div class="sl-steps" start="9" markdown>

9. Écrire la fonction `choose_interface(t_routage, destination_ip)` qui prend en paramètres un tableau `t_routage` qui modélise une table de routage et un quadruplet `destination_ip` qui représente une adresse IP, et qui renvoie l’interface de sortie du routeur si l’adresse IP `destination_ip` est dans un des réseaux présents dans `t_routage`. Si l’adresse IP de destination n’est pas présente, la fonction renvoie `#!py None`.

    Exemples&nbsp;:

    ```pycon
    >>> choose_interface(t_routage, (192, 168, 1, 12))
    G0
    >>> choose_interface(t_routage, (192, 168, 5, 12))
    None
    ```

    //// html | div.reponse
    ```python
    def choose_interface(t_routage, destination_ip):
        for reseau, interface, metrique in t_routage:
            if is_in_network(destination_ip, reseau):
                return interface
        return None
    ```
    ////

</div>

Dans le cas d’un routage automatique utilisant le protocole OSPF, la métrique tient compte du débit des liaisons dont le coût est calculé selon la formule suivante (le débit est donné en bits/seconde)&nbsp;:

$$\text{coût} = \frac{10^{10}}{\text{Débit}}$$

Les débits des liaisons entre les routeurs sont donnés ci-dessous&nbsp;:

<div class="center-table" markdown>
| Liaisons inter-routeurs | Type | Débit |
|:---:|:---:|:---:|
| R1 - R2 | Gigabit Ethernet | 1 Gb/s |
| R1 - R4 | Fast Ethernet | 100 Mb/s |
| R1 - R5 | Gigabit Ethernet | 1 Gb/s |
| R2 - R3 | Gigabit Ethernet | 1 Gb/s |
| R2 - R4 | Fibre | 10 Gb/s |
| R4 - R5 | Gigabit Ethernet | 1 Gb/s |
| R4 - R6 | Fibre | 10 Gb/s |
</div>

<div class="sl-steps" start="10" markdown>

10. Calculer les coûts des trois types de liaisons.

    //// html | div.reponse
    * Fast Ethernet&nbsp;: $\dfrac{10^{10}}{10^8} = 100$&nbsp;;
    * Gigabit Ethernet&nbsp;: $\dfrac{10^{10}}{10^9} = 10$&nbsp;;
    * Fibre&nbsp;: $\dfrac{10^{10}}{10^{10}} = 1$.
    ////

11. Recopier et compléter les lignes manquantes de la table de routage du routeur R1 dans le cas d’un routage automatique utilisant le protocole OSPF. Un réseau directement connecté au routeur a une métrique de 0, sinon, la métrique est le coût minimum pour joindre le réseau de destination.

    /// html | div.center-table
    | Réseau de destination | Interface de sortie | Métrique |
    |:---:|:---:|:---:|
    | 192.168.1.0/24 | G0 | 0 |
    | 192.168.2.0/24 | | |
    | 192.168.3.0/24 | G3 | 20 |
    | 172.16.0.0/16 | | |
    | 10.0.0.0/8 | | |
    | 50.50.50.0/30 | G1 | 0 |
    | 50.50.50.4/30 | G2 | 0 |
    | 50.50.50.8/30 | G3 | 0 |
    | 50.50.50.12/30 | G3 | 10 |
    | 50.50.50.16/30 | G3 | 10 |
    | 50.50.50.20/30 | | |
    | 50.50.50.24/30 | G3 | 11 |
    ///

    //// html | div.reponse
    Coûts minimaux depuis R1&nbsp;: R2 et R5 à 10, R4 à 11 (par R2, au lieu de 100 en direct), R6 à 12, R3 à 20.

    /// html | div.center-table
    | Réseau de destination | Interface de sortie | Métrique |
    |:---:|:---:|:---:|
    | 192.168.2.0/24 | G3 | 10 |
    | 172.16.0.0/16 | G3 | 12 |
    | 10.0.0.0/8 | G1 | 10 |
    | 50.50.50.20/30 | G1 | 10 |
    ///

    Le réseau 172.16.0.0/16 est derrière R6&nbsp;: R1 → R2 → R4 → R6 coûte 10 + 1 + 1 = 12. Le réseau 50.50.50.20/30 est atteint en arrivant à R5 (coût 10) plutôt qu’à R4 (coût 11).
    ////

</div>

## Exercice 2 – Cases constructibles d’une carte

*Cet exercice porte sur l’algorithmique, les listes et la programmation dynamique.*

Dans un jeu de stratégie, la carte est un carré de $n \times n$ cases, où $n$ est un entier strictement positif. Certaines cases sont dites constructibles, d’autres ne le sont pas. Toutes les cartes contiennent au moins une case constructible.

Une telle carte est représentée en Python par une liste de listes. Les cases constructibles sont représentées par des cellules contenant la valeur 1, celles qui sont non constructibles par des cellules contenant la valeur 0. On fournit ci-dessous la représentation d’une carte pour laquelle $n$ est égal à 5&nbsp;:

```python
carte_A = [
    [0, 0, 1, 1, 1],
    [1, 1, 0, 1, 1],
    [0, 1, 1, 1, 0],
    [0, 1, 1, 1, 0],
    [0, 1, 1, 1, 0],
]
```

Une base dans la carte est un carré formé de cases constructibles. On cherche à construire la plus grande base possible, ce qui revient donc à trouver un plus grand carré, inclus dans la carte, ne contenant que des valeurs 1. Il peut en exister plusieurs.

Dans la carte précédente, la plus grande base possible est un carré de 3 cases de côté, son coin supérieur gauche est la cellule `carte_A[2][1]`, de coordonnées `(2,1)`. On dit que cette base est issue de la cellule `carte_A[2][1]` et que sa taille vaut 3.

### Partie A

On considère la `carte_B` donnée ci-dessous.

```python
carte_B = [
    [1, 1, 1, 1],
    [0, 1, 1, 1],
    [0, 1, 1, 1],
    [1, 0, 1, 1],
]
```

<div class="sl-steps" markdown>

1. Donner la taille de la plus grande base carrée ainsi que les coordonnées de la cellule dont elle est issue.

    //// html | div.reponse
    Taille **3**, issue de la cellule de coordonnées **(0, 1)** (lignes 0 à 2, colonnes 1 à 3). La carte entière n’est pas constructible et c’est le seul carré de taille 3 constructible.
    ////

</div>

Afin de répondre à ce problème, on envisage une recherche exhaustive de solution. Cela signifie que l’on teste tous les carrés inclus dans la carte initiale afin de vérifier s’ils ne contiennent que des cases constructibles. On considère dans un premier temps le carré de taille `n`, puis les quatre carrés de taille `n - 1` et ainsi de suite jusqu’aux carrés de taille 1. Dès que l’on trouve un carré constructible, on renvoie sa taille et les coordonnées de son coin supérieur gauche.

<div class="sl-steps" start="2" markdown>

2. On considère un entier `taille` strictement positif. Déterminer la somme des valeurs de toutes les cellules d’un carré constructible de `taille` cases de côté.

    //// html | div.reponse
    Le carré contient `taille` × `taille` cellules, toutes égales à 1&nbsp;: la somme vaut $\text{taille}^2$.
    ////

</div>

La fonction `est_constructible` prend en paramètres&nbsp;:

* la liste de listes `carte` représentant la carte&nbsp;;
* les entiers `i_coin` et `j_coin` indiquant les coordonnées de la cellule dont est issu le carré considéré (`i_coin` est l’indice de la ligne et `j_coin` celui de la colonne)&nbsp;;
* l’entier positif `taille` indiquant la taille de ce carré.

Cette fonction renvoie `#!py True` si le carré décrit par les paramètres est constructible, `#!py False` dans le cas contraire.

Cette fonction n’a pas besoin de vérifier que les coordonnées et la taille passées en paramètres définissent toujours un carré valide dont toutes les cases sont incluses dans la carte. On suppose que c’est toujours le cas.

<div class="sl-steps" start="3" markdown>

3. Compléter le code de la fonction `est_constructible`.

    ```python linenums="1"
    def est_constructible(carte, i_coin, j_coin, taille):
        s = 0
        for i in range(i_coin, i_coin + taille):
            for j in range(..., ...):
                s = ...
        ... # Plusieurs lignes possibles
    ```

    //// html | div.reponse
    ```python linenums="1"
    def est_constructible(carte, i_coin, j_coin, taille):
        s = 0
        for i in range(i_coin, i_coin + taille):
            for j in range(j_coin, j_coin + taille):
                s = s + carte[i][j]
        return s == taille * taille
    ```
    ////

</div>

La fonction `plus_grande_base_exhaustive` prend en paramètre la liste de listes `carte` représentant une carte et renvoie un triplet `(taille, i, j)` dans lequel `taille` est la taille d’un carré constructible de taille maximale et `i` et `j` sont les coordonnées de son coin supérieur gauche.

Cette fonction utilise la méthode exhaustive décrite plus haut.

On rappelle qu’une carte contient toujours au moins une case constructible et que cette fonction renverra donc toujours un résultat.

<div class="sl-steps" start="4" markdown>

4. Compléter le code de la fonction `plus_grande_base_exhaustive`.

    ```python linenums="1"
    def plus_grande_base_exhaustive(carte):
        n = len(carte)
        # les tailles vont de n à 1, de -1 en -1
        for taille in range(n, 0, -1):
            i = 0
            while i + taille <= n:
                j = ...
                while ...:
                    if est_constructible(...):
                        return (taille, i, j)
                    j = ...
                i = i + 1
    ```

    //// html | div.reponse
    ```python linenums="7"
                j = 0
                while j + taille <= n:
                    if est_constructible(carte, i, j, taille):
                        return (taille, i, j)
                    j = j + 1
    ```
    ////

</div>

Un décompte du nombre de carrés à étudier dans le pire des cas en fonction de la taille de la carte initiale permet de construire la figure 1 ci-dessous.

![](assets/25-NSIJ1ME3-2.1.svg){ .center-img }
/// caption
Figure 1. Nombre de carrés à étudier en fonction de la largeur de la carte.
///

<div class="sl-steps" start="5" markdown>

5. Expliquer pourquoi cette approche exhaustive est inapplicable dans le cas de grandes cartes.

    //// html | div.reponse
    Le nombre de carrés à étudier croît très vite&nbsp;: il y a $(n - t + 1)^2$ carrés de taille $t$, soit $1^2 + 2^2 + \dots + n^2 = \frac{n(n+1)(2n+1)}{6}$ au total, de l’ordre de $n^3/3$ (déjà 9 millions pour $n = 300$, plus de 300 millions pour $n = 1000$). De plus, tester un carré de taille $t$ demande $t^2$ additions&nbsp;: le coût total est encore plus élevé (de l’ordre de $n^4$). Pour une grande carte, le temps de calcul devient prohibitif.
    ////

</div>

### Partie B

On souhaite désormais résoudre ce problème en utilisant la programmation dynamique. Pour cela, on construit une liste de listes auxiliaire `aux` de mêmes dimensions que la carte et telle que `aux[i][j]` contienne la taille de la plus grande base (carrée) issue de `carte[i][j]`.

En reprenant l’exemple de `carte_A`, on obtient la liste de listes `aux_A`&nbsp;:

```python
carte_A = [
    [0, 0, 1, 1, 1],
    [1, 1, 0, 1, 1],
    [0, 1, 1, 1, 0],
    [0, 1, 1, 1, 0],
    [0, 1, 1, 1, 0],
]
aux_A = [
    [0, 0, 1, 2, 1],
    [1, 1, 0, 1, 1],
    [0, 3, 2, 1, 0],
    [0, 2, 2, 1, 0],
    [0, 1, 1, 1, 0],
]
```

`aux_A[2][1]` contient la valeur 3 car la plus grande base issue de la cellule `carte_A[2][1]` a une taille de 3.

Une fois la liste de listes auxiliaire `aux` remplie, on détermine la taille et les coordonnées de la plus grande base (carrée) de la carte en cherchant la valeur maximale dans `aux`.

<div class="sl-steps" start="6" markdown>

6. Déterminer la liste auxiliaire `aux_B` associée à la carte représentée par `carte_B`.

    ```python
    carte_B = [
        [1, 1, 1, 1],
        [0, 1, 1, 1],
        [0, 1, 1, 1],
        [1, 0, 1, 1],
    ]
    ```

    //// html | div.reponse
    ```python
    aux_B = [
        [1, 3, 2, 1],
        [0, 2, 2, 1],
        [0, 1, 2, 1],
        [1, 0, 1, 1],
    ]
    ```
    ////

</div>

On considère une carte `carte_C` de taille 6 ainsi que la liste auxiliaire `aux_C` associée. Seules certaines valeurs sont données ci-dessous.

```python
carte_C = [
    [..., ..., ...,   0, ..., ...],
    [  1, ..., ..., ..., ..., ...],
    [..., ..., ..., ..., ..., ...],
    [..., ..., ...,   1, ..., ...],
    [  1, ..., ..., ..., ..., ...],
    [..., ..., ..., ..., ..., ...],
]
aux_C = [
    [..., ..., ...,   a,   2, ...],
    [  b,   0, ...,   1,   1, ...],
    [  3,   2, ..., ..., ..., ...],
    [..., ..., ...,   c,   2, ...],
    [  d,   2, ...,   2,   2, ...],
    [  1,   1, ..., ..., ..., ...],
]
```

<div class="sl-steps" start="7" markdown>

7. Déterminer les valeurs des coefficients `a`, `b`, `c` et `d`.

    //// html | div.reponse
    * `a` = **0**, car `carte_C[0][3]` vaut 0&nbsp;;
    * `b` = 1 + min(3, 0, 2) = **1**, car `carte_C[1][0]` vaut 1 (cellules en dessous, à droite et en diagonale)&nbsp;;
    * `c` = 1 + min(2, 2, 2) = **3**, car `carte_C[3][3]` vaut 1&nbsp;;
    * `d` = 1 + min(1, 2, 1) = **2**, car `carte_C[4][0]` vaut 1.
    ////

</div>

Pour une liste de listes `carte` donnée, lorsqu’on construit la liste auxiliaire `aux` associée, on commence par remplir les cellules de la dernière ligne et de la dernière colonne de `aux` en recopiant celles de `carte`.

On admet de façon générale que, pour toutes les autres cellules, si `carte[i][j]` vaut 0 alors `aux[i][j]` prend aussi la valeur 0, et, si `carte[i][j] = 1`, alors `aux[i][j]` se calcule à l’aide de l’expression suivante&nbsp;:

```python
1 + min(aux[i + 1][j], aux[i][j + 1], aux[i + 1][j + 1])
```

<div class="sl-steps" start="8" markdown>

8. Recopier et compléter les lignes 8, 9, 14 et 15 de la fonction `calcule_aux` qui prend en paramètre une liste de liste `carte` et renvoie la liste auxiliaire associée.

    ```python linenums="1"
    def calcule_aux(carte):
        n = len(carte)
        aux = [[0 for j in range(n)] for i in range(n)]

        # Remplissage de la dernière ligne
        # et de la dernière colonne
        for k in range(n):
            aux[n - 1][k] = ...
            aux[...][...] = ...

        # On complète les lignes de bas en haut
        for i in range(n - 2, -1, -1):
            # On complète les colonnes de droite à gauche
            for j in range(...):
                if ...:
                    aux[i][j] = 1 + min(aux[i + 1][j],
                                        aux[i][j + 1],
                                        aux[i + 1][j + 1])
        return aux
    ```

    //// html | div.reponse
    ```python linenums="8"
            aux[n - 1][k] = carte[n - 1][k]
            aux[k][n - 1] = carte[k][n - 1]
    ```

    ```python linenums="14"
            for j in range(n - 2, -1, -1):
                if carte[i][j] == 1:
    ```

    Les cellules où `carte[i][j]` vaut 0 gardent la valeur 0 de l’initialisation.
    ////

</div>

La fonction `plus_grande_base` prend en paramètre une liste de listes `carte` et renvoie la taille et les coordonnées du coin supérieur gauche d’une base de taille maximale. Cette fonction utilise la liste auxiliaire `aux` renvoyée par l’appel `calcule_aux(carte)`.

<div class="sl-steps" start="9" markdown>

9. Compléter la fonction `plus_grande_base` à partir de la ligne 7. Il est possible d’écrire plusieurs lignes.

    ```python linenums="1"
    def plus_grande_base(carte):
        n = len(carte)
        aux = calcule_aux(carte)
        taille_max = aux[0][0]
        i_max = 0
        j_max = 0
        ...
    ```

    //// html | div.reponse
    ```python linenums="7"
        for i in range(n):
            for j in range(n):
                if aux[i][j] > taille_max:
                    taille_max = aux[i][j]
                    i_max = i
                    j_max = j
        return (taille_max, i_max, j_max)
    ```
    ////

</div>

`carte_1000` est la liste représentant une carte de 1&nbsp;000 × 1&nbsp;000 cases et `carte_3000` celle représentant une carte de 3&nbsp;000 × 3&nbsp;000 cases.

L’appel `plus_grande_base(carte_1000)` s’exécute en 0,4 seconde.

<div class="sl-steps" start="10" markdown>

10. Parmi les durées suivantes, indiquer celle qui permet d’estimer le temps d’exécution de l’appel `plus_grande_base(carte_3000)`&nbsp;:

    * 0,4 seconde&nbsp;;
    * 1,2 seconde&nbsp;;
    * 3,6 secondes.

    Justifier.

    //// html | div.reponse
    **3,6 secondes.** `calcule_aux` puis la recherche du maximum traitent chaque cellule un nombre constant de fois&nbsp;: le coût est proportionnel au nombre de cellules $n^2$. En multipliant la largeur par 3, on multiplie le nombre de cellules par 9, donc le temps par environ 9&nbsp;: $9 \times 0{,}4 = 3{,}6$ s.
    ////

</div>

## Exercice 3 – Plantes&nbsp;: SQL, motifs et classification

*Cet exercice porte sur le langage SQL, sur la programmation en Python et la recherche textuelle.*

Le sujet d’une étude porte sur les papillons, la corrélation entre leur présence et celle de certaines plantes ainsi que sur la classification de nouvelles espèces.

### Partie A&nbsp;: corrélation avec la présence des plantes

Dans cet exercice, on pourra utiliser les clauses du langage SQL pour&nbsp;:

* construire des requêtes d’interrogation à l’aide de `#!sql SELECT`, `#!sql FROM`, `#!sql WHERE` (avec les opérateurs logiques `#!sql AND`, `#!sql OR`), `#!sql JOIN ... ON`&nbsp;;
* construire des requêtes d’insertion et de mise à jour à l’aide de `#!sql UPDATE`, `#!sql INSERT`.

Dans le cadre de cette étude, une base de données `faune_flore.db` a été créée pour étudier la corrélation entre la présence d’espèces de papillons et celle de certaines plantes. Cette base de données regroupe les tables `papillon`, `plante` et `zone_geographique`.

La table `papillon` comporte les informations suivantes&nbsp;:

* l’identification du papillon (`num`)&nbsp;;
* le nom commun du papillon (`nomCo`)&nbsp;;
* le nom scientifique du papillon (`nomSc`)&nbsp;;
* la taille moyenne du papillon en millimètres (`taille`)&nbsp;;
* le principal habitat du papillon (`habitat`)&nbsp;;
* la zone géographique où le papillon est le plus présent (`zone`). Cet attribut fait référence à l’attribut `num` de la table `zone_geographique`.

Un extrait de cette table est donné ci-après.

<div class="center-table" markdown>
| num | nomCo | nomSc | taille | habitat | zone |
|:---:|:---:|:---:|:---:|:---:|:---:|
| 458 | Monarque | Danaus plexippu | 100 | Prairies | 3 |
| 459 | Citron de Provence | Gonepteryx cleopatra | 30 | Prairies | 1 |
| 460 | Paon-du-jour | Aglais io | 6 | Jardins | 6 |
| 461 | Machaon | Papilio machaon | 85 | Forêts | 2 |
| 462 | Petite Tortue | Aglais urticae | 30 | Prairies | 5 |
| 463 | Robert-le-Diable | Polygonia c-album | 25 | Forêts | 4 |
</div>
/// caption
Table `papillon`
///

La table `plante` comporte les informations suivantes&nbsp;:

* l’identification de la plante (`num`)&nbsp;;
* le nom commun de la plante (`nomCo`)&nbsp;;
* le nom scientifique de la plante (`nomSc`)&nbsp;;
* le principal habitat de la plante (`habitat`)&nbsp;;
* la zone géographique où elle est la plus présente (`zone`). Cet attribut fait référence à l’attribut `num` de la table `zone_geographique`.

Un extrait de la table `plante` est donné ci-dessous.

<div class="center-table" markdown>
| num | nomCo | nomSc | habitat | zone |
|:---:|:---:|:---:|:---:|:---:|
| 128 | Orchidée Phalaenopsis | Phalaenopsis | Forêts | 5 |
| 129 | Bambou | Bambusoideae | Forêts | 3 |
| 130 | Rose | Rosa | Haies | 2 |
| 131 | Lilas | Syringa | Haies | 6 |
| 132 | Coquelicot | Papaver rhoeas | Jardins | 4 |
| 133 | Lavande | Lavandula | Collines | 1 |
</div>
/// caption
Table `plante`
///

La table `zone_geographique` contient les informations suivantes&nbsp;:

* l’identification de la zone géographique (`num`)&nbsp;;
* le nom de la zone (`zone`).

Un extrait de la table `zone_geographique` est donné ci-après.

<div class="center-table" markdown>
| num | zone |
|:---:|:---:|
| 1 | Afrique du Nord |
| 2 | Amérique du Nord |
| 3 | Amérique du Sud |
| 4 | Asie |
| 5 | Asie du Sud |
| 6 | Europe |
</div>
/// caption
Table `zone_geographique`
///

<div class="sl-steps" markdown>

1. Donner la définition d’une clé primaire.

    //// html | div.reponse
    Une clé primaire est un attribut (ou un ensemble d’attributs) qui identifie de manière unique chaque enregistrement d’une table&nbsp;: deux lignes ne peuvent pas avoir la même valeur de clé primaire.
    ////

2. Expliquer pourquoi l’attribut `habitat` de la table `papillon` ne peut pas être une clé primaire.

    //// html | div.reponse
    Plusieurs papillons partagent le même habitat (par exemple, Monarque, Citron de Provence et Petite Tortue vivent tous dans les prairies)&nbsp;: les valeurs ne sont pas uniques.
    ////

3. Donner le résultat obtenu suite à l’exécution de la requête suivante si on l’applique sur l’extrait de table donné&nbsp;:

    ```sql
    SELECT taille
    FROM papillon
    WHERE nomCo='Machaon'
    ```

    //// html | div.reponse
    /// html | div.center-table
    | taille |
    |:---:|
    | 85 |
    ///
    ////

</div>

Après avoir mesuré l’envergure de plusieurs papillons Petite Tortue, un des scientifiques de l’étude a calculé la nouvelle moyenne des tailles pour ce papillon, qui est maintenant de 50&nbsp;mm.

<div class="sl-steps" start="4" markdown>

4. Écrire une requête qui met à jour la table `papillon`, suite au calcul de cette nouvelle moyenne.

    //// html | div.reponse
    ```sql
    UPDATE papillon SET taille = 50 WHERE nomCo = 'Petite Tortue';
    ```

    (ou `#!sql WHERE num = 462`)
    ////

5. Écrire une requête qui affiche le nom commun de tous les papillons présents dans les prairies et dont la taille est strictement inférieure à 55&nbsp;mm.

    //// html | div.reponse
    ```sql
    SELECT nomCo FROM papillon
    WHERE habitat = 'Prairies' AND taille < 55;
    ```
    ////

6. Écrire le résultat obtenu suite à l’exécution de la requête suivante si on l’applique sur les extraits des tables donnés.

    ```sql
    SELECT nomSc
    FROM plante
    JOIN zone_geographique
    ON plante.zone = zone_geographique.num
    WHERE zone_geographique.zone = 'Asie'
    ```

    //// html | div.reponse
    La zone Asie a le numéro 4, celle du coquelicot&nbsp;:

    /// html | div.center-table
    | nomSc |
    |:---:|
    | Papaver rhoeas |
    ///
    ////

7. Écrire une requête qui affiche le nom commun des papillons et celui des plantes qui se trouvent dans le même habitat et dont la taille des papillons est strictement inférieure à 55&nbsp;mm.

    //// html | div.reponse
    ```sql
    SELECT papillon.nomCo, plante.nomCo
    FROM papillon
    JOIN plante ON papillon.habitat = plante.habitat
    WHERE papillon.taille < 55;
    ```
    ////

8. Écrire le résultat obtenu suite à l’exécution de la requête suivante si on l’applique sur les extraits des tables donnés.

    ```sql
    SELECT papillon.nomCo, plante.nomCo
    FROM papillon
    JOIN zone_geographique
    ON papillon.zone = zone_geographique.num
    JOIN plante
    ON plante.zone = zone_geographique.num
    WHERE zone_geographique.zone = 'Europe'
    ```

    //// html | div.reponse
    L’Europe a le numéro 6&nbsp;: on y trouve le Paon-du-jour et le Lilas.

    /// html | div.center-table
    | papillon.nomCo | plante.nomCo |
    |:---:|:---:|
    | Paon-du-jour | Lilas |
    ///
    ////

9. Écrire une requête qui affiche le nom commun des papillons qui se trouvent dans la même zone géographique que les coquelicots.

    //// html | div.reponse
    ```sql
    SELECT papillon.nomCo
    FROM papillon
    JOIN plante ON papillon.zone = plante.zone
    WHERE plante.nomCo = 'Coquelicot';
    ```

    Sur les extraits, on obtient Robert-le-Diable (zone 4).
    ////

</div>

### Partie B&nbsp;: classification d’une nouvelle espèce

Les espèces de papillons sont regroupées dans une liste de dictionnaires. Pour simplifier, seuls les attributs `num` (l’identifiant du papillon), `nomCo` (son nom commun), `nomSc` (son nom scientifique) et `taille` (sa taille) seront considérés dans cette partie. Une partie de la liste `papillon` est donnée ci-dessous&nbsp;:

```python
papillon = [
    {'num': 458, 'nomCo': 'Monarque',
     'nomSc': 'Danaus plexippu', 'taille': 100},
    {'num': 459, 'nomCo': 'Citron de Provence',
     'nomSc': 'Gonepteryx cleopatra', 'taille': 30},
    {'num': 460, 'nomCo': 'Paon-du-jour',
     'nomSc': 'Aglais io', 'taille': 6},
    {'num': 461, 'nomCo': 'Machaon',
     'nomSc': 'Papilio machaon', 'taille': 85},
    {'num': 462, 'nomCo': 'Petite Tortue',
     'nomSc': 'Aglais urticae', 'taille': 50},
    {'num': 463, 'nomCo': 'Robert-le-Diable',
     'nomSc': 'Polygonia c-album', 'taille': 25}
]
```

Le but de cette partie est de trier la liste des papillons par ordre croissant de taille et de classifier une nouvelle espèce photographiée.

La fonction `tri_collec` renvoie la liste de dictionnaires des papillons triée par ordre croissant de taille.

```python linenums="1"
def tri_collec(collec):
    """Renvoie la collection des papillons triées
    par ordre croissant de leur taille.
    Paramètre:
        collec : liste de dictionnaires des papillons
    Renvoie:
        liste triée par ordre croissant des tailles
        des papillons.
    """
    for i in range(1, len(collec)):
        pap = collec[i]
        j = ...
        while j > 0 and collec[j - 1]['taille'] > ...:
            collec[j] = collec[j - 1]
            j = ...
        collec[j] = pap
    return ...
```

<div class="sl-steps" start="10" markdown>

10. Recopier et compléter les lignes 12, 13, 15 et 17 de la fonction `tri_collec`.

    //// html | div.reponse
    ```python linenums="12"
            j = i
            while j > 0 and collec[j - 1]['taille'] > pap['taille']:
                collec[j] = collec[j - 1]
                j = j - 1
            collec[j] = pap
        return collec
    ```
    ////

11. Nommer le tri utilisé.

    //// html | div.reponse
    Le **tri par insertion**.
    ////

12. Indiquer, en justifiant, parmi les propositions suivantes quel est le coût en temps de ce tri, dans le pire cas, pour un tableau de taille n&nbsp;: linéaire, quadratique, logarithmique ou exponentiel.

    //// html | div.reponse
    **Quadratique.** Dans le pire cas (liste triée dans l’ordre décroissant), l’élément d’indice `i` est décalé jusqu’au début&nbsp;: la boucle interne fait `i` tours, soit $1 + 2 + \dots + (n-1) = \frac{n(n-1)}{2}$ décalages au total.
    ////

</div>

L’algorithme des k plus proches voisins est utilisé pour classifier la nouvelle espèce photographiée.

<div class="sl-steps" start="13" markdown>

13. Expliquer brièvement le principe de cet algorithme.

    //// html | div.reponse
    On dispose d’individus déjà classés, décrits par des caractéristiques numériques. Pour classer un nouvel individu, on calcule sa distance à chacun d’eux, on retient les `k` plus proches et on lui attribue la classe majoritaire parmi ces `k` voisins.
    ////

</div>

Cette nouvelle espèce montre beaucoup de ressemblance avec l’espèce «&nbsp;Aglais io&nbsp;» mais diffère par la taille et la couleur des motifs des ailes.

Pour vérifier l’hypothèse que la nouvelle espèce est l’espèce «&nbsp;Aglais io&nbsp;» comportant une mutation génétique, une recherche naïve d’une séquence caractéristique des papillons «&nbsp;Aglais io&nbsp;» est réalisée sur la chaîne d’ADN extraite de la nouvelle espèce. Une chaîne d’ADN est représentée en Python par une chaîne de caractères. Cette recherche utilise la fonction `recherche_seq(seq, chaine)` qui renvoie l’indice du premier caractère de `seq` si la séquence `seq` est présente dans la chaîne d’ADN `chaine` et -1 sinon.

<div class="sl-steps" start="14" markdown>

14. Recopier et compléter les lignes 15 et 17 de la fonction `recherche_seq`.

    ```python linenums="1"
    def recherche_seq(seq, chaine):
        """Renvoie l'indice du premier caractère de
            chaine où commence `seq` si la séquence `seq`
            se trouve dans la chaine de caractères chaine,
           -1 sinon
        Paramètres:
             seq : séquence à rechercher
             chaine : chaine d'ADN
        Renvoie:
             indice du premier caractère de seq dans
             la chaine, -1 sinon.
        """
        for i in range(len(chaine)-len(seq) + 1):
             j = 0
             while j < len(seq) and ...:
                 j += 1
             if ...:
                 return i
        return -1
    ```

    //// html | div.reponse
    ```python linenums="15"
             while j < len(seq) and chaine[i + j] == seq[j]:
                 j += 1
             if j == len(seq):
    ```
    ////

</div>

La fonction `recherche_BMH(seq, chaine)`, donnée ci-dessous, implémente l’algorithme de Boyer-Moore-Horspool.

```python linenums="1"
def dico_lettres(seq):
    d = {}
    for i in range(len(seq)-1):
        d[seq[i]] = i
    return d

def recherche_BMH(seq, chaine):
    decalage = dico_lettres(seq)
    i = 0
    n = len(seq)
    while i <= len(chaine) - n:
        j = n-1
        while j >= 0 and chaine[i + j] == seq[j]:
            j -= 1
        if j == -1:
            return i
        else:
            if chaine[i + n - 1] in decalage:
                i += n - decalage[chaine[i + n-1]] - 1
            else:
                i += n
    return -1
```

<div class="sl-steps" start="15" markdown>

15. Expliquer le principe de cet algorithme et son avantage par rapport à la fonction naïve `recherche_seq`.

    //// html | div.reponse
    * On compare la séquence à la fenêtre courante du texte **en partant de la fin** de la séquence.
    * En cas de différence, on regarde le caractère du texte aligné avec le dernier caractère de la séquence. Grâce à la table `decalage`, calculée une seule fois au départ (dernière position de chaque caractère dans la séquence, hors dernier), on décale la fenêtre pour aligner ce caractère avec sa dernière occurrence dans la séquence&nbsp;; s’il n’y apparaît pas, on décale de toute la longueur `n`.

    Avantage&nbsp;: la recherche naïve avance toujours d’un seul caractère, alors que Boyer-Moore-Horspool peut sauter jusqu’à `n` caractères d’un coup. On fait beaucoup moins de comparaisons, surtout pour une longue séquence.
    ////

</div>
