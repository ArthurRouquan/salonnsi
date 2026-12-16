---
hide:
  - navigation
---

[:lucide-arrow-left: Retour aux sujets](../index.md#sujets-2026){ .retour }

# Sujet 2026 Métropole Jour 1

/// html | div.pdf-links
[:lucide-file-down: Sujet complet](../pdfs/26-NSIJ1ME1.pdf){ download="26-NSIJ1ME1.pdf" }
[:lucide-file-down: Exercice 1](../pdfs/26-NSIJ1ME1-1.pdf){ download="26-NSIJ1ME1-1.pdf" }
[:lucide-file-down: Exercice 2](../pdfs/26-NSIJ1ME1-2.pdf){ download="26-NSIJ1ME1-2.pdf" }
[:lucide-file-down: Exercice 3](../pdfs/26-NSIJ1ME1-3.pdf){ download="26-NSIJ1ME1-3.pdf" }
///


## Exercice 1 – Réseau d’un lycée

*Cet exercice porte sur les réseaux, les protocoles de routage et la sécurisation des communications.*

Le réseau informatique d’un lycée est réparti sur plusieurs sites&nbsp;: campus, internat, services administratifs, etc.

![](assets/26-NSIJ1ME1-1.1.svg){ .center-img }
/// caption
Figure 1. Schéma du réseau du lycée.
///

Chaque site possède&nbsp;:

* un sous-réseau dédié, avec un adressage IP propre&nbsp;;
* un routeur permettant la communication entre sites et vers Internet.

On utilise la notation CIDR pour définir l’adressage d’un réseau&nbsp;: la notation `a.b.c.d/n` signifie que les `n` bits de poids fort (à gauche de l’adresse IP) désignent la partie réseau de l’adresse IP et que les bits suivants de poids faible (à droite de l’adresse IP) désignent la partie machine. Dans un même sous-réseau, toutes les machines utilisent des adresses IP ayant la même partie réseau.

L’administrateur réseau a établi la convention d’adressage suivante&nbsp;:

* la passerelle (*gateway*) de chaque site correspond à la dernière adresse IP disponible du sous-réseau&nbsp;;
* elle est affectée à l’interface du routeur connecté au site.

Exemple, pour le réseau du site6 (`172.16.80.0/20`)&nbsp;:

* adresse réseau&nbsp;: `172.16.80.0`&nbsp;;
* adresse de passerelle&nbsp;: `172.16.95.254`&nbsp;;
* adresse de l’interface du routeur R3 dans le site6&nbsp;: `172.16.95.254`.

### Partie A&nbsp;: configuration IP du site3

Un hôte situé dans le site3 possède la configuration suivante dans son fichier `/etc/network/interfaces`&nbsp;:

```text
iface eth0 inet static
   address 172.16.32.15
   netmask 255.255.240.0
   gateway 172.16.48.254
```

<div class="sl-steps" markdown>

1. Convertir les adresses suivantes en binaire sur 32 bits&nbsp;:

    * adresse IP&nbsp;: `172.16.32.15`&nbsp;;
    * masque de sous-réseau&nbsp;: `255.255.240.0`.

    Donner le résultat sous la forme&nbsp;:

    ```text
    Adresse IP : XXXXXXXX.XXXXXXXX.XXXXXXXX.XXXXXXXX
    Masque     : XXXXXXXX.XXXXXXXX.XXXXXXXX.XXXXXXXX
    ```

    //// html | div.reponse
    On convertit chaque octet séparément ($172 = 128 + 32 + 8 + 4$, $240 = 128 + 64 + 32 + 16$, $15 = 8 + 4 + 2 + 1$)&nbsp;:

    ```text
    Adresse IP : 10101100.00010000.00100000.00001111
    Masque     : 11111111.11111111.11110000.00000000
    ```

    Le masque comporte 20 bits à 1&nbsp;: c’est bien un réseau en `/20`.
    ////

2. Indiquer le nombre d’hôtes que le réseau peut accueillir, ainsi que la première et la dernière adresse IP utilisables par ces hôtes.

    //// html | div.reponse
    Il reste $32 - 20 = 12$ bits pour la partie machine, soit $2^{12} = 4096$ adresses. On retire l’adresse du réseau et l’adresse de diffusion&nbsp;: le réseau peut accueillir **4094 hôtes**.

    Les 12 bits machine sont les 4 derniers bits du troisième octet et tout le quatrième. Le troisième octet vaut $32 = (0010\,0000)_2$&nbsp;: en mettant ses 4 derniers bits à 0 on garde 32, en les mettant à 1 on obtient $(0010\,1111)_2 = 47$. Le réseau va donc de `172.16.32.0` (adresse du réseau) à `172.16.47.255` (adresse de diffusion)&nbsp;:

    * première adresse utilisable&nbsp;: `172.16.32.1`&nbsp;;
    * dernière adresse utilisable&nbsp;: `172.16.47.254`.
    ////

</div>

L’administrateur a remarqué que depuis cet hôte, il pouvait accéder aux serveurs ou imprimantes du site3 mais ne pouvait pas accéder à Internet.

Il effectue un test de connectivité vers l’adresse `172.16.47.254`&nbsp;: ce test réussit.

<div class="sl-steps" start="3" markdown>

3. Identifier dans la configuration de cet hôte le paramètre mal configuré et proposer une correction.

    //// html | div.reponse
    C’est la **passerelle** (`gateway`) qui est fausse&nbsp;: `172.16.48.254` n’appartient pas au réseau du site3 (c’est une adresse du site4, `172.16.48.0/20`). Selon la convention, la passerelle est la dernière adresse disponible du sous-réseau, `172.16.47.254`, qui répond bien au test. Il faut écrire&nbsp;:

    ```text
    gateway 172.16.47.254
    ```
    ////

</div>

Le lien entre les routeurs R2 et R4 est configuré avec des adresses appartenant au réseau `192.168.0.8/30`.

<div class="sl-steps" start="4" markdown>

4. Proposer deux adresses IP à attribuer aux interfaces des routeurs R2 et R4 pour établir ce lien.

    //// html | div.reponse
    Le réseau `192.168.0.8/30` contient $2^2 = 4$ adresses&nbsp;: `.8` (réseau), `.9`, `.10` et `.11` (diffusion). On peut attribuer par exemple `192.168.0.9` à R2 et `192.168.0.10` à R4.
    ////

</div>

### Partie B

On s’intéresse ici au routage dynamique appliqué dans le réseau du lycée.

L’administrateur lance la commande suivante dans un terminal depuis un hôte du site3. Il observe le résultat&nbsp;:

```console
$ traceroute education.gouv.fr

Détermination de l’itinéraire vers education.gouv.fr
  1     4 ms     7 ms     9 ms R2 [172.16.47.254]
  2    22 ms     6 ms     8 ms R3 [192.168.0.14]
  3    22 ms     7 ms     9 ms R4 [192.168.0.6]
  4    21 ms     6 ms     8 ms R5 [192.168.0.1]
  5    19 ms     7 ms     9 ms internet-router [...]
  6     ...
```

Le protocole de routage dynamique activé sur les routeurs est RIP. On rappelle que dans le protocole RIP, le coût d’une route est donné par le nombre de liens réseaux empruntés sur cette route.

<div class="sl-steps" start="5" markdown>

5. D’après le résultat de la commande passée par l’administrateur, donner le chemin suivi par l’information et son coût pour aller de R2 à R5.

    //// html | div.reponse
    Le chemin suivi est **R2 → R3 → R4 → R5**. Il emprunte 3 liens&nbsp;: son coût RIP est **3**.
    ////

6. Expliquer en quoi le réseau présente un dysfonctionnement et formuler une cause possible de ce problème.

    //// html | div.reponse
    R2 et R4 sont directement reliés&nbsp;: la route R2 → R4 → R5 ne coûte que 2. RIP, qui minimise le nombre de sauts, aurait dû la choisir. S’il passe par R3, c’est que la liaison R2–R4 n’est pas utilisable&nbsp;: câble débranché ou coupé, interface d’un des routeurs en panne ou mal configurée (adresses hors du réseau `192.168.0.8/30`, par exemple).
    ////

</div>

Le protocole de routage dynamique activé sur les routeurs est maintenant OSPF.

On rappelle la relation suivante entre le débit et le coût d’une liaison entre deux routeurs&nbsp;:

$$\text{coût} = \frac{10^8}{\text{débit}}$$

<div class="sl-steps" start="7" markdown>

7. Sur un réseau informatique, pour chacun des deux termes «&nbsp;débit&nbsp;» et «&nbsp;coût&nbsp;» d’une liaison, préciser si l’on souhaite le minimiser ou le maximiser.

    //// html | div.reponse
    On souhaite **maximiser le débit** (transmettre le plus de données possible par seconde) et donc **minimiser le coût**, qui est inversement proportionnel au débit.
    ////

</div>

On donne les informations suivantes sur les types de liaisons utilisées entre les routeurs&nbsp;:

* liaison R1-R2&nbsp;: Fast Ethernet&nbsp;;
* liaison R1-R3&nbsp;: fibre optique&nbsp;;
* liaison R1-R4&nbsp;: Fast Ethernet&nbsp;;
* liaison R2-R3&nbsp;: Ethernet&nbsp;;
* liaison R2-R4&nbsp;: Ethernet&nbsp;;
* liaison R3-R4&nbsp;: fibre optique&nbsp;;
* liaison R4-R5&nbsp;: fibre optique.

On donne également les débits des différentes liaisons utilisées sur le réseau&nbsp;:

* Ethernet&nbsp;: 10 Mbit/s&nbsp;;
* Fast Ethernet&nbsp;: 100 Mbit/s&nbsp;;
* fibre optique&nbsp;: 4 Gbit/s.

<div class="sl-steps" start="8" markdown>

8. Donner, en précisant son coût, le chemin emprunté par un paquet de données depuis le site4 jusqu’à Internet.

    //// html | div.reponse
    Coûts des liaisons&nbsp;:

    /// html | div.center-table
    | Liaison | Débit (bit/s) | Coût |
    |:---:|:---:|:---:|
    | Ethernet | $10^7$ | 10 |
    | Fast Ethernet | $10^8$ | 1 |
    | Fibre optique | $4 \times 10^9$ | 0,025 |
    ///

    Le site4 est relié à R2 et Internet est atteint par R5. On compare les chemins de R2 à R5&nbsp;:

    * R2 → R4 → R5&nbsp;: $10 + 0{,}025 = 10{,}025$&nbsp;;
    * R2 → R1 → R4 → R5&nbsp;: $1 + 1 + 0{,}025 = 2{,}025$&nbsp;;
    * R2 → R1 → R3 → R4 → R5&nbsp;: $1 + 0{,}025 + 0{,}025 + 0{,}025 = 1{,}075$&nbsp;;
    * les chemins qui commencent par R2 → R3 coûtent déjà 10.

    Le paquet emprunte donc le chemin **R2 → R1 → R3 → R4 → R5**, de coût **1,075**.
    ////

</div>

### Partie C

On s’intéresse maintenant à la sécurisation des échanges de données entre les ordinateurs du réseau du lycée.

Un élève de l’internat se situant dans le site2 a ouvert un logiciel malveillant ayant infecté son ordinateur. Le pirate a maintenant pris le contrôle de son ordinateur et peut donc maintenant accéder au réseau du lycée.

Alice se trouve dans le site4 et Bob dans le site5, et entament une conversation privée en utilisant le réseau du lycée. On suppose que l’échange débute après l’arrivée du pirate sur le réseau.

<div class="sl-steps" start="9" markdown>

9. Entre le chiffrement symétrique ou asymétrique, donner en justifiant lequel des deux Alice et Bob doivent préférer utiliser pour éviter que le pirate ne puisse connaître le contenu de leurs échanges.

    //// html | div.reponse
    Ils doivent préférer le chiffrement **asymétrique**. Avec un chiffrement symétrique, Alice et Bob doivent partager une même clé secrète&nbsp;; comme le pirate est déjà sur le réseau, il pourrait l’intercepter au moment où elle est échangée. Avec un chiffrement asymétrique, seules les clés **publiques** circulent&nbsp;: les connaître ne permet pas de déchiffrer, car chacun garde sa clé privée.

    En pratique, on utilise souvent le chiffrement asymétrique pour échanger une clé symétrique, plus rapide pour la suite de la conversation.
    ////

10. Expliquer en quoi le protocole HTTPS est plus sécurisé que le protocole HTTP pour les échanges entre Alice et Bob.

    //// html | div.reponse
    Avec HTTP, les données circulent **en clair**&nbsp;: le pirate peut les lire, voire les modifier. HTTPS ajoute une couche de chiffrement TLS&nbsp;: les échanges sont **chiffrés** (confidentialité), leur **intégrité** est vérifiée, et le serveur est **authentifié** par un certificat, ce qui empêche le pirate de se faire passer pour lui.
    ////

</div>

## Exercice 2 – Jeu du Recto-Verso

*Cet exercice porte sur le binaire, les graphes, la récursivité.*

Le jeu du Recto-Verso, de la famille des solitaires, se compose de neuf jetons disposés sur un plateau carré. Le plateau a 3 lignes et 3 colonnes. Chaque jeton possède une face Recto, dessinée en couleur noire sur les figures, et une face Verso, dessinée en blanc.

### Partie A&nbsp;: représentation binaire des configurations

On appelle configuration l’état du plateau. La figure 1 illustre un exemple de configuration.

![](assets/26-NSIJ1ME1-2.1.svg){ .center-img }
/// caption
Figure 1. Illustration d’une configuration.
///

<div class="sl-steps" markdown>

1. Justifier que le nombre total de configurations possibles est $2^9$.

    //// html | div.reponse
    Il y a 9 jetons et chacun peut être dans 2 états (Recto ou Verso), indépendamment des autres. Le nombre de configurations est donc $2 \times 2 \times \dots \times 2 = 2^9 = 512$.
    ////

</div>

Le but du jeu est, depuis une configuration quelconque, de retourner tous les jetons sur leur face Recto (noire). Pour ce faire, le seul type d’opération autorisé est de choisir une ligne ou une colonne ou une diagonale, et d’en retourner tous les jetons. On appelle une telle opération un coup. La figure 2 illustre les huit différents coups possibles à partir d’une configuration donnée.

![](assets/26-NSIJ1ME1-2.2.svg){ .center-img }
/// caption
Figure 2. Les coups possibles depuis la configuration 67.
///

<div class="sl-steps" start="2" markdown>

2. Indiquer en justifiant si la séquence de coups suivante, jouée depuis la configuration donnée en figure 1, permet de mener à la victoire&nbsp;: ligne 1, ligne 2, colonne 2.

    //// html | div.reponse
    On note les lignes de haut en bas (1 = Recto, 0 = Verso)&nbsp;:

    /// html | div.center-table
    | | Ligne 1 | Ligne 2 | Ligne 3 |
    |:---|:---:|:---:|:---:|
    | Départ (figure 1) | 001 | 001 | 110 |
    | Après « ligne 1 » | 110 | 001 | 110 |
    | Après « ligne 2 » | 110 | 110 | 110 |
    | Après « colonne 2 » | 100 | 100 | 100 |
    ///

    La configuration finale n’a pas tous ses jetons sur Recto&nbsp;: cette séquence **ne mène pas** à la victoire. (Il aurait fallu jouer « colonne 3 » au lieu de « colonne 2 ».)
    ////

</div>

Une configuration est représentée, ligne par ligne et de haut en bas, par une liste de bits en considérant les jetons Recto comme des 1 et les jetons Verso comme des 0. Ainsi on lit la configuration initiale de la figure 2 comme la liste `#!py [0, 0, 1, 0, 0, 0, 0, 1, 1]`.

On peut aussi lire la liste de bits d’une configuration comme l’écriture binaire d’un nombre entier. Pour l’exemple de la figure 2, la configuration initiale est donc aussi représentée par l’entier 67.

<div class="sl-steps" start="3" markdown>

3. En détaillant le calcul, donner l’entier représentant la configuration illustrée en figure 1.

    //// html | div.reponse
    La configuration de la figure 1 se lit `001 001 110`, soit $(001001110)_2$&nbsp;:

    $$2^6 + 2^3 + 2^2 + 2^1 = 64 + 8 + 4 + 2 = 78$$
    ////

4. Implémenter une fonction `representant` prenant en paramètre une liste de 0 et de 1 et renvoyant l’entier correspondant.

    //// html | div.reponse
    ```python
    def representant(bits):
        n = 0
        for b in bits:
            n = 2 * n + b
        return n
    ```

    À chaque bit lu, on décale les bits déjà lus d’un rang vers la gauche (multiplication par 2) et on ajoute le nouveau bit.
    ////

</div>

Dans la suite on considère à disposition une fonction `binaire` prenant réciproquement en paramètre un entier et renvoyant son écriture en binaire sous forme d’une liste de neuf 0 ou 1.

L’opérateur ou exclusif, noté ⊕, a pour table de vérité&nbsp;:

<div class="center-table" markdown>
| X | Y | X ⊕ Y |
|:---:|:---:|:---:|
| 0 | 0 | 0 |
| 0 | 1 | 1 |
| 1 | 0 | 1 |
| 1 | 1 | 0 |
</div>

La fonction `xor` définie ci-dessous prend en paramètres deux bits `b1`, `b2` (de type `int`) et renvoie le résultat de `b1` ⊕ `b2`.

```python linenums="1"
def xor(b1, b2):
    if b1 == b2:
        return 0
    else:
        return 1
```

L’opérateur ⊕ peut être appliqué sur deux listes de même longueur `l_x` et `l_y` contenant plusieurs bits&nbsp;: pour chaque indice de ces listes, on applique le ⊕ aux deux bits positionnés à cet indice. Par exemple, si `#!py l_x = [1, 1]` et `#!py l_y = [0, 1]`, alors `l_x` ⊕ `l_y` vaut `#!py [1, 0]`, puisque 1 ⊕ 0 vaut 1, et 1 ⊕ 1 vaut 0.

<div class="sl-steps" start="5" markdown>

5. Implémenter une fonction `xor_etendu` qui prend en paramètre deux listes de bits de même longueur `l_x` et `l_y` et renvoie la liste `l_x` ⊕ `l_y`.

    //// html | div.reponse
    ```python
    def xor_etendu(l_x, l_y):
        resultat = []
        for i in range(len(l_x)):
            resultat.append(xor(l_x[i], l_y[i]))
        return resultat
    ```
    ////

</div>

On peut observer que pour un bit X donné, l’opération X ⊕ 1 a pour résultat l’inverse de X et l’opération X ⊕ 0 a pour résultat X.

Si X représente un jeton, alors X ⊕ 1 le retourne et X ⊕ 0 le laisse inchangé.

Appliquer un coup à une configuration revient à lister les jetons retournés et les jetons non retournés. On peut donc représenter chaque coup par une liste de bits. Par exemple le coup «&nbsp;ligne 1&nbsp;» est représenté par la liste `#!py [1, 1, 1, 0, 0, 0, 0, 0, 0]` et l’appliquer à la configuration 67 revient à calculer `#!py [0, 0, 1, 0, 0, 0, 0, 1, 1]` ⊕ `#!py [1, 1, 1, 0, 0, 0, 0, 0, 0]`.

La figure 3 illustre les 8 coups possibles de la même manière au moyen du ⊕.

![](assets/26-NSIJ1ME1-2.3.svg){ .center-img }
/// caption
Figure 3. Les coups possibles depuis la configuration 67 appliqués par un `xor`. Par souci de lisibilité la notation en liste est simplifiée.
///

On suppose à disposition le dictionnaire `coups_possibles` qui énumère chaque coup représenté de la sorte&nbsp;:

```python linenums="1"
coups_possibles = {
    "ligne 1"     : [1, 1, 1, 0, 0, 0, 0, 0, 0],
    "ligne 2"     : [0, 0, 0, 1, 1, 1, 0, 0, 0],
    "ligne 3"     : [0, 0, 0, 0, 0, 0, 1, 1, 1],
    "colonne 1"   : [1, 0, 0, 1, 0, 0, 1, 0, 0],
    "colonne 2"   : [0, 1, 0, 0, 1, 0, 0, 1, 0],
    "colonne 3"   : [0, 0, 1, 0, 0, 1, 0, 0, 1],
    "diagonale 1" : [1, 0, 0, 0, 1, 0, 0, 0, 1],
    "diagonale 2" : [0, 0, 1, 0, 1, 0, 1, 0, 0]
}
```

On souhaite implémenter une fonction qui prend en paramètre un entier `config` représentant une configuration et qui renvoie la liste des entiers correspondant à toutes les configurations accessibles en un seul coup.

<div class="sl-steps" start="6" markdown>

6. Recopier et compléter la fonction `configurations_suivantes`.

    ```python linenums="1"
    def configurations_suivantes(config):
        config_bin = ...
        voisins = []
        for ... in ...:
            ... # ligne facultative
            ... = xor_etendu(..., ...)
            voisins.append(representant(...))
        return voisins
    ```

    //// html | div.reponse
    ```python linenums="1"
    def configurations_suivantes(config):
        config_bin = binaire(config)
        voisins = []
        for coup in coups_possibles:
            masque = coups_possibles[coup]  # ligne facultative
            nouvelle = xor_etendu(config_bin, masque)
            voisins.append(representant(nouvelle))
        return voisins
    ```

    On pouvait aussi parcourir directement les valeurs avec `#!py for masque in coups_possibles.values():`.
    ////

</div>

### Partie B&nbsp;: graphe des configurations

On constate qu’il semble impossible d’atteindre la victoire depuis la configuration représentée par l’entier 4. On appelle configuration perdante toute configuration pour laquelle il n’existe aucune suite de coups menant à la victoire (c’est-à-dire à tous les jetons côté Recto). Inversement, on appelle configuration gagnante toute configuration qui n’est pas perdante.

La configuration représentée par l’entier 4 est effectivement perdante. Pour s’en convaincre on construit le graphe des configurations du jeu Recto-Verso.

Les sommets de ce graphe sont les différentes configurations possibles et il existe une arête $s_1 \to s_2$ d’un sommet $s_1$ vers un sommet $s_2$ si et seulement s’il est possible de passer de la configuration $s_1$ à la configuration $s_2$ en jouant un coup autorisé.

<div class="sl-steps" start="7" markdown>

7. Montrer que s’il existe une arête $x \to y$ dans le graphe, alors il existe également une arête $y \to x$.

    //// html | div.reponse
    S’il existe une arête $x \to y$, c’est qu’un coup $c$ vérifie $y = x \oplus c$. Jouer une seconde fois le même coup retourne une seconde fois les mêmes jetons, qui reviennent dans leur état initial&nbsp;:

    $$y \oplus c = (x \oplus c) \oplus c = x \oplus (c \oplus c) = x \oplus 0 = x$$

    Le coup $c$ permet donc de passer de $y$ à $x$&nbsp;: l’arête $y \to x$ existe.
    ////

</div>

En Python, on choisit de représenter ce graphe par un dictionnaire construit grâce à la fonction `configurations_suivantes`&nbsp;:

```python linenums="1"
graphe = {
  0 : [...],
  ...
  67 : [387, 123, 68, 359, 209, 10, 338, 23],
  ...
}
```

<div class="sl-steps" start="8" markdown>

8. Une représentation par matrice d’adjacence aurait aussi pu être envisagée. Justifier le choix du dictionnaire en comparant pour les deux structures le nombre d’entiers nécessaires pour stocker en mémoire le graphe des configurations. On pourra laisser ce nombre écrit sous la forme d’une puissance de 2.

    //// html | div.reponse
    Le graphe a $2^9$ sommets.

    * La matrice d’adjacence a $2^9 \times 2^9 = 2^{18} = 262\,144$ cases.
    * Le dictionnaire stocke, pour chacun des $2^9$ sommets, sa clé et la liste de ses 8 voisins&nbsp;: $2^9 \times (1 + 8) = 9 \times 2^9 = 4\,608$ entiers.

    Chaque sommet n’a que 8 voisins sur 512&nbsp;: la matrice serait presque entièrement remplie de 0. Le dictionnaire est environ 57 fois plus économe.
    ////

</div>

La fonction `parcours_profondeur` ci-dessous implémente un parcours en profondeur d’abord. Elle prend en paramètres la représentation d’un graphe, un entier `configuration` qui indique le sommet que l’on est en train de visiter, et une liste `vus` de sommets déjà visités par le parcours. Cette fonction effectue le parcours en rajoutant les sommets visités à la liste `vus`.

```python linenums="1"
def parcours_profondeur(graphe, configuration, vus):
    vus.append(...)
    for s in ...:
        if s not in vus:
            parcours_profondeur(..., ..., ...)
```

<div class="sl-steps" start="9" markdown>

9. Recopier et compléter la fonction `parcours_profondeur`.

    //// html | div.reponse
    ```python linenums="1"
    def parcours_profondeur(graphe, configuration, vus):
        vus.append(configuration)
        for s in graphe[configuration]:
            if s not in vus:
                parcours_profondeur(graphe, s, vus)
    ```
    ////

10. En utilisant la fonction `parcours_profondeur`, écrire en Python une suite d’instructions permettant de vérifier que la configuration représentée par l’entier 4 est bien perdante.

    //// html | div.reponse
    La victoire correspond à tous les jetons sur Recto, soit $(111111111)_2 = 2^9 - 1 = 511$. On parcourt tout ce qui est accessible depuis 4 et on vérifie que 511 n’y est pas&nbsp;:

    ```python
    vus = []
    parcours_profondeur(graphe, 4, vus)
    print(511 not in vus)  # affiche True : la configuration 4 est perdante
    ```
    ////

11. Indiquer et justifier quel parcours de graphe (en largeur ou en profondeur) est le plus approprié pour trouver un chemin partant d’une configuration gagnante et menant à la victoire en un minimum de coups.

    //// html | div.reponse
    Le **parcours en largeur**. Il visite les sommets par distance croissante au sommet de départ (d’abord ceux à 1 coup, puis à 2 coups, etc.)&nbsp;: la première fois qu’il atteint 511, c’est par un chemin comportant le moins de coups possible. Le parcours en profondeur peut trouver un chemin bien plus long.
    ////

</div>

## Exercice 3 – Plateforme de débats

*Cet exercice porte sur les arbres, l’algorithmique des arbres, et les bases de données.*

On s’intéresse au fonctionnement interne d’une plateforme en ligne dédiée spécifiquement aux débats. Plutôt que de lister des messages des utilisateurs dans l’ordre chronologique, les différentes contributions sont structurées de façon arborescente afin de mieux comprendre les liens entre les arguments. Chaque contribution vient se rattacher à une affirmation, soit afin d’appuyer cette affirmation avec un argument pour, soit afin de l’attaquer avec un argument contre.

Cet exercice contient deux parties indépendantes l’une de l’autre.

### Partie A&nbsp;: structure arborescente des arguments

Dans cette partie on modélise un arbre de débat pour un sujet de débat. La figure 1 montre un exemple d’arbre de débat.

![](assets/26-NSIJ1ME1-3.1.svg){ .center-img }
/// caption
Figure 1. Arbre de débat sur l’objectivité de la science.
///

Dans un arbre de débat, chaque nœud est une affirmation, et il y en a de trois sortes&nbsp;:

* le sujet du débat (dans le parallélogramme) est une affirmation, c’est le point de départ du débat&nbsp;;
* un argument pour (dans un rectangle aux coins arrondis) peut venir soutenir une affirmation, cet argument est lui-même une affirmation&nbsp;;
* un argument contre (dans un hexagone) peut venir attaquer une affirmation, cet argument est lui-même une affirmation.

De plus, chaque affirmation peut être likée (j’aime) ou dislikée (je n’aime pas) par les utilisateurs.

<div class="sl-steps" markdown>

1. Indiquer le nom donné au nœud «&nbsp;point de départ du débat&nbsp;» dans le vocabulaire des arbres.

    //// html | div.reponse
    C’est la **racine** de l’arbre.
    ////

2. Indiquer en justifiant si un arbre de débat est un arbre binaire ou non.

    //// html | div.reponse
    Ce n’est **pas** un arbre binaire&nbsp;: un nœud peut avoir plus de deux fils. Par exemple, le sujet en a 4 et «&nbsp;La recherche financée par des organismes commerciaux peut tordre les faits.&nbsp;» en a 3.
    ////

</div>

On modélise la structure d’arbre de débat à l’aide de la classe suivante&nbsp;:

```python linenums="1"
class Affirmation:
    def __init__(self, phrase):
        """
        Création d'un objet Affirmation à partir d'une
        phrase (str).
        """
        self.contenu = phrase
        self.sorte = "" # vaudra "sujet", "pour" ou "contre"
                        # vaut "" avant ajout dans l'arbre
        self.arguments = []
        self.nb_likes = 0
        self.nb_dislikes = 0
```

<div class="sl-steps" start="3" markdown>

3. Donner le nom et le type de chaque attribut de la classe `Affirmation`.

    //// html | div.reponse
    /// html | div.center-table
    | Attribut | Type |
    |:---:|:---:|
    | `contenu` | `str` |
    | `sorte` | `str` |
    | `arguments` | `list` (liste d’objets `Affirmation`) |
    | `nb_likes` | `int` |
    | `nb_dislikes` | `int` |
    ///
    ////

</div>

On souhaite ajouter à cette classe une méthode `soutenir` qui permet d’ajouter un argument pour à l’affirmation.

On suppose à disposition une méthode `contrer` similaire qui permet d’ajouter un argument contre à l’affirmation.

```python linenums="1"
def soutenir(self, argument):
    """
    Ajoute l'Affirmation `argument` comme argument pour de
    l'Affirmation `self`.

    Précondition : l'Affirmation ne doit pas avoir déjà été
    utilisée, ni comme sujet, ni comme pour, ni comme
    contre, ce qu'on vérifie grâce à son attribut `sorte`.
    """
    assert argument.sorte == ...
    ... .append(argument)
    argument.sorte = "..."
```

<div class="sl-steps" start="4" markdown>

4. Recopier et compléter les lignes 10 à 12 de la méthode `soutenir`, en respectant sa documentation.

    //// html | div.reponse
    ```python linenums="10"
        assert argument.sorte == ""
        self.arguments.append(argument)
        argument.sorte = "pour"
    ```

    Une affirmation pas encore utilisée a pour `sorte` la chaîne vide.
    ////

</div>

Pour mesurer les débats les plus vifs, la plateforme de débats dispose de plusieurs mesures.

<div class="sl-steps" start="5" markdown>

5. Écrire la méthode `nb_contre` qui permet d’obtenir le nombre d’arguments contre directement rattachés à cette `Affirmation`.

    //// html | div.reponse
    ```python
    def nb_contre(self):
        n = 0
        for arg in self.arguments:
            if arg.sorte == "contre":
                n = n + 1
        return n
    ```
    ////

</div>

On s’intéresse à la méthode `mystere` suivante, qui utilise la méthode `nb_contre`&nbsp;:

```python linenums="1"
def mystere(self):
    m = self.nb_contre()
    for arg in self.arguments:
        candidat = arg.mystere()
        if candidat > m:
            m = candidat
    return m
```

<div class="sl-steps" start="6" markdown>

6. Expliquer par une phrase ce que renvoie la méthode `mystere`.

    //// html | div.reponse
    Elle renvoie le **plus grand nombre d’arguments contre directement rattachés à une même affirmation**, parmi toutes les affirmations de l’arbre de débat issu de `self`. Sur la figure 1, elle renvoie 2 (les deux arguments contre du sujet).
    ////

</div>

Afin de trancher le débat dans sa globalité, on souhaite évaluer une `Affirmation`, en tenant compte de la totalité des likes et des dislikes de chaque argument, et en tenant compte du fait que ces arguments soient pour ou contre. Si l’évaluation est positive le pour l’emporte, si elle est négative le contre l’emporte.

La formule pour l’évaluation d’une affirmation correspond à la somme de ses likes et des évaluations de ses arguments pour, à laquelle on soustrait ses dislikes et les évaluations de ses arguments contre.

<div class="sl-steps" start="7" markdown>

7. Écrire, en utilisant uniquement des lignes de code choisies parmi les lignes suivantes, une méthode `evaluation` qui renvoie le résultat du calcul décrit dans la formule ci-dessus. Les lignes ne sont pas toutes à utiliser et l’indentation est à adapter.

    ```python
    def evaluation(self):
    def evaluation():
    total = self.nb_likes + self.nb_dislikes
    total = self.nb_likes - self.nb_dislikes
    total = self.nb_dislikes - self.nb_likes
    total = self.nb_likes * self.nb_dislikes
    for arg in self.arguments:
    for arg in self.arguments_pour:
    for arg in self.arguments_contre:
    if arg.sorte == "sujet":
    if arg.sorte == "pour":
    if arg.sorte == "contre":
    else:
    total = arg.evaluation()
    total = total + arg.evaluation()
    total = total - arg.evaluation()
    total = total * arg.evaluation()
    return total
    return 1 + total
    ```

    //// html | div.reponse
    ```python
    def evaluation(self):
        total = self.nb_likes - self.nb_dislikes
        for arg in self.arguments:
            if arg.sorte == "pour":
                total = total + arg.evaluation()
            else:
                total = total - arg.evaluation()
        return total
    ```

    Les attributs `arguments_pour` et `arguments_contre` n’existent pas&nbsp;: on parcourt `self.arguments` et on teste la sorte de chaque argument (un argument n’est jamais un sujet). Les feuilles n’ont pas d’arguments&nbsp;: la boucle ne fait rien et la récursivité s’arrête.
    ////

</div>

### Partie B&nbsp;: base de données des utilisateurs et de leurs contributions

Dans cette partie, on pourra utiliser les clauses du langage SQL pour&nbsp;:

* construire des requêtes d’interrogation à l’aide de `#!sql SELECT`, `#!sql FROM`, `#!sql WHERE` (avec les opérateurs logiques `#!sql AND`, `#!sql OR`) et `#!sql JOIN ... ON`&nbsp;;
* construire des requêtes d’insertion et de mise à jour à l’aide de `#!sql UPDATE`, `#!sql INSERT` et `#!sql DELETE`.

Pour manipuler toutes les informations sur plusieurs sujets de débats, la plateforme dispose d’un Système de Gestion de Bases de Données (SGBD).

<div class="sl-steps" start="8" markdown>

8. Parmi les propositions suivantes, indiquer celles qui font partie des rôles d’un SGBD&nbsp;:

    * a) sécuriser les accès à la base de données&nbsp;;
    * b) assurer l’alimentation électrique des serveurs&nbsp;;
    * c) assurer la persistance des données même en cas de panne matérielle&nbsp;;
    * d) gérer les accès en parallèle de plusieurs utilisateurs&nbsp;;
    * e) assurer des connexions en HTTPS au serveur.

    //// html | div.reponse
    Les rôles d’un SGBD sont **a)**, **c)** et **d)**&nbsp;: contrôle des accès, persistance des données, gestion des accès concurrents. L’alimentation électrique (b) relève du matériel et le HTTPS (e) du serveur web.
    ////

