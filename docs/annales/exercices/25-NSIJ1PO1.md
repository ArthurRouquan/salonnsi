---
hide:
  - navigation
---

[:lucide-arrow-left: Retour aux sujets](../index.md#sujets-2025){ .retour }

# Sujet 2025 Polynésie Jour 1

/// html | div.pdf-links
[:lucide-file-down: Sujet complet](../pdfs/25-NSIJ1PO1.pdf){ download="25-NSIJ1PO1.pdf" }
[:lucide-file-down: Exercice 1](../pdfs/25-NSIJ1PO1-1.pdf){ download="25-NSIJ1PO1-1.pdf" }
[:lucide-file-down: Exercice 2](../pdfs/25-NSIJ1PO1-2.pdf){ download="25-NSIJ1PO1-2.pdf" }
[:lucide-file-down: Exercice 3](../pdfs/25-NSIJ1PO1-3.pdf){ download="25-NSIJ1PO1-3.pdf" }
///


## Exercice 1 – Cœur de réseau

*Cet exercice porte sur les protocoles réseaux, l’algorithmique et la POO.*

### Partie A

Un cœur de réseau est constitué d’un maillage dans lequel les routeurs $R_1$ à $R_6$ sont reliés par des liaisons physiques dont le débit en Mbps (Méga-bits par seconde) est indiqué sur la figure suivante.

![](assets/25-NSIJ1PO1-1.1.svg){ .center-img }
/// caption
Figure 1. Réseau
///

Derrière chaque routeur $R_1$ à $R_5$, un switch distribue un réseau local $LAN_1$ à $LAN_5$.

Les protocoles utilisés sont le protocole RIP et le protocole OSPF, qui minimisent respectivement le nombre de routeurs traversés et la somme des coûts des liaisons physiques empruntées.

<div class="sl-steps" markdown>

1. Recopier et compléter la table de routage de $R_1$ sachant que le protocole de routage RIP est utilisé.

    La destination est le routeur à atteindre, le prochain saut est le premier routeur traversé et la distance est le nombre de routeurs traversés.

    /// html | div.center-table
    | destination | prochain saut | distance |
    |:-----------:|:-------------:|:--------:|
    | $R_2$       | $R_2$         | 0        |
    | $R_3$       | $R_2$         | 1        |
    | $R_4$       |               |          |
    | $R_5$       |               |          |
    | $R_6$       |               |          |
    ///
    /// caption
    Table de routage $R_1$
    ///

    //// html | div.reponse
    La distance compte ici les routeurs **intermédiaires**&nbsp;: un voisin direct est à distance 0. $R_4$ et $R_5$ sont reliés directement à $R_1$, et $R_6$ est atteint en passant par $R_5$.

    /// html | div.center-table
    | destination | prochain saut | distance |
    |:-----------:|:-------------:|:--------:|
    | $R_2$       | $R_2$         | 0        |
    | $R_3$       | $R_2$         | 1        |
    | $R_4$       | $R_4$         | 0        |
    | $R_5$       | $R_5$         | 0        |
    | $R_6$       | $R_5$         | 1        |
    ///
    ////

1. Un utilisateur du réseau local $LAN_1$ interroge, via son navigateur web, un serveur d’Internet. Détailler, suivant le protocole RIP, la route suivie dans le maillage par la requête à destination de ce serveur.

    //// html | div.reponse
    Internet est accessible par $R_6$, que $R_1$ atteint par le plus petit nombre de routeurs via $R_5$&nbsp;: la requête suit la route $R_1 \to R_5 \to R_6$, puis Internet.
    ////

</div>

Le coût d’une liaison est donné par la relation $\mathrm{coût} = \dfrac{10^2}{d}$, où $d$ est le débit de la liaison en Mbps.

Exemple&nbsp;: le coût de la liaison entre $R_1$ et $R_2$ est $\dfrac{10^2}{10} = 10$.

Le tableau suivant donne le coût de chacune des liaisons physiques entre $R_1$ et les autres routeurs du graphe qui lui sont connectés.

<div class="center-table" markdown>

| routeur | $R_2$ | $R_4$ | $R_5$ |
|:-------:|:-----:|:-----:|:-----:|
| coût    | 10    | 100   | 100   |

</div>
/// caption
Coût des liaisons depuis $R_1$
///

<div class="sl-steps" start="3" markdown>

1. Recopier et compléter la table de routage de $R_1$ sachant que le protocole de routage OSPF est utilisé.

    La distance est la somme totale des coûts des liaisons physiques empruntées pour atteindre la destination.

    /// html | div.center-table
    | destination | prochain saut | distance |
    |:-----------:|:-------------:|:--------:|
    | $R_2$       | $R_2$         | 10       |
    | $R_3$       |               |          |
    | $R_4$       |               |          |
    | $R_5$       |               |          |
    | $R_6$       |               |          |
    ///
    /// caption
    Table de routage $R_1$
    ///

    //// html | div.reponse
    Coûts des liaisons&nbsp;: 10 pour les liaisons à 10 Mbps, 100 pour celles à 1 Mbps et 1 pour celles à 100 Mbps. Les liaisons à 100 Mbps forment la chaîne $R_2 - R_3 - R_4 - R_5 - R_6$, de coût 1 par liaison.

    * $R_3$&nbsp;: $R_1 \to R_2 \to R_3$, coût $10 + 1 = 11$&nbsp;;
    * $R_4$&nbsp;: $R_1 \to R_2 \to R_3 \to R_4$, coût $12$ (contre 20 par $R_2 \to R_4$ et 100 en direct)&nbsp;;
    * $R_5$&nbsp;: $R_1 \to R_2 \to R_3 \to R_4 \to R_5$, coût $13$ (contre 20 par $R_2 \to R_5$ et 100 en direct)&nbsp;;
    * $R_6$&nbsp;: on prolonge jusqu’à $R_6$, coût $14$.

    /// html | div.center-table
    | destination | prochain saut | distance |
    |:-----------:|:-------------:|:--------:|
    | $R_2$       | $R_2$         | 10       |
    | $R_3$       | $R_2$         | 11       |
    | $R_4$       | $R_2$         | 12       |
    | $R_5$       | $R_2$         | 13       |
    | $R_6$       | $R_2$         | 14       |
    ///
    ////

</div>

Un utilisateur du réseau local $LAN_1$ interroge, via son navigateur web, un serveur d’Internet.

<div class="sl-steps" start="4" markdown>

1. Donner, selon le protocole OSPF, la route suivie dans le maillage par la requête à destination de ce serveur.

    //// html | div.reponse
    $R_1 \to R_2 \to R_3 \to R_4 \to R_5 \to R_6$, puis Internet (coût total 14).
    ////

</div>

Le protocole de routage OSPF est toujours utilisé et le routeur $R_2$ tombe en panne.

<div class="sl-steps" start="5" markdown>

1. Donner la nouvelle route suivie dans le maillage par une requête partant du réseau $LAN_1$ à destination d’Internet et en donner la nouvelle valeur de la distance.

    //// html | div.reponse
    Sans $R_2$, $R_1$ ne peut sortir que par $R_4$ ou $R_5$, avec une liaison à 1 Mbps (coût 100)&nbsp;:

    * $R_1 \to R_5 \to R_6$&nbsp;: $100 + 1 = 101$&nbsp;;
    * $R_1 \to R_4 \to R_5 \to R_6$&nbsp;: $100 + 1 + 1 = 102$.

    La nouvelle route est donc $R_1 \to R_5 \to R_6$, de distance **101**.
    ////

</div>

### Partie B

Le réseau $LAN_1$ est supposé disposer d’un serveur DHCP (Dynamic Host Control Protocol) gérant l’attribution d’adresses IPv4. Il est rappelé, ici, qu’une adresse IPv4 est une séquence de 4 octets, généralement représentée par les 4 entiers correspondants en écriture décimale, séparés par des points (notation décimale pointée). Un réseau est caractérisé par des machines dont les adresses ont en commun les $n$ mêmes premiers bits. La notation CIDR du réseau a la forme “adresse réseau / $n$”. Appliqué à une adresse du réseau, le masque permet de calculer le préfixe réseau commun. Il est constitué de 4 octets consécutifs, dont (de gauche à droite) les $n$ premiers bits sont égaux à 1 et les suivants à 0. On obtient l’adresse du réseau en effectuant un ET logique, bit à bit, entre chaque octet composant l’adresse d’une machine et l’octet qui lui correspond dans le masque.

Exemple de ET&nbsp;:

```text
  l'entier 192 s'écrit : 1 1 0 0 0 0 0 0
  l'entier 255 s'écrit : 1 1 1 1 1 1 1 1
---------------------------------------------------------
ET logique, bit à bit : 1 1 0 0 0 0 0 0 ( soit l'entier 192 )
```

<div class="sl-steps" start="6" markdown>

1. Recopier et compléter le tableau suivant correspondant à une machine d’un réseau d’adresse `192.168.1.100` et de masque `255.192.0.0`. Ce tableau détermine l’adresse du réseau (en binaire puis en décimale pointée).

    /// html | div.center-table
    |                       |            |            |            |            |
    |:----------------------|:----------:|:----------:|:----------:|:----------:|
    | machine (binaire)     | `11000000` | `10101000` |            |            |
    | masque (binaire)      | `11111111` | `11000000` | `00000000` | `00000000` |
    | réseau (binaire)      | `11000000` |            |            |            |
    | réseau (déc. pointée) | 192        |            |            |            |
    ///
    /// caption
    Calcul d’une adresse de réseau
    ///

    //// html | div.reponse
    $1 = 00000001_2$ et $100 = 64 + 32 + 4 = 01100100_2$. Le ET avec `11000000` ne garde que les deux premiers bits de `10101000`, soit `10000000` = 128&nbsp;; les deux derniers octets du masque sont nuls.

    /// html | div.center-table
    |                       |            |            |            |            |
    |:----------------------|:----------:|:----------:|:----------:|:----------:|
    | machine (binaire)     | `11000000` | `10101000` | `00000001` | `01100100` |
    | masque (binaire)      | `11111111` | `11000000` | `00000000` | `00000000` |
    | réseau (binaire)      | `11000000` | `10000000` | `00000000` | `00000000` |
    | réseau (déc. pointée) | 192        | 128        | 0          | 0          |
    ///

    L’adresse du réseau est `192.128.0.0` (réseau `192.128.0.0/10`).
    ////

</div>

On obtient le complémentaire d’un octet en échangeant respectivement chacun des 0 et des 1 qui le composent, par un 1 ou un 0.

Par exemple, le complémentaire de `1 1 0 0 1 0 1 0` est `0 0 1 1 0 1 0 1`.

Par un procédé analogue à celui de la question précédente, l’adresse de broadcast d’un réseau est obtenue en effectuant un OU logique bit à bit entre chaque octet composant l’adresse réseau et le complémentaire de l’octet correspondant dans l’écriture binaire du masque.

Exemple de OU&nbsp;:

```text
           12 s'écrit : 0 0 0 0 1 1 0 0
            9 s'écrit : 0 0 0 0 1 0 0 1
------------------------------------------------------------
OU logique, bit à bit : 0 0 0 0 1 1 0 1 ( soit l'entier 13 )
```

<div class="sl-steps" start="7" markdown>

1. Recopier et compléter le tableau ci-après pour déterminer l’adresse de broadcast du réseau suivant (en binaire puis en décimale pointée).

    /// html | div.center-table
    |                            |            |            |            |            |
    |:---------------------------|:----------:|:----------:|:----------:|:----------:|
    | réseau (binaire)           | `11000000` | `10000000` | `00000000` | `00000000` |
    | masque (binaire)           | `11111111` | `11000000` | `00000000` | `00000000` |
    | complément du masque (binaire) |        |            |            |            |
    | broadcast (binaire)        |            |            |            |            |
    | broadcast (déc. pointée)   |            |            |            |            |
    ///
    /// caption
    Calcul d’une adresse de broadcast
    ///

    //// html | div.reponse
    /// html | div.center-table
    |                            |            |            |            |            |
    |:---------------------------|:----------:|:----------:|:----------:|:----------:|
    | réseau (binaire)           | `11000000` | `10000000` | `00000000` | `00000000` |
    | masque (binaire)           | `11111111` | `11000000` | `00000000` | `00000000` |
    | complément du masque (binaire) | `00000000` | `00111111` | `11111111` | `11111111` |
    | broadcast (binaire)        | `11000000` | `10111111` | `11111111` | `11111111` |
    | broadcast (déc. pointée)   | 192        | 191        | 255        | 255        |
    ///

    L’adresse de broadcast est `192.191.255.255`.
    ////

</div>

Une machine du réseau $LAN_1$ a reçu du serveur DHCP l’adresse `172.16.1.100`, avec le masque `255.255.0.0`.

Sa passerelle par défaut a pour adresse `172.16.255.254`.

<div class="sl-steps" start="8" markdown>

1. En déduire les informations suivantes&nbsp;:

    * l’adresse du réseau $LAN_1$ (en décimale pointée)&nbsp;;
    * l’adresse de broadcast (en décimale pointée)&nbsp;;
    * le nombre total d’adresses pouvant être distribuées par le serveur, en ne tenant pas compte des éventuelles restrictions possiblement posées par l’administrateur du réseau.

    //// html | div.reponse
    Le masque `255.255.0.0` conserve les deux premiers octets (réseau en `/16`)&nbsp;:

    * adresse du réseau&nbsp;: `172.16.0.0`&nbsp;;
    * adresse de broadcast&nbsp;: `172.16.255.255`&nbsp;;
    * il reste $16$ bits pour les machines, soit $2^{16} = 65\,536$ adresses, dont 2 réservées (réseau et broadcast)&nbsp;: $65\,534$ adresses de machines. La passerelle `172.16.255.254` en occupe déjà une, de façon fixe&nbsp;: le serveur DHCP peut donc distribuer au plus $65\,533$ adresses (on accepte aussi $65\,534$ si l’on ne retire pas la passerelle).
    ////

</div>

On souhaite, désormais, simuler en Python le fonctionnement du réseau $LAN_1$.

On donne, ci-après, les documentations des méthodes `split` et `join`.

* la documentation de la méthode `split` de la classe `str` est la suivante&nbsp;:

    ```text
    split(self, séparateur)
        Renvoie la liste des sous-chaines de caractères
        délimitées par le séparateur dans l'instance courante de
        chaîne de caractères.
        Exemple :
        >>> 'ab-pq-rs'.split('-')
        ['ab', 'pq', 'rs']
    ```

* la documentation de la méthode `join` de l’objet `str`&nbsp;:

    ```text
    join(self, iterable)
        Fusionne les chaînes de caractères contenues dans iterable
        en le liant par la sous-chaîne depuis laquelle cette
        méthode est appelée.
        Exemple:
        >>> '.'.join(['ab', 'pq', 'rs'])
        'ab.pq.rs'
    ```

On commence par créer la classe `IPv4` suivante.

```python linenums="1"
class IPv4(object):
    def __init__(self, adresse:str):
        """
        Constructeur de la classe de calcul sur une
        adresse IPv4 dont la notation décimale pointée
        est passée en paramètre.
        """
        self.adresse = adresse

    def octets(self)->list[int]:
        """
        Découpe l'adresse décimale pointée en la liste
        des 4 entiers correspondants.
        """
        return [int(i) for i in self.adresse.split(".")]
```

Pour mémoire, l’opérateur `&` entre deux entiers effectue le ET logique bit à bit de la représentation binaire de ces entiers et renvoie l’entier correspondant à la représentation binaire ainsi obtenue.

Exemple&nbsp;:

```pycon
>>> 192 & 255
192
```

<div class="sl-steps" start="9" markdown>

1. Recopier sur la copie et compléter les lignes 15 et 16 du code de la méthode `masquer` de la classe `IPv4`, donné ci-dessous. La méthode doit correspondre au docstring.

    ```python linenums="1"
        def masquer(self, masque: str)->str:
            """
            Détermine le préfixe masqué de l'adresse,
            le masque (décimal pointé) étant passé en
            paramètre.
            >>> add = IPv4('192.168.1.100')
            >>> add.masquer('255.192.0.0')
            '192.128.0.0'
            """
            tmp = []
            ip = self.octets()
            crible = IPv4(masque).octets()
            for i in range(4):
                # Opération booléenne :
                tmp.append(... & ...)
            return ".".join(...)
    ```

    //// html | div.reponse
    On combine octet par octet, puis on reconvertit les entiers en chaînes avant de les joindre (`join` n’accepte que des chaînes)&nbsp;:

    ```python linenums="15"
                tmp.append(ip[i] & crible[i])
            return ".".join([str(octet) for octet in tmp])
    ```
    ////

1. Recopier sur la copie et compléter les lignes 19 et 20 du code de la méthode `adresse_suivante` de la classe `IPv4`, donné ci-dessous. La méthode doit correspondre au docstring.

    ```python linenums="1"
        def adresse_suivante(self, adresse_max:str)->str:
            """
            Détermine l'adresse décimale pointée suivant
            immédiatement l'adresse courante, sous réserve
            d'existence d'une adresse disponible
            >>> add = IPv4('192.168.1.100')
            >>> add.adresse_suivante('192.168.1.254')
            '192.168.1.101'
            >>> add = IPv4('192.168.1.255')
            >>> add.adresse_suivante('192.168.255.254')
            '192.168.2.0'
            """
            assert self.adresse < adresse_max
            liste_courante = self.octets()
            liste_suivante = list()
            retenue = 1
            for index in range(4):
                somme = liste_courante[3 - index] + retenue
                valeur, retenue = ..., ...
                liste_suivante = ...
            return '.'.join(liste_suivante)
    ```

    //// html | div.reponse
    On additionne 1 comme on poserait une addition en base 256&nbsp;: on parcourt les octets de droite à gauche, on garde le reste modulo 256 et on propage la retenue. La liste est construite en ajoutant chaque octet **devant**, sous forme de chaîne pour le `join` final&nbsp;:

    ```python linenums="19"
                valeur, retenue = somme % 256, somme // 256
                liste_suivante = [str(valeur)] + liste_suivante
    ```

    Par exemple, pour `192.168.1.255`&nbsp;: $255 + 1 = 256$ donne 0 avec une retenue de 1, puis $1 + 1 = 2$ sans retenue&nbsp;: on obtient `192.168.2.0`.
    ////

</div>

## Exercice 2 – Baguenaudier

*Cet exercice porte sur la programmation Python et la récursivité.*

Le jeu du baguenaudier est un jeu de casse-tête constitué d’une réglette comportant `n` cases, numérotées de 1 à `n`.

Chaque case peut être soit vide, soit contenir un pion.

«&nbsp;Jouer&nbsp;» une case consiste à placer un pion dans la case (remplir) si elle est vide ou enlever un pion (vider) si elle est remplie.

Initialement, toutes les cases sont vides.

Le but du jeu est de remplir toutes les cases du baguenaudier en suivant les règles suivantes&nbsp;:

* on ne peut jouer qu’une case à la fois&nbsp;;
* chaque case ne peut contenir qu’un pion&nbsp;;
* on peut toujours jouer la case 1&nbsp;;
* si le baguenaudier n’est ni vide ni rempli, on peut aussi jouer la case qui suit la première case remplie&nbsp;;
* aucune autre case ne peut être jouée.

Exemple de situation avec un baguenaudier de 5 cases.

![](assets/25-NSIJ1PO1-2.1.svg){ .center-img }
/// caption
Figure 1. Situation baguenaudier 5 cases
///

Dans cette situation, on peut poser un pion dans la case 1 ou enlever le pion de la case 4 mais on ne peut pas jouer les cases 2, 3 et 5.

<div class="sl-steps" markdown>

1. On considère un baguenaudier à 4 cases sur lequel les trois dernières cases sont remplies.

    Désigner les cases que l’on peut jouer et dessiner l’état du baguenaudier à la suite de chacun des coups possibles.

    //// html | div.reponse
    On peut toujours jouer la case 1. La première case remplie est la case 2&nbsp;: on peut donc aussi jouer la case 3. Aucune autre case n’est jouable.

    * jouer la case 1 la remplit&nbsp;: toutes les cases sont remplies (c’est gagné)&nbsp;;
    * jouer la case 3 la vide&nbsp;: seules les cases 2 et 4 restent remplies.

    ![](assets/25-NSIJ1PO1-2.1C.svg){ .center-img }
    ////

</div>

Pour modéliser le baguenaudier on utilise un tableau (de type `list`) de booléens. Une case vide est représentée par `False` et une case remplie par `True`.

L’exemple de situation du baguenaudier de 5 cases de la Figure 1 présentée plus haut sera ainsi représenté par le tableau suivant.

```python
[False, False, True, True, False]
```

La fonction `initialiser` prend en paramètre un nombre entier `n` et elle renvoie une liste modélisant un baguenaudier vide de `n` cases.

Exemple&nbsp;:

```pycon
>>> initialiser(3)
[False, False, False]
```

<div class="sl-steps" start="2" markdown>

1. Écrire le code de la fonction `initialiser`.

    //// html | div.reponse
    ```python
    def initialiser(n):
        return [False for _ in range(n)]
    ```
    ////

</div>

La fonction `victoire` renvoie un booléen indiquant si toutes les cases du baguenaudier sont remplies.

```python linenums="1"
def victoire(tab):
    for etat_case in tab:
        if etat_case == ...:
            return ...
    ...
```

<div class="sl-steps" start="3" markdown>

1. Recopier et compléter les lignes 3, 4 et 5 du code de la fonction `victoire`.

    //// html | div.reponse
    Dès qu’une case vide est rencontrée, ce n’est pas gagné&nbsp;; si la boucle se termine, toutes les cases sont remplies.

    ```python linenums="1" hl_lines="3-5"
    def victoire(tab):
        for etat_case in tab:
            if etat_case == False:
                return False
        return True
    ```
    ////

</div>

La fonction `indice_premiere_case_occupee` prend en paramètre un tableau `tab` modélisant l’état du baguenaudier et renvoie l’indice de la première case remplie du baguenaudier, ou `None` si le baguenaudier est vide.

Exemples&nbsp;:

```pycon
>>> indice_premiere_case_occupee([True, True, True])
0
>>> indice_premiere_case_occupee([False, False, False, True, True])
3
>>> indice_premiere_case_occupee([False, False, False, False])
# pas de sortie car valeur None
```

<div class="sl-steps" start="4" markdown>

1. Écrire le code de la fonction `indice_premiere_case_occupee`.

    //// html | div.reponse
    ```python
    def indice_premiere_case_occupee(tab):
        for i in range(len(tab)):
            if tab[i]:
                return i
        return None
    ```
    ////

</div>

La fonction `coup_valide` prend en paramètres `tab` qui est une liste modélisant l’état d’un baguenaudier, et un entier `case` qui est l’indice de la case à jouer. La fonction renvoie `True` si le coup respecte les règles et `False` si ce n’est pas le cas.

L’indice de la première case du jeu est 0. Pour que le coup soit valide, il faut aussi s’assurer que l’indice est un entier positif inférieur à la longueur de `tab`.

<div class="sl-steps" start="5" markdown>

1. Écrire le code la fonction `coup_valide`.

    //// html | div.reponse
    La case d’indice 0 est toujours jouable. Une autre case ne l’est que si le baguenaudier n’est ni vide ni rempli et qu’elle suit immédiatement la première case remplie.

    ```python
    def coup_valide(tab, case):
        if case < 0 or case >= len(tab):
            return False
        if case == 0:
            return True
        if victoire(tab):  # baguenaudier rempli
            return False
        premiere = indice_premiere_case_occupee(tab)
        if premiere is None:  # baguenaudier vide
            return False
        return case == premiere + 1
    ```
    ////

</div>

La fonction `changer_case` prend en paramètres un tableau `tab` modélisant l’état du baguenaudier et un indice de case nommé `case`. Si le coup désigné par `case` est valide, la fonction renvoie le tableau modélisant le baguenaudier obtenu après avoir changé l’état de la case correspondante. Si le coup joué n’est pas valide, le baguenaudier passé en paramètre est renvoyé sans modification.

Exemples&nbsp;:

```pycon
>>> changer_case([False, False, False], 1) # coup non valide
[False, False, False]
>>> changer_case([False, False, False], 0) # coup valide
[True, False, False]
>>> changer_case([False, True, False], 2)  # coup valide
[False, True, True]
```

<div class="sl-steps" start="6" markdown>

1. Écrire le code de la fonction `changer_case`.

    //// html | div.reponse
    ```python
    def changer_case(tab, case):
        if coup_valide(tab, case):
            tab[case] = not tab[case]
        return tab
    ```

    On modifie ici le tableau en place avant de le renvoyer. Pour ne pas modifier le paramètre, on peut aussi travailler sur une copie `nouveau = tab[:]`, puis renvoyer `nouveau`.
    ////

</div>

La résolution d’un baguenaudier de 3 cases, en Figure 2 et 4 cases, en Figure 3 sont données ci-dessous.

![](assets/25-NSIJ1PO1-2.2.svg){ .center-img }
/// caption
Figure 2. Résolution du baguenaudier à 3 cases
///

![](assets/25-NSIJ1PO1-2.3.svg){ .center-img }
/// caption
Figure 3. Résolution du baguenaudier à 4 cases (lire la première colonne puis la seconde)
///

Il est possible d’obtenir la solution du jeu du baguenaudier, sous forme d’affichage, en utilisant des fonctions récursives nommées `vider` et `remplir`. Ces deux fonctions prennent en paramètre un entier `n` correspondant au nombre de cases du jeu. La fonction `vider` vide un baguenaudier de `n` cases initialement remplies. La fonction `remplir` remplit un baguenaudier de `n` cases initialement vides.

Le code de la fonction `vider`, incomplet, est donné ci-dessous. On notera que les cases sont numérotées à partir de 1 dans la suite et que l’appel `vider(0)` ne fait rien.

```python linenums="1"
def vider(n):
    if n == 1:
        print('Vider case 1')
    elif n > 1:
        vider(n-2)
        print(...)
        remplir(n-2)
        vider(n-1)
```

<div class="sl-steps" start="7" markdown>

1. Recopier et compléter la ligne 6 du code de la fonction `vider` pour qu’elle affiche le texte `'Vider case '` suivi de la valeur de l’entier `n`.

    //// html | div.reponse
    ```python linenums="6"
            print('Vider case ' + str(n))
    ```
    ////

1. En supposant que l’appel `remplir(1)` affiche `'Remplir case 1'` et que l’appel `remplir(0)` ne fait rien, donner les affichages, dans la console, produits par l’exécution de `vider(3)`.

    //// html | div.reponse
    `vider(3)` appelle successivement `vider(1)`, affiche `Vider case 3`, puis appelle `remplir(1)` et `vider(2)`&nbsp;; ce dernier appel donne `vider(0)` (rien), `Vider case 2`, `remplir(0)` (rien) et `vider(1)`.

    ```text
    Vider case 1
    Vider case 3
    Remplir case 1
    Vider case 2
    Vider case 1
    ```

    On vérifie la suite d’états&nbsp;: ●●● → ○●● → ○●○ → ●●○ → ●○○ → ○○○.
    ////

1. En vous inspirant de la fonction `vider`, de la résolution donnée à la question précédente pour `n = 3` et des Figures 2 et 3, écrire le code de la fonction récursive `remplir`.

    //// html | div.reponse
    Pour remplir `n` cases, on remplit d’abord les `n - 1` premières, puis on vide les `n - 2` premières&nbsp;: la case `n - 1` est alors la première remplie, et l’on peut remplir la case `n`. Il reste à remplir de nouveau les `n - 2` premières cases.

    ```python
    def remplir(n):
        if n == 1:
            print('Remplir case 1')
        elif n > 1:
            remplir(n-1)
            vider(n-2)
            print('Remplir case ' + str(n))
            remplir(n-2)
    ```

    Pour `n = 4`, on obtient bien la suite de la Figure 3&nbsp;: R1, R2, V1, R3, R1, V2, V1, R4, R1, R2.
    ////

1. On envisage d’utiliser la fonction `vider` pour un baguenaudier de 2000 cases. Expliquer si ce code est adapté à un baguenaudier de si grande taille. Justifier votre réponse.

    //// html | div.reponse
    Non, pour deux raisons.

    * **Profondeur de récursion.** `vider(n)` appelle `vider(n-1)`, qui appelle `vider(n-2)`, etc.&nbsp;: la pile d’appels atteint une profondeur d’environ 2000. Cela dépasse la limite par défaut de Python (environ 1000 appels imbriqués), et le programme s’arrête sur une `RecursionError`.
    * **Nombre de coups.** Le nombre de coups vérifie $c(n) = c(n-1) + 2c(n-2) + 1$, qui croît comme $2^n$ (il vaut environ $\frac{2}{3} \times 2^n$). Pour $n = 2000$, il faudrait de l’ordre de $10^{600}$ affichages&nbsp;: même en augmentant la limite de récursion, l’exécution ne se terminerait jamais en pratique.
    ////

</div>

## Exercice 3 – Gestionnaire de mots de passe

*Cet exercice porte sur la programmation en Python, les bases de données relationnelles, le langage SQL, les systèmes d’exploitation et la sécurisation des communications.*

Pour simplifier la gestion de ses mots de passe, Alice décide de créer un gestionnaire de mots de passe regroupant les informations de connexion de chaque site qu’elle utilise.

### Partie A

Dans cette partie, on s’intéresse à la création des mots de passe d’Alice. On s’aidera de la table ASCII de la Figure 1 donnant le code ASCII en décimal et en hexadécimal des différents caractères utilisés dans ce sujet (lettres minuscules, lettres majuscules et les caractères spéciaux encadrés).

![](assets/25-NSIJ1PO1-3.1.svg){ .center-img }
/// caption
Figure 1. Table ASCII (codes 32 à 127). Les caractères spéciaux utilisés dans ce sujet sont sur fond grisé.
///

Alice souhaite créer une fonction Python `gen_mdp` lui permettant de créer aléatoirement un mot de passe. Cette fonction&nbsp;:

* prend en paramètres&nbsp;:
    * `longueur` (de type `int`)&nbsp;: le nombre de caractères du mot de passe&nbsp;;
    * `cont_min` (de type `bool`)&nbsp;: un booléen indiquant si le mot de passe peut contenir des minuscules (`True`) ou non (`False`)&nbsp;;
    * `cont_maj` (de type `bool`)&nbsp;: un booléen indiquant si le mot de passe peut contenir des majuscules (`True`) ou non (`False`)&nbsp;;
    * `cont_spe` (de type `bool`)&nbsp;: un booléen indiquant si le mot de passe peut contenir des caractères spéciaux (`True`) ou non (`False`)&nbsp;;
* et renvoie un mot de passe (de type `str`) respectant les conditions définies par les paramètres.

On donne ci-dessous le code de la fonction `gen_mdp` qui sera à compléter au fur et à mesure des questions.

```python linenums="1"
from random import randint

def gen_mdp(longueur, cont_min, cont_maj, cont_spe):
    # Pour qu'un mot de passe soit non vide, il doit
    # pouvoir contenir des minuscules ou des majuscules
    # ou des caractères spéciaux.
    assert (cont_min or cont_maj or cont_spe)
    minuscules = [chr(i) for i in ...]
    majuscules = [...]
    caracteres_speciaux = ... + ...
    jeu_caracteres = []
    if cont_min:
        ...
    ...
        ...
    ...
        ...
    mot_de_passe = ''
    n = len(jeu_caracteres)
    for i in range(longueur):
        mot_de_passe = ...
    return mot_de_passe
```

On rappelle que l’opérateur `+` permet en Python d’additionner deux éléments de type `int`, mais aussi de concaténer deux éléments de type `list`, ou encore deux éléments de type `str`.

On rappelle également que `chr(i)` renvoie la chaîne représentant un caractère dont le code ASCII est le nombre entier `i`.

Par exemple, `chr(97)` renvoie la chaîne de caractères `'a'`, tandis que `chr(33)` renvoie la chaîne de caractères `'!'`.

<div class="sl-steps" markdown>

1. Alice s’inscrit sur un nouveau site lui demandant de créer un mot de passe de 8 caractères minimum, composé uniquement de majuscules et de minuscules. Écrire un appel à la fonction `gen_mdp` qui permette de répondre aux exigences de ce site.

    //// html | div.reponse
    ```python
    gen_mdp(8, True, True, False)
    ```

    (Toute longueur supérieure ou égale à 8 convient, par exemple `gen_mdp(12, True, True, False)`.)
    ////

</div>

On admet que les caractères spéciaux sont uniquement ceux encadrés à la Figure 1.

<div class="sl-steps" start="2" markdown>

1. Recopier et compléter les lignes 8 à 10 du code de la fonction `gen_mdp` permettant d’initialiser les trois variables `minuscules`, `majuscules` et `caracteres_speciaux`. On utilisera obligatoirement la syntaxe de tableaux donnés en compréhension pour cette initialisation.

    Après cette initialisation, on doit avoir&nbsp;:

    * `minuscules` initialisée à `['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z']`
    * `majuscules` initialisée à `['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']`
    * `caracteres_speciaux` initialisée à `['!', '"', '#', '$', '%', '&', "'", '(', ')', '*', '+', ',', '-', '.', '/', ':', ';', '<', '=', '>', '?', '@']`

    //// html | div.reponse
    D’après la table, les minuscules ont les codes 97 à 122, les majuscules 65 à 90, et les caractères spéciaux forment deux plages&nbsp;: 33 à 47 (`!` à `/`) et 58 à 64 (`:` à `@`). Comme `range` exclut sa borne de fin&nbsp;:

    ```python linenums="8"
        minuscules = [chr(i) for i in range(97, 123)]
        majuscules = [chr(i) for i in range(65, 91)]
        caracteres_speciaux = [chr(i) for i in range(33, 48)] + [chr(i) for i in range(58, 65)]
    ```
    ////

1. La variable `jeu_caracteres` de la fonction `gen_mdp` est une liste contenant tous les caractères autorisés pour fabriquer un nouveau mot de passe. Recopier et compléter la ligne 13 du code de la fonction `gen_mdp`, puis écrire les autres lignes de code afin de créer la variable `jeu_caracteres`. Le nombre de lignes de code à insérer est laissé à l’appréciation du candidat.

    //// html | div.reponse
    ```python linenums="12"
        if cont_min:
            jeu_caracteres = jeu_caracteres + minuscules
        if cont_maj:
            jeu_caracteres = jeu_caracteres + majuscules
        if cont_spe:
            jeu_caracteres = jeu_caracteres + caracteres_speciaux
    ```
    ////

1. La documentation de la fonction `randint` indique que `randint(a, b)` renvoie un entier aléatoire compris entre les entiers `a` et `b` incluant les deux extrémités `a` et `b`. Recopier et compléter la ligne 21 du code de la fonction `gen_mdp`.

    //// html | div.reponse
    Les indices valides de `jeu_caracteres` vont de 0 à `n - 1`&nbsp;:

    ```python linenums="21"
            mot_de_passe = mot_de_passe + jeu_caracteres[randint(0, n - 1)]
    ```
    ////

1. Un site demande de créer un mot de passe possédant obligatoirement les caractéristiques suivantes&nbsp;:

    * le mot de passe doit contenir au moins 12 caractères&nbsp;;
    * le mot de passe doit contenir au moins un caractère spécial et au moins une lettre minuscule.

    Expliquer en quoi le code de la fonction `gen_mdp` peut renvoyer un mot de passe qui ne répond pas aux exigences du site.

    //// html | div.reponse
    Les paramètres indiquent seulement quels caractères sont **autorisés**, pas qu’ils sont **présents**. Avec `gen_mdp(12, True, False, True)`, chaque caractère est tiré au hasard parmi les minuscules et les caractères spéciaux. Rien n’empêche que les 12 tirages tombent tous sur des minuscules (ou tous sur des caractères spéciaux)&nbsp;: le mot de passe ne contient alors aucun caractère spécial (ou aucune minuscule).
    ////

</div>

### Partie B

Dans cette partie, on pourra utiliser les clauses du langage SQL pour&nbsp;:

* construire des requêtes d’interrogation à l’aide de `SELECT`, `FROM`, `WHERE` (avec les opérateurs logiques `AND`, `OR`), `JOIN ... ON`&nbsp;;
* construire des requêtes d’insertion et de mise à jour à l’aide de `UPDATE`, `INSERT`, `DELETE`&nbsp;;
* affiner les recherches à l’aide de `DISTINCT`, `ORDER BY`.

Alice souhaite mettre en œuvre une base de données composée des deux tables `compte` et `site` dont des extraits sont donnés dans les tableaux suivants.

<div class="center-table" markdown>

| mot_de_passe   | utilisateur             | renouvellement | id_site |
|:---------------|:------------------------|:--------------:|:-------:|
| `Asrtg!Myfj`   | aliceB24                | 2022-06-30     | 1       |
| `@rDfohpj!&`   | aliceB24                | 2021-03-12     | 2       |
| `GxRGDxc(u-PM` | alice_B@votremailp.me   | 2018-10-14     | 4       |
| `Ghcj=+f*AZs`  | alice1276               | 2022-06-30     | 3       |
| `cYFgt!:Ehr;`  | alice_B2@votremailp.me  | 2022-06-30     | 4       |

</div>
/// caption
compte
///

<div class="center-table" markdown>

| id | nom_site     | url                                         |
|:--:|:-------------|:--------------------------------------------|
| 1  | Vosnotes     | https://logi-educ.net/vosnotes/eleve.html   |
| 2  | Banque Perso | https://www.banqueperso.fr/connexion.html   |
| 3  | Elec verte   | https://espace-client.ev.fr/login           |
| 4  | Votremailp   | https://account.votremailp.me/login         |

</div>
/// caption
site
///

* L’attribut `mot_de_passe` est une clé primaire de la table `compte`.
* L’attribut `id` est une clé primaire de la table `site`.
* L’attribut `renouvellement`, correspondant au dernier renouvellement du mot de passe, est une chaîne de caractères de format AAAA-MM-JJ. Ainsi un mot de passe renouvelé le 21 février 2025 correspond à un attribut `renouvellement` de `'2025-02-21'`.
* Dans la table `compte`, l’attribut `id_site` est une clé étrangère référençant l’attribut `id` de la table `site`.

<div class="sl-steps" start="6" markdown>

1. Expliquer en quoi il n’est pas possible, pour Alice, d’avoir le même mot de passe pour deux sites différents.

    //// html | div.reponse
    `mot_de_passe` est la clé primaire de la table `compte`&nbsp;: deux enregistrements ne peuvent pas avoir la même valeur pour cet attribut (contrainte d’unicité). Deux comptes, même sur des sites différents, ne peuvent donc pas partager le même mot de passe.
    ////

1. Écrire la requête SQL permettant d’afficher toutes les URL enregistrées dans la base de données.

    //// html | div.reponse
    ```sql
    SELECT url FROM site;
    ```
    ////

1. La Banque Perso a demandé à Alice de renouveler son mot de passe. Elle remplace le mot de passe `'@rDfohpj!&'` par `'yhTS?d@UTJe'`. Écrire la requête SQL permettant de faire la modification dans la base de données. Dans cette question, on ignorera l’attribut `renouvellement` et on ne cherchera pas à le mettre à jour.

    //// html | div.reponse
    ```sql
    UPDATE compte
    SET mot_de_passe = 'yhTS?d@UTJe'
    WHERE mot_de_passe = '@rDfohpj!&';
    ```
    ////

</div>

On rappelle que le langage SQL utilise l’ordre lexicographique (ordre du dictionnaire) pour comparer deux éléments de type texte. Selon cet ordre, on a par exemple `'3'` supérieur à `'1'` et `'python'` est inférieur à `'sql'`.

<div class="sl-steps" start="9" markdown>

1. À la date du 20 mars 2025, Alice a décidé de lister tous les mots de passe qui n’ont pas été renouvelés depuis plus d’un an. Écrire la requête SQL permettant de donner la liste des `id_site` concernés.

    //// html | div.reponse
    Un mot de passe non renouvelé depuis plus d’un an l’a été pour la dernière fois avant le 20 mars 2024&nbsp;:

    ```sql
    SELECT id_site
    FROM compte
    WHERE renouvellement < '2024-03-20';
    ```

    Sur l’extrait, tous les comptes sont concernés&nbsp;: la requête renvoie 1, 2, 4, 3, 4 (avec `DISTINCT`, chaque site n’apparaît qu’une fois).
    ////

1. Donner une raison pour laquelle Alice a préféré choisir le format AAAA-MM-JJ pour l’attribut `renouvellement` plutôt que le format JJ-MM-AAAA.

    //// html | div.reponse
    Avec le format AAAA-MM-JJ, les éléments sont rangés du plus significatif (l’année) au moins significatif (le jour)&nbsp;: l’ordre lexicographique des chaînes coïncide alors avec l’ordre chronologique. On peut donc comparer ou trier des dates directement avec `<`, `>` ou `ORDER BY`. Avec JJ-MM-AAAA, on aurait par exemple `'12-03-2021' > '01-01-2025'`, alors que la première date est antérieure.
    ////

1. Écrire une requête SQL permettant d’afficher tous les utilisateurs et les mots de passe du ou des sites de nom `'Votremailp'` dont l’identifiant est supposé non connu. Le résultat devra être affiché par ordre chronologique de date de renouvellement de mot de passe.

    //// html | div.reponse
    L’identifiant du site n’étant pas connu, on fait une jointure pour filtrer sur `nom_site`&nbsp;:

    ```sql
    SELECT compte.utilisateur, compte.mot_de_passe
    FROM compte
    JOIN site ON compte.id_site = site.id
    WHERE site.nom_site = 'Votremailp'
    ORDER BY compte.renouvellement;
    ```
    ////

1. Pour réaliser le projet, il aurait été possible de regrouper toutes les informations dans une seule table mais Alice a choisi d’utiliser deux tables&nbsp;: les tables `site` et `compte`. Donner un avantage impliqué par le choix d’Alice.

    //// html | div.reponse
    On évite la **redondance**&nbsp;: le nom et l’URL d’un site ne sont stockés qu’une seule fois, même si Alice y possède plusieurs comptes (comme pour Votremailp). On économise de la place et on évite les incohérences&nbsp;: si l’URL d’un site change, une seule ligne de `site` est à mettre à jour, au lieu de toutes les lignes des comptes concernés.
    ////

</div>

### Partie C

Dans cette partie, on s’intéresse à la sécurité du gestionnaire de mots de passe d’Alice. Alice utilise un système d’exploitation multi-utilisateurs basé sur Linux et elle a les droits de lecture, d’écriture et d’exécution dans son répertoire personnel `/home`.

La base de données est stockée dans un fichier `gestionnaire.db`. Alice décide de chiffrer ce fichier. Elle crée un fichier `chiffrement.py` dans lequel elle écrit le code d’une fonction Python `chiffrement` dont la documentation est donnée ci-après.

```python linenums="1"
def chiffrement(f_source, f_dest, f_cle):
    '''Crée un fichier f_dest contenant les données
    du fichier f_source chiffrées selon la clé
    contenue dans le fichier f_cle.
    f_source (str) : chemin vers le fichier à chiffrer
    f_dest (str) : chemin vers le fichier chiffré
    f_cle (str) : chemin vers le fichier contenant la clé
    '''
```

On donne l’arborescence de fichiers utilisée par Alice sur la Figure 2.

![](assets/25-NSIJ1PO1-3.2.svg){ .center-img }
/// caption
Figure 2. Arborescence de fichiers
///

Alice ouvre un interpréteur Python dans le répertoire `Documents`, qui est ainsi le répertoire courant (ou répertoire de travail) et exécute le contenu du fichier `chiffrement.py`.

<div class="sl-steps" start="13" markdown>

1. Écrire l’appel à la fonction `chiffrement` permettant, à l’aide de la clé contenue dans le fichier `cle`, de chiffrer le fichier `gestionnaire.db` en créant le fichier chiffré `secret.db` dans le répertoire `Perso`.

    //// html | div.reponse
    Depuis `Documents`, `..` désigne le répertoire parent `home`&nbsp;:

    ```python
    chiffrement('gestionnaire.db', '../Perso/secret.db', '../Perso/cle')
    ```

    Avec des chemins absolus&nbsp;: `chiffrement('/home/Documents/gestionnaire.db', '/home/Perso/secret.db', '/home/Perso/cle')`.
    ////

</div>

L’algorithme de chiffrement consiste à appliquer l’opération OU-exclusif bit à bit entre le fichier source et le fichier contenant la clé de chiffrement.

Le premier bit du fichier chiffré est le résultat du OU-exclusif entre le premier bit du fichier source et le premier bit du fichier clé. De même, le deuxième bit est obtenu par le OU-exclusif entre les deuxièmes bits de ces deux fichiers et ainsi de suite.

On suppose, pour simplifier, que le fichier contenant la clé est de la même taille que le fichier source, qui est donc aussi la taille du fichier chiffré.

On rappelle ci-après la table de vérité du OU-exclusif, noté XOR.

<div class="center-table" markdown>

| a | b | a XOR b |
|:-:|:-:|:-------:|
| 0 | 0 | 0       |
| 0 | 1 | 1       |
| 1 | 0 | 1       |
| 1 | 1 | 0       |

</div>
/// caption
Table de vérité du XOR
///

On rappelle que l’hexadécimal correspond à l’écriture des entiers dans la base 16. Les chiffres de cette base sont notés 0, 1, 2, 3, 4, 5, 6, 7, 8, 9, A, B, C, D, E, F.

<div class="sl-steps" start="14" markdown>

1. Donner le résultat, en écriture hexadécimale, de l’opération OU-exclusif bit à bit entre deux octets dont les écritures hexadécimales sont respectivement A3 et 59.

    //// html | div.reponse
    Chaque chiffre hexadécimal correspond à 4 bits&nbsp;:

    ```text
          A3 = 1010 0011
          59 = 0101 1001
    ---------------------
     A3 XOR 59 = 1111 1010
    ```

    $1111_2 = \mathrm{F}$ et $1010_2 = \mathrm{A}$&nbsp;: le résultat est **FA**.
    ////

1. Montrer que, pour tous bits a et b, on a la propriété suivante&nbsp;: (a XOR b) XOR b = a.

    //// html | div.reponse
    On vérifie les quatre cas possibles&nbsp;:

    /// html | div.center-table
    | a | b | a XOR b | (a XOR b) XOR b |
    |:-:|:-:|:-------:|:---------------:|
    | 0 | 0 | 0       | 0               |
    | 0 | 1 | 1       | 0               |
    | 1 | 0 | 1       | 1               |
    | 1 | 1 | 0       | 1               |
    ///

    La dernière colonne est identique à la colonne a&nbsp;: on a bien (a XOR b) XOR b = a. Autrement dit, faire un XOR avec 0 ne change pas un bit, et faire deux fois un XOR avec 1 l’inverse deux fois.
    ////

1. Indiquer, en justifiant, si le chiffrement utilisé par Alice est symétrique ou asymétrique.

    //// html | div.reponse
    Le chiffrement est **symétrique**. D’après la question précédente, appliquer de nouveau le XOR avec la même clé au fichier chiffré redonne le fichier d’origine&nbsp;: la même clé sert à chiffrer et à déchiffrer. Par exemple, `chiffrement('../Perso/secret.db', 'gestionnaire.db', '../Perso/cle')` restaure la base.
    ////

</div>

Alice exécute la commande `ls -l secret.db` et obtient la réponse donnée ci-dessous&nbsp;:

```text
-rw-r--r-- 1 alice eleves 42480 mars 25 11:57 secret.db
```

<div class="sl-steps" start="17" markdown>

1. Justifier le fait qu’un attaquant a le champ libre pour tenter un déchiffrement du fichier `secret.db` et expliquer ce que devrait faire Alice pour corriger ce problème.

    //// html | div.reponse
    Les droits `rw-r--r--` signifient&nbsp;: lecture et écriture pour la propriétaire `alice`, lecture pour les membres du groupe `eleves`, et lecture pour **tous les autres utilisateurs**. Sur ce système multi-utilisateurs, n’importe qui peut donc copier `secret.db` et chercher à le déchiffrer à loisir. C’est d’autant plus dangereux que la clé `cle` est stockée sur la même machine et a probablement les mêmes droits.

    Alice doit retirer les droits de lecture au groupe et aux autres&nbsp;:

    ```bash
    chmod 600 secret.db      # ou chmod go-r secret.db → -rw-------
    ```

    Elle doit faire de même pour le fichier `cle` (et, idéalement, le stocker ailleurs, par exemple sur un support amovible), et supprimer la version en clair `gestionnaire.db`.
    ////

</div>

### Partie D

On donne ci-dessous quatre bonnes pratiques proposées par le gouvernement en matière de gestion des mots de passe.

* P1&nbsp;: Utilisez un mot de passe différent pour chaque accès (messagerie, banque en ligne, comptes de réseaux sociaux, etc.)&nbsp;: en cas de compromission de l’un de vos comptes, cela évitera l’effet boule de neige.
* P2&nbsp;: Créez un mot de passe suffisamment long, complexe et inattendu, de 8 caractères minimum, contenant des minuscules, des majuscules, des chiffres et des caractères spéciaux.
* P3&nbsp;: Ne communiquez jamais votre mot de passe à un tiers&nbsp;: aucune organisation ou personne de confiance ne vous demandera de lui communiquer votre mot de passe.
* P4&nbsp;: Utilisez un gestionnaire de mots de passe&nbsp;: pas simple de retenir tous ses codes de connexion&nbsp;! Heureusement des outils de type «&nbsp;coffres forts de mots de passe&nbsp;» existent. Ces derniers mémorisent tous vos mots de passe et vous permettent d’en générer de manière aléatoire.

*Source&nbsp;: d’après https://cyber.gouv.fr/bonnes-pratiques-protegez-vous*

<div class="sl-steps" start="18" markdown>

1. En justifiant votre réponse, préciser en quoi les choix d’Alice dans la conception de son gestionnaire de mots de passe respectent ou non chacune des quatre bonnes pratiques mentionnées.

    //// html | div.reponse
    * **P1 – respectée**&nbsp;: `mot_de_passe` est la clé primaire de `compte`, donc la base interdit d’utiliser deux fois le même mot de passe.
    * **P2 – partiellement respectée**&nbsp;: `gen_mdp` produit des mots de passe aléatoires (donc inattendus) dont on peut choisir la longueur, mais elle n’utilise **jamais de chiffres**. De plus, elle ne garantit pas la présence de chaque type de caractère (question 5), et rien n’impose une longueur d’au moins 8.
    * **P3 – fragilisée**&nbsp;: Alice ne communique pas volontairement ses mots de passe, mais son fichier chiffré (et sans doute la clé, stockée sur la même machine) est lisible par tous les utilisateurs du système. Tant qu’elle n’a pas corrigé les droits (question 17), d’autres personnes peuvent y accéder.
    * **P4 – respectée**&nbsp;: Alice a justement conçu un gestionnaire qui mémorise ses mots de passe (base de données chiffrée) et en génère aléatoirement (`gen_mdp`).
    ////

</div>
