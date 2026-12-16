---
hide:
  - navigation
---

[:lucide-arrow-left: Retour aux sujets](../index.md#sujets-2024){ .retour }

# Sujet 2024 Métropole Jour 2 (remplacement)

/// html | div.pdf-links
[:lucide-file-down: Sujet complet](../pdfs/24-NSIJ2ME3.pdf){ download="24-NSIJ2ME3.pdf" }
[:lucide-file-down: Exercice 1](../pdfs/24-NSIJ2ME3-1.pdf){ download="24-NSIJ2ME3-1.pdf" }
[:lucide-file-down: Exercice 2](../pdfs/24-NSIJ2ME3-2.pdf){ download="24-NSIJ2ME3-2.pdf" }
[:lucide-file-down: Exercice 3](../pdfs/24-NSIJ2ME3-3.pdf){ download="24-NSIJ2ME3-3.pdf" }
///


## Exercice 1 – Terminaison et décidabilité

*Cet exercice porte sur l’exécution d’un programme Python et sur la décidabilité.*

Dans cet exercice, on dira qu’un appel `f(x)`, où `f` est une fonction Python prenant un argument et `x` est une valeur, *termine* lorsque l’évaluation de `f(x)` renvoie toujours une valeur au bout d’un nombre fini d’étapes. A l’opposé, un tel appel *ne termine pas* s’il est possible qu’il effectue des instructions à l’infini.

### Partie A&nbsp;: boucle `while`

Commençons par un premier exemple, avec une fonction prenant un entier en argument et utilisant une boucle `while`.

```python linenums="1"
def f1(n):
    i = n
    while i != 10:
        i = i + 1
    return i
```

<div class="sl-steps" markdown>

1. Sur votre copie, donner les valeurs successives de la variable `i` lors de l’exécution de `f1(7)`, et indiquer si `f1(7)` termine.

    //// html | div.reponse
    `i` prend successivement les valeurs 7, 8, 9 et 10. La condition `i != 10` devient alors fausse&nbsp;: `f1(7)` termine et renvoie 10.
    ////

1. Indiquer si l’appel `f1(-2)` se termine. Si oui, indiquer la valeur renvoyée.

    //// html | div.reponse
    Oui&nbsp;: `i` augmente de 1 à chaque tour, de −2 jusqu’à 10, soit 12 tours. L’appel renvoie **10**.
    ////

1. Sur votre copie, donner les 5 premières valeurs prises par la variable `i` lors de l’exécution de `f1(12)`, et indiquer si l’appel `f1(12)` va terminer ou non.

    //// html | div.reponse
    12, 13, 14, 15, 16… `i` est déjà supérieur à 10 et ne fait qu’augmenter&nbsp;: il ne vaudra jamais 10. L’appel `f1(12)` **ne termine pas**.
    ////

1. Préciser pour quels entiers `n` l’appel `f1(n)` se termine.

    //// html | div.reponse
    L’appel `f1(n)` termine si et seulement si $n \leqslant 10$.
    ////

</div>

### Partie B&nbsp;: fonction récursive

Prenons maintenant un deuxième exemple, avec une fonction récursive (prenant elle aussi un entier en argument).

```python linenums="1"
def f2(n):
    if n == 0:
        return 0
    else:
        return n + f2(n-2)
```

<div class="sl-steps" start="5" markdown>

1. L’appel `f2(4)` termine-t-il&nbsp;? Si oui, indiquer la valeur renvoyée par `f2(4)`&nbsp;; sinon, justifier brièvement.

    //// html | div.reponse
    Oui&nbsp;: `f2(4)` = `4 + f2(2)` = `4 + 2 + f2(0)` = $4 + 2 + 0 = 6$.
    ////

1. L’appel `f2(5)` termine-t-il&nbsp;? Si oui, indiquer la valeur renvoyée par `f2(5)`&nbsp;; sinon, justifier brièvement.

    //// html | div.reponse
    Non&nbsp;: les appels successifs portent sur 5, 3, 1, −1, −3… L’argument reste impair, il ne vaut donc jamais 0 et le cas de base n’est jamais atteint. Les appels récursifs se poursuivent indéfiniment (en pratique, Python s’arrête sur une `RecursionError`).
    ////

1. Déterminer l’ensemble des entiers naturels `n` pour lesquels l’appel `f2(n)` termine.

    //// html | div.reponse
    L’appel `f2(n)` termine exactement pour les entiers naturels **pairs**&nbsp;: en retirant 2 à chaque appel, on atteint 0.
    ////

1. Écrire une fonction Python `infini`, récursive, telle que l’appel `infini(n)` ne termine pour aucun entier `n`.

    //// html | div.reponse
    Il suffit de ne prévoir aucun cas de base&nbsp;:

    ```python
    def infini(n):
        return infini(n)
    ```
    ////

</div>

### Partie C&nbsp;: le problème de l’arrêt

On se demande maintenant s’il est possible d’écrire une fonction `arret` qui prend en arguments une chaîne de caractères `code_f` contenant le code d’une fonction `f` et un argument `x` de `f`, et tel que `arret(code_f, x)` renvoie `True` si l’appel `f(x)` va terminer et `False` sinon.

Dans la suite de cet exercice, on suppose disposer d’une telle fonction `arret` et on implémente la fonction suivante, utilisant cette fonction `arret`, ainsi que la fonction `infini` de la question précédente dont l’appel `infini(n)` ne termine jamais quelle que soit la valeur de `n`.

```python linenums="1"
def paradoxe(x):
    if arret(x, x):
        infini(42)
    else:
        return 0
```

De même, on suppose disposer d’une variable `code_paradoxe` contenant le code de la fonction `paradoxe` sous la forme d’une chaîne de caractères, et on s’intéresse à l’appel `paradoxe(code_paradoxe)`.

Cet appel de fonction commence par effectuer le test `arret(code_paradoxe, code_paradoxe)` dans le `if` de la ligne 2.

<div class="sl-steps" start="9" markdown>

1. Dans le cas où `arret(code_paradoxe, code_paradoxe)` renvoie `True`, préciser la prochaine instruction à être exécutée. Dans ce cas, expliquer si l’appel `paradoxe(code_paradoxe)` termine.

    //// html | div.reponse
    L’instruction suivante est `infini(42)` (ligne 3), qui ne termine pas&nbsp;: l’appel `paradoxe(code_paradoxe)` **ne termine pas**. Or `arret` a renvoyé `True`, ce qui signifie justement qu’il termine. Contradiction.
    ////

1. Dans le cas où `arret(code_paradoxe, code_paradoxe)` renvoie `False`, préciser la prochaine instruction à être exécutée. Dans ce cas, expliquer si l’appel `paradoxe(code_paradoxe)` termine.

    //// html | div.reponse
    L’instruction suivante est `return 0` (ligne 5)&nbsp;: l’appel `paradoxe(code_paradoxe)` **termine**. Or `arret` a renvoyé `False`, ce qui signifie qu’il ne termine pas. Contradiction.
    ////

1. En déduire qu’une telle fonction `arret` ne peut exister.

    //// html | div.reponse
    Si `arret` existait, l’appel `arret(code_paradoxe, code_paradoxe)` renverrait `True` ou `False`. Dans les deux cas, on vient d’aboutir à une contradiction&nbsp;: la réponse de `arret` est fausse. L’hypothèse est donc absurde, et aucune fonction `arret` ne peut exister. Le problème de l’arrêt est **indécidable**&nbsp;: aucun programme ne peut décider, pour tout programme et toute entrée, si l’exécution se termine.
    ////

</div>

## Exercice 2 – Mélange faro

*Cet exercice porte sur la programmation Python, la programmation orientée objet, les tests et la structure de données pile.*

Le *mélange faro* consiste à partager un jeu de cartes en deux moitiés et intercaler les cartes de ces deux moitiés.

**Pour tout l’exercice on notera `n` le nombre de cartes et on considérera qu’il est pair.**

Pour modéliser le jeu de cartes, on décide d’utiliser une pile qui sera une instance de la classe `Pile` dont on donne ici l’interface.

* Le constructeur `Pile` ne prend pas de paramètres et renvoie une pile vide.
  `jeu = Pile() # crée une pile vide référencée par jeu`
* La méthode `empile` prend en paramètre une valeur et l’empile sur la pile.
  `jeu.empile(1) # empile la valeur 1 sur la pile jeu`
* La méthode `depile` ne prend pas de paramètres et retire le dernier élément empilé d’une pile non vide et renvoie sa valeur.
  `print(jeu.depile()) # dépile 1 et affiche cette valeur`
* La méthode `est_vide` ne prend pas de paramètres et renvoie un booléen indiquant si la pile est vide.
  `print(jeu.est_vide()) # affiche True puisque la pile est vide`

Le jeu de cartes est alors modélisé par une pile appelée `jeu` de sommet 1, puis 2 en dessous, *et cætera* jusqu’au bas de la pile qui contient $n$, comme illustré sur la figure ci-dessous.

![](assets/24-NSIJ2ME3-2.1.svg){ .center-img }
/// caption
Figure 1. Pile représentant un jeu de cartes
///

Le mélange faro est réalisé ainsi&nbsp;:

* **Étape 1**&nbsp;: on dépile la moitié de `jeu` et chaque élément dépilé est empilé dans une deuxième pile appelée `moitie1`&nbsp;;
* **Étape 2**&nbsp;: on dépile le reste de `jeu` et chaque élément dépilé est empilé dans une troisième pile appelée `moitie2`&nbsp;;
* **Étape 3**&nbsp;: on empile alternativement dans `jeu` et dans cet ordre un élément de `moitie1` puis un élément de `moitie2` jusqu’à vider ces 2 piles.

Dans l’exemple suivant les contenus initiaux de `jeu`, `moitie1` et `moitie2` sont représentés ci-dessous&nbsp;:

![](assets/24-NSIJ2ME3-2.2.svg){ .center-img }
/// caption
Figure 2. Contenus initiaux des 3 piles
///

<div class="sl-steps" markdown>

1. Représenter sur votre copie les contenus de ces trois piles à la fin de chaque étape du mélange faro.

    //// html | div.reponse
    En dépilant puis en empilant, l’ordre des cartes est inversé dans chaque moitié.

    ![](assets/24-NSIJ2ME3-2.1C-1.svg){ .center-img }

    ![](assets/24-NSIJ2ME3-2.1C-2.svg){ .center-img }

    À l’étape 3, on empile successivement 3, 6, 2, 5, 1, 4&nbsp;:

    ![](assets/24-NSIJ2ME3-2.1C-3.svg){ .center-img }
    ////

</div>

Voici le code de la fonction `produire_jeu` qui prend en paramètre un entier `n` supposé pair et qui renvoie une instance de la classe `Pile` qui représente le jeu de cartes.

```python linenums="1"
def produire_jeu(n):
    resultat = Pile()
    for i in range(...):
        resultat.empile(...)
    return resultat
```

<div class="sl-steps" start="2" markdown>

1. Recopier et compléter sur votre copie le code de la fonction `produire_jeu`.

    //// html | div.reponse
    La carte `n` doit être empilée en premier (au fond) et la carte 1 en dernier (au sommet)&nbsp;:

    ```python linenums="1" hl_lines="3 4"
    def produire_jeu(n):
        resultat = Pile()
        for i in range(n, 0, -1):
            resultat.empile(i)
        return resultat
    ```

    (ou `for i in range(n):` avec `resultat.empile(n - i)`).
    ////

</div>

Ci-après figure le code de la fonction `scinder_jeu` qui prend en paramètres une instance de taille paire de la classe `Pile` qui est le jeu que l’on veut partager en 2 moitiés, un entier `n` qui est la taille de la pile et qui renvoie deux piles qui sont les deux moitiés du jeu.

```python linenums="1"
def scinder_jeu(p, n):
    m1 = Pile()
    m2 = Pile
    for i in range(n):
        m1.empile(p.depile())
    for i in range(n):
        m2.empile(p.depile())
    return m1, m2
```

<div class="sl-steps" start="3" markdown>

1. Ce code comporte des erreurs. Indiquer les numéros de lignes à rectifier ainsi que les rectifications à apporter.

    //// html | div.reponse
    * Ligne 3&nbsp;: il manque les parenthèses pour appeler le constructeur&nbsp;: `m2 = Pile()`.
    * Lignes 4 et 6&nbsp;: chaque moitié ne contient que `n // 2` cartes&nbsp;: `for i in range(n // 2):`. Avec `range(n)`, la première boucle viderait tout le jeu, et la seconde tenterait de dépiler une pile vide.
    ////

1. Écrire une fonction `recombiner` qui prend en paramètres deux instances `m1` et `m2` de la classe `Pile` qui sont respectivement la première et la deuxième moitié d’un jeu de cartes et qui renvoie une instance de la classe `Pile` qui est le jeu obtenu en y empilant alternativement et dans cet ordre les éléments de `m1` et de `m2`.

    //// html | div.reponse
    Les deux moitiés ont la même taille&nbsp;: il suffit de tester si `m1` est vide.

    ```python
    def recombiner(m1, m2):
        jeu = Pile()
        while not m1.est_vide():
            jeu.empile(m1.depile())
            jeu.empile(m2.depile())
        return jeu
    ```
    ////

1. Écrire une fonction `faro` qui prend en paramètres une instance de la classe `Pile` qui est le jeu que l’on veut mélanger, un entier `n` qui est la taille de la pile et qui renvoie une instance de la classe `Pile` qui contient le jeu obtenu en appliquant le mélange faro.

    //// html | div.reponse
    ```python
    def faro(p, n):
        m1, m2 = scinder_jeu(p, n)
        return recombiner(m1, m2)
    ```
    ////

</div>

Une propriété mathématique assure qu’étant donné un jeu de `n` cartes (`n` pair), en répétant suffisamment de fois le mélange faro, on finira par remettre le jeu dans l’ordre initial. On aimerait trouver, pour un entier `n` donné, ce nombre minimal de répétitions nécessaires. Pour cela, on considère une fonction `identiques` qui prend en arguments deux instances de la classe `Pile` et qui renvoie un booléen indiquant si ces deux piles ont les mêmes éléments, en même nombre et dans le même ordre.

La fonction `identiques` ne modifie pas les piles données en entrée.

Pour s’assurer que la fonction `identiques` fonctionne correctement, on a commencé à produire un jeu de tests&nbsp;:

```python linenums="1"
p1 = Pile()
p1.empile(1)
p2 = Pile()
assert not identiques(p1, p2)
```

<div class="sl-steps" start="6" markdown>

1. Compléter ce jeu de tests pour s’assurer que l’on couvre les cas suivants&nbsp;: les piles sont différentes, mais de même taille&nbsp;; les piles sont identiques.

    //// html | div.reponse
    ```python linenums="5"
    # piles différentes mais de même taille
    p3 = Pile()
    p3.empile(2)
    assert not identiques(p1, p3)
    # mêmes éléments dans un ordre différent
    p4 = Pile()
    p4.empile(1)
    p4.empile(2)
    p5 = Pile()
    p5.empile(2)
    p5.empile(1)
    assert not identiques(p4, p5)
    # piles identiques
    p6 = Pile()
    p6.empile(1)
    assert identiques(p1, p6)
    assert identiques(Pile(), Pile())
    ```
    ////

1. Écrire une fonction `ordre_faro` qui prend en paramètres un entier `n` pair et qui renvoie le plus petit nombre de répétitions du mélange faro pour qu’un jeu de `n` cartes soit remis dans son ordre initial.

    //// html | div.reponse
    On mélange une première fois, puis on recommence tant que le jeu obtenu diffère du jeu initial&nbsp;:

    ```python
    def ordre_faro(n):
        initial = produire_jeu(n)
        jeu = faro(produire_jeu(n), n)
        nb = 1
        while not identiques(jeu, initial):
            jeu = faro(jeu, n)
            nb = nb + 1
        return nb
    ```

    `faro` vide la pile qu’on lui donne, mais `identiques` ne modifie pas ses arguments&nbsp;: `initial` reste intact. Par exemple, `ordre_faro(6)` renvoie 3 et `ordre_faro(52)` renvoie 52.
    ////

</div>

## Exercice 3 – Éditeur de magazines LUDOJUV

*Cet exercice porte sur les réseaux, les protocoles réseau, les bases de données relationnelles et les requêtes SQL.*

Cet exercice est composé de 3 parties indépendantes.

La société LUDOJUV est spécialisée dans la production et la distribution de magazines ludiques et pédagogiques destinés aux enfants.

L’entreprise étant répartie sur plusieurs bâtiments, son réseau peut être schématisé de la manière suivante&nbsp;:

![](assets/24-NSIJ2ME3-3.1.svg){ .center-img }
/// caption
Figure 1. réseau informatique LUDOJUV
///

### Partie A&nbsp;: Configuration réseau dans la DMZ

En informatique, on appelle DMZ (DeMilitarized Zone) un sous-réseau tampon entre un réseau sécurisé (le réseau local) et un réseau non sécurisé (Internet). La DMZ héberge les serveurs qui ont besoin d’accéder à Internet et d’être joignables depuis Internet et filtre l’accès au réseau local protégé.

La DMZ de l’entreprise est délimitée par les routeurs `Routeur_internet` et `Routeur_intranet`.

Dans cette partie du réseau, l’adressage des machines est construit sur l’adresse de réseau IPv4 `172.16.0.0` et le masque `255.255.255.0`.

<div class="sl-steps" markdown>

1. Indiquer combien d’octets composent une adresse IPv4.

    //// html | div.reponse
    Une adresse IPv4 est composée de **4 octets** (32 bits).
    ////

</div>

On attribue les adresses IP suivantes aux routeurs.

* `Router_internet`&nbsp;: dernière adresse IP du réseau&nbsp;: `172.16.0.254`
* `Routeur_intranet`&nbsp;: avant dernière adresse IP du réseau&nbsp;: `172.16.0.253`

<div class="sl-steps" start="2" markdown>

1. Donner les adresses IP des serveurs de la DMZ en respectant les consignes suivantes.

    * `Serveur_web`&nbsp;: première adresse IP du réseau
    * `Serveur_BDD`&nbsp;: deuxième adresse IP du réseau

    //// html | div.reponse
    `172.16.0.0` est l’adresse du réseau, qui ne peut pas être attribuée&nbsp;:

    * `Serveur_web`&nbsp;: `172.16.0.1`&nbsp;;
    * `Serveur_BDD`&nbsp;: `172.16.0.2`.
    ////

</div>

La configuration du poste `PC_A1` est la suivante&nbsp;:

* Adresse IP&nbsp;: `192.168.1.1`
* Masque de sous réseau&nbsp;: `255.255.255.0`
* Passerelle par défaut&nbsp;: `192.168.0.254`

Ce poste ne parvient pas à accéder à l’internet, ni même aux serveurs ou imprimantes de l’entreprise.

L’administrateur du réseau effectue les commandes suivantes&nbsp;:

* `ping 192.168.1.2`&nbsp;: la commande réussit
* `ping 192.168.0.254`&nbsp;: la commande échoue

<div class="sl-steps" start="3" markdown>

1. Indiquer ce que permet de tester la commande `ping`.

    //// html | div.reponse
    `ping` teste l’accessibilité d’une machine à travers le réseau. Elle lui envoie des paquets ICMP de demande d’écho et attend ses réponses, en mesurant au passage le temps d’aller-retour.
    ////

1. Donner la nature du problème et proposer une solution pour y remédier.

    //// html | div.reponse
    PC_A1 communique bien avec les machines de son réseau local `192.168.1.0/24` (le ping vers PC_A2 réussit). En revanche, la passerelle configurée, `192.168.0.254`, n’appartient pas à ce réseau&nbsp;: c’est l’interface du routeur A située du côté de `Routeur_intranet`. Le poste ne peut donc pas la joindre directement, et tout ce qui sort du réseau local est perdu.

    Il faut configurer comme passerelle par défaut l’interface du routeur A située dans le réseau du bâtiment A&nbsp;: **`192.168.1.254`**.
    ////

</div>

### Partie B&nbsp;: Routage

Dans l’état actuel du réseau, le routage est configuré manuellement et les tables de routage des routeurs sont les suivantes&nbsp;:

<div class="center-table" markdown>

| Destination | Prochain saut |
|:-----------:|:-------------:|
| 172.16.0.0  | -             |
| 192.168.0.0 | -             |
| 192.168.1.0 | 192.168.0.254 |
| 192.168.2.0 | 192.168.0.254 |
| 192.168.3.0 | 192.168.0.254 |
| 10.0.0.0    | 192.168.0.254 |
| 10.0.1.0    | -             |
| 10.0.2.0    | 192.168.0.254 |
| 10.0.3.0    | 192.168.0.254 |
| 10.0.4.0    | 192.168.0.254 |
| 10.0.5.0    | 192.168.0.254 |
| 0.0.0.0     | 172.16.0.254  |

</div>
/// caption
Routeur_intranet
///

<div class="center-table" markdown>

| Destination | Prochain saut |
|:-----------:|:-------------:|
| 172.16.0.0  | 192.168.0.253 |
| 192.168.0.0 | -             |
| 192.168.1.0 | -             |
| 192.168.2.0 | 10.0.0.2      |
| 192.168.3.0 | 10.0.0.2      |
| 10.0.0.0    | -             |
| 10.0.1.0    | 10.0.0.2      |
| 10.0.2.0    | 10.0.0.2      |
| 10.0.3.0    | 10.0.0.2      |
| 10.0.4.0    | 10.0.0.2      |
| 10.0.5.0    | 10.0.0.2      |
| 0.0.0.0     | 192.168.0.253 |

</div>
/// caption
Routeur A
///

<div class="center-table" markdown>

| Destination | Prochain saut |
|:-----------:|:-------------:|
| 172.16.0.0  | 10.0.0.1      |
| 192.168.0.0 | 10.0.0.1      |
| 192.168.1.0 | 10.0.0.1      |
| 192.168.2.0 | 10.0.2.1      |
| 192.168.3.0 | 10.0.2.1      |
| 10.0.0.0    | -             |
| 10.0.1.0    | -             |
| 10.0.2.0    | -             |
| 10.0.3.0    | 10.0.2.1      |
| 10.0.4.0    | 10.0.2.1      |
| 10.0.5.0    | 10.0.2.1      |
| 0.0.0.0     | 10.0.1.1      |

</div>
/// caption
Routeur B
///

<div class="center-table" markdown>

| Destination | Prochain saut |
|:-----------:|:-------------:|
| 172.16.0.0  | 10.0.2.2      |
| 192.168.0.0 | 10.0.2.2      |
| 192.168.1.0 | 10.0.2.2      |
| 192.168.2.0 | 10.0.3.2      |
| 192.168.3.0 | 10.0.4.2      |
| 10.0.0.0    | 10.0.2.2      |
| 10.0.1.0    | 10.0.2.2      |
| 10.0.2.0    | -             |
| 10.0.3.0    | -             |
| 10.0.4.0    | -             |
| 10.0.5.0    | 10.0.4.2      |
| 0.0.0.0     | 10.0.2.2      |

</div>
/// caption
Routeur C
///

<div class="center-table" markdown>

| Destination | Prochain saut |
|:-----------:|:-------------:|
| 172.16.0.0  | 10.0.3.1      |
| 192.168.0.0 | 10.0.3.1      |
| 192.168.1.0 | 10.0.3.1      |
| 192.168.2.0 | -             |
| 192.168.3.0 | 10.0.5.1      |
| 10.0.0.0    | 10.0.3.1      |
| 10.0.1.0    | 10.0.3.1      |
| 10.0.2.0    | 10.0.3.1      |
| 10.0.3.0    | -             |
| 10.0.4.0    | 10.0.3.1      |
| 10.0.5.0    | -             |
| 0.0.0.0     | 10.0.3.1      |

</div>
/// caption
Routeur D
///

<div class="center-table" markdown>

| Destination | Prochain saut |
|:-----------:|:-------------:|
| 172.16.0.0  | 10.0.4.1      |
| 192.168.0.0 | 10.0.4.1      |
| 192.168.1.0 | 10.0.4.1      |
| 192.168.2.0 | 10.0.5.2      |
| 192.168.3.0 | -             |
| 10.0.0.0    | 10.0.4.1      |
| 10.0.1.0    | 10.0.4.1      |
| 10.0.2.0    | 10.0.4.1      |
| 10.0.3.0    | 10.0.4.1      |
| 10.0.4.0    | -             |
| 10.0.5.0    | -             |
| 0.0.0.0     | 10.0.4.1      |

</div>
/// caption
Routeur E
///

<div class="sl-steps" start="5" markdown>

1. `PC_A1` veut accéder à `Serveur_impression`.

    Donner le chemin suivi par les paquets sous la forme `élément1 -> élément2 -> …`

    //// html | div.reponse
    `Serveur_impression` (`192.168.2.1`) est dans le réseau `192.168.2.0`. On suit les tables de routage&nbsp;: A envoie vers `10.0.0.2` (B), B vers `10.0.2.1` (C), C vers `10.0.3.2` (D), et D est directement relié à ce réseau.

    `PC_A1 -> A -> B -> C -> D -> Serveur_impression` (en passant par les switchs des réseaux locaux).
    ////

1. Le lien entre les routeurs C et D est coupé.

    Donner le chemin suivi par les paquets lorsque `PC_A1` veut accéder à `Serveur_impression` et indiquer s’ils arrivent à destination.

    //// html | div.reponse
    Les tables sont statiques, donc ne changent pas&nbsp;: `PC_A1 -> A -> B -> C`. C continue d’envoyer les paquets vers `10.0.3.2` (D) par le lien coupé&nbsp;: ils sont perdus et **n’arrivent pas** à destination, alors qu’un autre chemin (par E) existe.
    ////

</div>

Pour remédier à ce genre de problèmes, l’administrateur décide d’utiliser le protocole RIP qui est un protocole de routage automatique dont la métrique est constituée du nombre minimum de routeurs traversés.

**Tous les routeurs sont de nouveau opérationnels.**

<div class="sl-steps" start="7" markdown>

1. Compléter la table de routage du routeur C si les routeurs sont configurés pour utiliser le protocole RIP et lorsque toutes les tables de routage sont stables.

    /// html | div.center-table
    | Destination | Prochain saut | Métrique |
    |:-----------:|:-------------:|:--------:|
    | 172.16.0.0  | 10.0.2.2      | 2        |
    | 192.168.0.0 | 10.0.2.2      | 2        |
    | 192.168.1.0 |               |          |
    | 192.168.2.0 |               |          |
    | 192.168.3.0 |               |          |
    | 10.0.0.0    | 10.0.2.2      | 1        |
    | 10.0.1.0    |               |          |
    | 10.0.2.0    | -             | -        |
    | 10.0.3.0    | -             | -        |
    | 10.0.4.0    | -             | -        |
    | 10.0.5.0    |               |          |
    | 0.0.0.0     | 10.0.2.2      | 2        |
    ///
    /// caption
    Routeur C
    ///

    //// html | div.reponse
    D’après les lignes données, la métrique compte les routeurs traversés jusqu’au routeur directement relié au réseau de destination (1 pour un réseau relié à un voisin direct).

    /// html | div.center-table
    | Destination | Prochain saut | Métrique |
    |:-----------:|:-------------:|:--------:|
    | 172.16.0.0  | 10.0.2.2      | 2        |
    | 192.168.0.0 | 10.0.2.2      | 2        |
    | 192.168.1.0 | 10.0.2.2      | 2        |
    | 192.168.2.0 | 10.0.3.2      | 1        |
    | 192.168.3.0 | 10.0.4.2      | 1        |
    | 10.0.0.0    | 10.0.2.2      | 1        |
    | 10.0.1.0    | 10.0.2.2      | 1        |
    | 10.0.2.0    | -             | -        |
    | 10.0.3.0    | -             | -        |
    | 10.0.4.0    | -             | -        |
    | 10.0.5.0    | 10.0.3.2 (ou 10.0.4.2) | 1 |
    | 0.0.0.0     | 10.0.2.2      | 2        |
    ///

    Le réseau `192.168.1.0` est atteint par B puis A (métrique 2). `192.168.2.0` et `192.168.3.0` sont reliés respectivement à D et à E, voisins directs de C.
    ////

1. Donner le chemin suivi par les paquets lorsque `PC_A1` veut accéder à `Serveur_impression` en appliquant le protocole RIP.

    //// html | div.reponse
    C’est le chemin qui traverse le moins de routeurs&nbsp;: `PC_A1 -> A -> B -> C -> D -> Serveur_impression`.
    ////

1. Expliquer pourquoi ce chemin n’est pas le meilleur choix possible.

    //// html | div.reponse
    RIP ne tient compte que du nombre de routeurs, pas du débit des liaisons. Or ce chemin emprunte la liaison A–B à 100 Mb/s et surtout la liaison C–D à seulement 10 Mb/s. Le chemin `A -> Routeur_intranet -> B -> C -> E -> D` traverse plus de routeurs, mais toutes ses liaisons ont un débit d’au moins 1 Gb/s&nbsp;: il serait bien plus rapide. Un protocole comme OSPF, dont le coût dépend de la bande passante, le choisirait.
    ////

1. Le lien entre les routeurs C et D est coupé.

    Indiquer quelle sera la modification apportée à la table de routage du routeur C et donner le nouveau chemin suivi par les paquets lorsque `PC_A1` veut accéder à `Serveur_impression`.

    //// html | div.reponse
    Le réseau `10.0.3.0` disparaît de la table de C (il n’est plus joignable directement). Surtout, la route vers `192.168.2.0` passe désormais par E&nbsp;: prochain saut `10.0.4.2`, métrique 2. La route vers `10.0.5.0` passe aussi par `10.0.4.2`.

    Nouveau chemin&nbsp;: `PC_A1 -> A -> B -> C -> E -> D -> Serveur_impression`.
    ////

</div>

### Partie C&nbsp;: Exploitation de la base de données

Une base de données relationnelle est utilisée pour suivre la création et l’impression des magazines produits par LUDOJUV. Sa description est la suivante&nbsp;:

* parution(**num_parution**, titre_parution, redacteur, date_parution)
* page(**id_page**, numero, mise_en_forme, #num_parution)
* texte(**num_texte**, titre_texte, descriptif, nombre_lignes)
* image(**num_image**, titre_image, descriptif, largeur, hauteur, poids)
* comporte_texte(**#num_texte**, **#id_page**)
* comporte_image(**#num_image**, **#id_page**)

Remarques&nbsp;:

* l’attribut ou l’association d’attributs en gras est une clé primaire de la relation&nbsp;;
* les attributs précédés du symbole dièse (#) sont des clés étrangères&nbsp;;
* l’attribut `mise_en_forme` dans `page` désigne la police du texte et sa taille&nbsp;;
* l’attribut `nombre_lignes` dans `texte` désigne le nombre de lignes dans un texte&nbsp;;
* l’attribut `poids` dans `image` est un nombre entier qui désigne la taille de l’image sur le disque dur, exprimée en kilooctets&nbsp;;
* on rappelle que rajouter une clause `ORDER BY expression` à une requête permet de renvoyer ses résultats dans l’ordre croissant de la valeur `expression`&nbsp;;
* il est possible de tester si le motif `MOTIF` apparaît dans une chaîne à l’aide de l’opérateur `LIKE`. Ainsi `attribut LIKE "%NSI%"` teste si les valeurs de `attribut` contiennent le motif `NSI`.

<div class="sl-steps" start="11" markdown>

1. Écrire une requête SQL permettant d’obtenir la liste de tous les titres parus.

    //// html | div.reponse
    ```sql
    SELECT titre_parution FROM parution;
    ```

    (avec `SELECT DISTINCT` pour n’afficher chaque titre qu’une fois).
    ////

1. Indiquer quelles informations sont renvoyées par la requête suivante&nbsp;:

    ```sql
    SELECT num_parution, numero FROM page WHERE mise_en_forme = 'Arial,12' ORDER BY num_parution;
    ```

    //// html | div.reponse
    Pour chaque page mise en forme en police Arial de taille 12, la requête renvoie le numéro de la parution à laquelle elle appartient et le numéro de la page. Les résultats sont triés par numéro de parution croissant.
    ////

1. Écrire une requête SQL permettant d’obtenir la liste (avec numéro, titre et poids) des images dont le poids est supérieur à 1000 kilooctets.

    //// html | div.reponse
    ```sql
    SELECT num_image, titre_image, poids
    FROM image
    WHERE poids > 1000;
    ```
    ////

1. Indiquer quelles informations sont renvoyées par la requête suivante&nbsp;:

    ```sql
    SELECT num_parution
    FROM parution
    JOIN page ON parution.num_parution=page.num_parution
    JOIN comporte_image ON comporte_image.id_page=page.id_page
    JOIN image ON image.num_image=comporte_image.num_image
    WHERE titre_image LIKE '%Appolo%';
    ```

    //// html | div.reponse
    La requête renvoie les numéros des parutions contenant au moins une image dont le titre contient «&nbsp;Appolo&nbsp;». Un même numéro apparaît autant de fois qu’il y a d’images correspondantes, sauf si l’on ajoute `DISTINCT`.

    Remarque&nbsp;: `num_parution` existe dans les tables `parution` et `page`&nbsp;; la plupart des SGBD refusent ce nom ambigu et il faudrait écrire `SELECT parution.num_parution`.
    ////

1. Indiquer quel sera l’effet de la requête suivante&nbsp;:

    ```sql
    INSERT INTO image
    VALUES (2923, 'Volcans du massif central', '', 400, 400, 1430);
    ```

    //// html | div.reponse
    Elle ajoute à la table `image` une nouvelle image&nbsp;: numéro 2923, titre «&nbsp;Volcans du massif central&nbsp;», descriptif vide, 400 × 400, poids 1430 ko. Si le numéro 2923 est déjà utilisé, la requête est refusée (violation de la clé primaire).
    ////

1. Écrire une requête SQL permettant d’ajouter les informations sur le texte suivant&nbsp;:

    * numéro de texte&nbsp;: 2754
    * titre&nbsp;: “Vulcania”
    * descriptif&nbsp;: “Parc d’attraction”
    * nombre de lignes&nbsp;: 250

    //// html | div.reponse
    L’apostrophe dans une chaîne SQL se double&nbsp;:

    ```sql
    INSERT INTO texte
    VALUES (2754, 'Vulcania', 'Parc d''attraction', 250);
    ```
    ////

1. Indiquer quel sera l’effet de la requête suivante si la relation `comporte_texte` ne contient aucune référence au texte concerné&nbsp;:

    ```sql
    DELETE FROM texte WHERE num_texte = 2034;
    ```

    //// html | div.reponse
    Le texte numéro 2034 est supprimé de la table `texte`. Comme aucune ligne de `comporte_texte` ne le référence, la contrainte de clé étrangère n’est pas violée et la suppression s’effectue sans erreur. S’il n’existe pas de texte 2034, la requête ne fait rien.
    ////

1. Écrire une requête SQL permettant de supprimer les éventuelles références au texte numéro 2034 dans la relation `comporte_texte`.

    //// html | div.reponse
    ```sql
    DELETE FROM comporte_texte WHERE num_texte = 2034;
    ```

    À exécuter **avant** la suppression du texte lui-même, si des références existent.
    ////

</div>