</div>

Pour gérer les données, le schéma relationnel utilisé est représenté sur la figure 2.

![](assets/26-NSIJ1ME1-3.2.svg){ .center-img }
/// caption
Figure 2. Schéma relationnel de la plateforme de débat.
///

La clé primaire de chaque table correspond à l’ensemble de ses attributs soulignés. Chaque attribut précédé d’un «&nbsp;#&nbsp;» est une clé étrangère.

L’attribut `sorte` de la table `#!sql affirmation` peut valoir `#!sql 'sujet'` quand c’est l’affirmation initiale d’un sujet de débat, ou bien `#!sql 'pour'` ou `#!sql 'contre'` quand c’est une réponse à une autre affirmation (référencée par l’attribut `aff_repondue`). L’attribut `contenu` correspond à la phrase elle-même de l’affirmation.

L’attribut `sorte` de la table `#!sql reaction` peut valoir `#!sql 'like'` ou `#!sql 'dislike'`, et s’applique à l’affirmation référencée par l’attribut `aff_reagie`.

Voici des exemples d’extraits des tables `#!sql affirmation` et `#!sql reaction`. On a omis, pour ces exemples, les attributs `auteur` et `contenu` de la table `#!sql affirmation`&nbsp;:

<div class="center-table" markdown>
| id_aff | sorte | aff_repondue | nb_likes | nb_dislikes |
|:---:|:---:|:---:|:---:|:---:|
| 0 | 'sujet' | NULL | 42 | 17 |
| 1 | 'pour' | 0 | 20 | 20 |
| 2 | 'pour' | 0 | 40 | 10 |
| 3 | 'contre' | 0 | 13 | 12 |
| 4 | 'contre' | 0 | 18 | 6 |
| 7 | 'contre' | 1 | 15 | 16 |
</div>
/// caption
Table `affirmation`
///

<div class="center-table" markdown>
| aff_reagie | utilisateur | sorte |
|:---:|:---:|:---:|
| 0 | 'alice' | 'like' |
| 1 | 'alice' | 'dislike' |
| 0 | 'bob' | 'dislike' |
| 1 | 'bob' | 'dislike' |
</div>
/// caption
Table `reaction`
///

<div class="sl-steps" start="9" markdown>

9. Indiquer en justifiant quel autre attribut de la table `#!sql utilisateur` aurait aussi pu servir de clé primaire.

    //// html | div.reponse
    L’attribut `email`&nbsp;: une adresse électronique appartient à une seule personne et un site n’accepte qu’un compte par adresse, elle identifie donc chaque utilisateur de façon unique. Ce n’est pas le cas de `nom` ou `prenom`&nbsp;: deux utilisateurs peuvent s’appeler Pierre Durand.
    ////

</div>

On rappelle que la fonction d’agrégation `#!sql COUNT` permet de compter les éléments du résultat d’une requête en plaçant `#!sql COUNT(*)` dans la clause `#!sql SELECT`.

<div class="sl-steps" start="10" markdown>

10. Écrire une requête SQL permettant d’obtenir le nombre d’affirmations qui ont 50 likes ou plus.

    //// html | div.reponse
    ```sql
    SELECT COUNT(*)
    FROM affirmation
    WHERE nb_likes >= 50;
    ```
    ////

11. Écrire une requête qui permet d’obtenir les contenus des sujets et leur nombre de likes, créés par les utilisateurs dont les prénom et nom sont respectivement `#!sql 'Pierre'` et `#!sql 'Durand'`.

    //// html | div.reponse
    ```sql
    SELECT affirmation.contenu, affirmation.nb_likes
    FROM affirmation
    JOIN utilisateur ON affirmation.auteur = utilisateur.pseudo
    WHERE utilisateur.prenom = 'Pierre'
      AND utilisateur.nom = 'Durand'
      AND affirmation.sorte = 'sujet';
    ```
    ////

</div>

Le mot-clé `#!sql AS` permet de donner un autre nom à une table au sein d’une requête. Il est notamment nécessaire lorsqu’on a besoin de faire la jointure d’une table avec elle-même. On considère la requête SQL suivante&nbsp;:

```sql
SELECT aff.contenu, rep.contenu
FROM affirmation AS aff JOIN affirmation AS rep
  ON rep.affirmation_repondue = aff.id_affirmation
WHERE rep.nb_likes >= 2 * aff.nb_likes
  AND rep.sorte = 'contre'
```

<div class="sl-steps" start="12" markdown>

12. Donner une interprétation en français de ce que permet d’obtenir la requête ci-dessus.

    //// html | div.reponse
    `rep` est une réponse à l’affirmation `aff`. La requête renvoie le contenu des affirmations et celui de leurs **arguments contre qui ont au moins deux fois plus de likes que l’affirmation qu’ils attaquent**&nbsp;: autrement dit, les affirmations nettement désavouées par un contre-argument.

    (Les noms `affirmation_repondue` et `id_affirmation` désignent ici les attributs `aff_repondue` et `id_aff` du schéma.)
    ////

</div>

L’utilisateur au pseudo `#!sql 'i<3descartes'` approuve par un like l’affirmation `#!sql 'Cogito ergo sum'` qui a l’`id_aff` 108.

<div class="sl-steps" start="13" markdown>

13. Recopier et compléter les deux requêtes SQL suivantes, permettant de mettre à jour les informations de la base de données suite à cette action.

    ```sql
    ... reaction
    VALUES (..., ..., ...);

    ... affirmation
    SET nb_likes = ...
    WHERE ... = ...;
    ```

    //// html | div.reponse
    ```sql
    INSERT INTO reaction
    VALUES (108, 'i<3descartes', 'like');

    UPDATE affirmation
    SET nb_likes = nb_likes + 1
    WHERE id_aff = 108;
    ```

    Les valeurs sont données dans l’ordre des attributs de `#!sql reaction`&nbsp;: `aff_reagie`, `utilisateur`, `sorte`.
    ////

</div>

L’utilisateur au pseudo `#!sql 'i<3rgpd'` souhaite faire valoir son droit à l’effacement, et supprimer son compte utilisateur et toutes les données qui y sont liées. Dans cette situation, la plateforme de débat, qui souhaite maintenir la qualité des échanges, suit la procédure suivante&nbsp;:

* elle anonymise toutes les affirmations de l’utilisateur (en remplaçant l’attribut `auteur` par la valeur `#!sql NULL`), considérant que les affirmations elles-mêmes ne sont pas des données personnelles&nbsp;;
* elle supprime toutes les réactions de l’utilisateur (mais sans toucher aux nombres de likes et de dislikes des affirmations correspondantes)&nbsp;;
* et enfin elle supprime l’utilisateur lui-même.

<div class="sl-steps" start="14" markdown>

14. Expliquer pourquoi il est nécessaire de supprimer les réactions de l’utilisateur avant de supprimer l’utilisateur.

    //// html | div.reponse
    L’attribut `utilisateur` de `#!sql reaction` est une **clé étrangère** qui référence `utilisateur.pseudo`. Si l’on supprimait d’abord l’utilisateur, ses réactions feraient référence à un pseudo qui n’existe plus&nbsp;: la contrainte d’intégrité référentielle serait violée, et le SGBD refuserait la suppression.
    ////

15. Écrire les trois requêtes qui permettent la suppression des données du compte de `#!sql 'i<3rgpd'` en suivant la procédure décrite ci-dessus.

    //// html | div.reponse
    ```sql
    UPDATE affirmation
    SET auteur = NULL
    WHERE auteur = 'i<3rgpd';

    DELETE FROM reaction
    WHERE utilisateur = 'i<3rgpd';

    DELETE FROM utilisateur
    WHERE pseudo = 'i<3rgpd';
    ```
    ////

</div>
