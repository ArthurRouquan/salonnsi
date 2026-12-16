---
hide:
  - navigation
---

[:lucide-arrow-left: Retour aux sujets](../index.md#sujets-2024){ .retour }

# Sujet zéro 2024 A

/// html | div.pdf-links
[:lucide-file-down: Sujet complet](../pdfs/24-NSI-SUJET0A.pdf){ download="24-NSI-SUJET0A.pdf" }
[:lucide-file-down: Exercice 1](../pdfs/24-NSI-SUJET0A-1.pdf){ download="24-NSI-SUJET0A-1.pdf" }
[:lucide-file-down: Exercice 2](../pdfs/24-NSI-SUJET0A-2.pdf){ download="24-NSI-SUJET0A-2.pdf" }
[:lucide-file-down: Exercice 3](../pdfs/24-NSI-SUJET0A-3.pdf){ download="24-NSI-SUJET0A-3.pdf" }
///


## Exercice 1 – Réseau local et routage

*Cet exercice porte sur l’architecture matérielle, les réseaux, les routeurs et les protocoles de routage.*

On considère un réseau local N1 constitué de trois ordinateurs M1, M2, M3 et dont les adresses IP sont les suivantes&nbsp;:

* M1&nbsp;: 192.168.1.1/24&nbsp;;
* M2&nbsp;: 192.168.1.2/24&nbsp;;
* M3&nbsp;: 192.168.2.3/24.

On rappelle que le «&nbsp;/24&nbsp;» situé à la suite de l’adresse IP de M1 signifie que l’adresse réseau du réseau local N1 est 192.168.1.0.

Depuis l’ordinateur M1, un utilisateur exécute la commande `ping` vers l’ordinateur M3 comme suit&nbsp;:

```console
util@M1 ~ % ping 192.168.2.3
PING 192.168.2.3 (192.168.2.3): 56 data bytes
Hôte inaccessible
```

<div class="sl-steps" markdown>

1. Expliquer le résultat obtenu lors de l’utilisation de la commande `ping` (on part du principe que la connexion physique entre les machines est fonctionnelle).

    //// html | div.reponse
    Avec le masque /24, l’adresse réseau de M3 est 192.168.2.0, alors que celle de M1 est 192.168.1.0&nbsp;: les deux machines ne sont pas sur le même réseau logique. Pour joindre M3, M1 devrait passer par un routeur (passerelle), et il n’y en a pas dans N1. Le paquet ne peut donc pas être acheminé&nbsp;: l’hôte est inaccessible.
    ////

</div>

On ajoute un routeur R1 au réseau N1&nbsp;:

> Un routeur moderne se présente comme un boîtier regroupant carte mère, microprocesseur, ROM, RAM ainsi que les ressources réseaux nécessaires (Wi-Fi, Ethernet…). On peut donc le voir comme un ordinateur minimal dédié, dont le système d’exploitation peut être un Linux allégé. De même, tout ordinateur disposant des interfaces adéquates (au minimum deux, souvent Ethernet) peut faire office de routeur s’il est correctement configuré (certaines distributions Linux minimales spécialisent la machine dans cette fonction).

/// caption
Source&nbsp;: Wikipédia, article «&nbsp;Routeur&nbsp;»
///

<div class="sl-steps" start="2" markdown>

1. Définir l’acronyme RAM.

    //// html | div.reponse
    *Random Access Memory*&nbsp;: mémoire vive, à accès direct, qui stocke temporairement les programmes en cours d’exécution et leurs données (son contenu est perdu à l’extinction).
    ////

1. Expliquer le terme Linux.

    //// html | div.reponse
    Linux est un système d’exploitation libre et open source, de type Unix (à proprement parler, Linux est le noyau, utilisé dans de nombreuses distributions&nbsp;: Debian, Ubuntu, Fedora…).
    ////

1. Expliquer pourquoi il est nécessaire d’avoir «&nbsp;au minimum deux&nbsp;» interfaces réseau dans un routeur.

    //// html | div.reponse
    Un routeur sert à relier des réseaux différents et à faire passer les paquets de l’un à l’autre. Il possède une interface (avec une adresse IP) dans chacun des réseaux qu’il relie&nbsp;: il en faut au moins deux pour interconnecter au moins deux réseaux.
    ////

</div>

Le réseau N1 est maintenant relié à d’autres réseaux locaux (N2, N3, N4) par l’intermédiaire d’une série de routeurs (R1, R2, R3, R4, R5, R6)&nbsp;:

![](assets/24-NSI-SUJET0A-1.1.svg){ .center-img }
/// caption
Figure 1. Schéma du réseau
///

<div class="sl-steps" start="5" markdown>

1. Attribuer une adresse IP valide à l’interface eth0 du routeur R1 sachant que l’adresse réseau du réseau N1 est 192.168.1.0.

    //// html | div.reponse
    Par exemple **192.168.1.254**&nbsp;: elle appartient au réseau 192.168.1.0/24, n’est ni l’adresse du réseau (192.168.1.0) ni celle de diffusion (192.168.1.255), et n’est pas déjà utilisée par M1 ou M2.
    ////

</div>

Dans un premier temps, on utilise le protocole de routage RIP (*Routing Information Protocol*). On rappelle que dans ce protocole, la métrique de la table de routage correspond au nombre de routeurs à traverser pour atteindre la destination.

La table de routage du routeur R1 est donnée dans le tableau suivant&nbsp;:

<div class="center-table" markdown>

| destination | interface de sortie | métrique |
|:-----------:|:-------------------:|:--------:|
| N1          | eth0                | 0        |
| N2          | eth1                | 2        |
| N2          | eth2                | 4        |
| N3          | eth1                | 3        |
| N3          | eth2                | 3        |
| N4          | eth1                | 1        |
| N4          | eth2                | 3        |

</div>
/// caption
Table de routage du routeur R1
///

<div class="sl-steps" start="6" markdown>

1. Déterminer le chemin parcouru par un paquet de données pour aller d’une machine appartenant au réseau N1 à une machine appartenant au réseau N2.

    //// html | div.reponse
    La meilleure route vers N2 passe par eth1 avec une métrique de 2 (contre 4 par eth2). eth1 relie R1 à R3, puis R3 est relié à R4, qui dessert N2&nbsp;:

    **N1 → R1 → R3 → R4 → N2**.
    ////

</div>

Le routeur R3 tombe en panne. Après quelques minutes, la table de routage de R1 est modifiée afin de tenir compte de cette panne.

<div class="sl-steps" start="7" markdown>

1. Dresser la table de routage du routeur R1 suite à la panne du routeur R3.

    //// html | div.reponse
    Toutes les routes par eth1 passaient par R3&nbsp;: elles disparaissent. Il ne reste que les routes par eth2 (via R2, R6 puis R5).

    /// html | div.center-table
    | destination | interface de sortie | métrique |
    |:-----------:|:-------------------:|:--------:|
    | N1          | eth0                | 0        |
    | N2          | eth2                | 4        |
    | N3          | eth2                | 3        |
    ///

    N4 n’est relié qu’à R3&nbsp;: il n’est plus accessible et n’apparaît plus dans la table.
    ////

</div>

Le routeur R3 est de nouveau fonctionnel. Dans la suite de cet exercice, on utilise le protocole de routage OSPF (*Open Shortest Path First*). On rappelle que dans ce protocole, la métrique de la table de routage correspond à la somme des coûts&nbsp;:

$$
\mathrm{coût} = \frac{10^8}{d}
$$

où $d$ est la bande passante d’une liaison en bit/s.

Le réseau est constitué de 3 types de liaison de communication&nbsp;:

* Fibre avec un débit de 1 Gbit/s&nbsp;;
* Fast-Ethernet avec un débit de 100 Mbit/s&nbsp;;
* Ethernet avec un débit de 10 Mbit/s.

<div class="sl-steps" start="8" markdown>

1. Calculer le coût de chacune de ces liaisons de communication.

    //// html | div.reponse
    * Fibre&nbsp;: 10^8^ / 10^9^ = **0,1**&nbsp;;
    * Fast-Ethernet&nbsp;: 10^8^ / 10^8^ = **1**&nbsp;;
    * Ethernet&nbsp;: 10^8^ / 10^7^ = **10**.
    ////

</div>

La table de routage du routeur R1 est donnée dans le tableau suivant&nbsp;:

<div class="center-table" markdown>

| destination | interface de sortie | métrique |
|:-----------:|:-------------------:|:--------:|
| N1          | eth0                | 0        |
| N2          | eth1                | 10,1     |
| N2          | eth2                | 1,3      |
| N3          | eth1                | 11,3     |
| N3          | eth2                | 0,3      |
| N4          | eth1                | 10       |
| N4          | eth2                | 1,2      |

</div>
/// caption
Table de routage du routeur R1
///

D’autre part, les types des différentes liaisons inter-routeurs sont les suivants&nbsp;:

* R1 - R2&nbsp;: Fibre&nbsp;;
* R1 - R3&nbsp;: Ethernet&nbsp;;
* R2 - R6&nbsp;: INCONNU&nbsp;;
* R3 - R6&nbsp;: Fast-Ethernet&nbsp;;
* R3 - R4&nbsp;: Fibre&nbsp;;
* R4 - R5&nbsp;: Fast-Ethernet&nbsp;;
* R5 - R6&nbsp;: Fibre.

<div class="sl-steps" start="9" markdown>

1. Déduire de la table de routage de R1 et du schéma du réseau le type de la liaison inter-routeur R2 - R6.

    //// html | div.reponse
    Vers N4 par eth2, le chemin est R1 → R2 → R6 → R3, de coût 0,1 + c + 1 = 1,2, où c est le coût de R2 - R6. On obtient c = 0,1&nbsp;: la liaison R2 - R6 est de type **Fibre**.

    Vérification avec N3 par eth2 (R1 → R2 → R6 → R5)&nbsp;: 0,1 + 0,1 + 0,1 = 0,3. ✓
    ////

</div>

Des travaux d’amélioration ont été réalisés sur ce réseau&nbsp;: la liaison inter-routeur R1-R3 est désormais de type Fibre.

<div class="sl-steps" start="10" markdown>

1. Modifier la table de routage de R1 en tenant compte de cette amélioration.

    //// html | div.reponse
    Les routes par eth1 (vers R3) coûtent maintenant 0,1 au lieu de 10 pour le premier saut&nbsp;; les routes par eth2 ne changent pas.

    /// html | div.center-table
    | destination | interface de sortie | métrique |
    |:-----------:|:-------------------:|:--------:|
    | N1          | eth0                | 0        |
    | N2          | eth1                | 0,2      |
    | N2          | eth2                | 1,3      |
    | N3          | eth1                | 1,2      |
    | N3          | eth2                | 0,3      |
    | N4          | eth1                | 0,1      |
    | N4          | eth2                | 1,2      |
    ///

    * N2 par eth1&nbsp;: R1 → R3 → R4, 0,1 + 0,1 = 0,2&nbsp;;
    * N3 par eth1&nbsp;: R1 → R3 → R4 → R5 (ou R1 → R3 → R6 → R5), 0,1 + 1,1 = 1,2&nbsp;;
    * N4 par eth1&nbsp;: R1 → R3, 0,1.

    Remarque&nbsp;: avec les coûts de l’énoncé, la métrique initiale de N3 par eth1 aurait dû être 10 + 1,1 = 11,1 et non 11,3.
    ////

</div>

On ajoute un réseau local N5 et un routeur R7 au réseau étudié ci-dessus. Le routeur R7 possède trois interfaces réseaux eth0, eth1 et eth2. eth0 est directement relié au réseau local N5. eth1 et eth2 sont reliés à d’autres routeurs (ces liaisons inter-routeur sont de type Fibre).

Les deux tableaux suivants présentent un extrait des tables de routage des routeurs R1 et R3&nbsp;:

<div class="center-table" markdown>

| destination | interface de sortie | métrique |
|:-----------:|:-------------------:|:--------:|
| …           | …                   | …        |
| N5          | eth1                | 1,2      |
| N5          | eth2                | 0,2      |

</div>
/// caption
Extrait de la table de routage du routeur R1
///

<div class="center-table" markdown>

| destination | interface de sortie | métrique |
|:-----------:|:-------------------:|:--------:|
| …           | …                   | …        |
| N5          | eth1                | 1,3      |
| N5          | eth2                | 1,1      |
| N5          | eth3                | 0,3      |

</div>
/// caption
Extrait de la table de routage du routeur R3
///

<div class="sl-steps" start="11" markdown>

1. Recopier et compléter le schéma du réseau (figure 1) en ajoutant le routeur R7 et le réseau local N5.

    //// html | div.reponse
    * R1 par eth2&nbsp;: 0,2 = 0,1 (R1 - R2) + 0,1&nbsp;: R7 est directement relié à **R2** par une fibre.
    * R3 par eth2 (vers R6)&nbsp;: 1,1 = 1 (R3 - R6) + 0,1&nbsp;: R7 est directement relié à **R6** par une fibre.

    On vérifie les autres valeurs&nbsp;: R3 par eth3 donne R3 → R1 → R2 → R7, soit 0,3&nbsp;; R3 par eth1 donne R3 → R4 → R5 → R6 → R7, soit 0,1 + 1 + 0,1 + 0,1 = 1,3&nbsp;; R1 par eth1 donne R1 → R3 → R6 → R7, soit 0,1 + 1,1 = 1,2.

    ![](assets/24-NSI-SUJET0A-1.1C.svg){ .center-img }

    (Les noms des nouvelles interfaces de R2 et R6 sont arbitraires.)
    ////

</div>


## Exercice 2 – QCM de l’institut EN

*Cet exercice porte sur les listes, les dictionnaires et la programmation de base en Python.*

Pour son évaluation de fin d’année, l’institut d’Enseignement Néo-moderne (EN) a décidé d’adopter le principe du QCM. Chaque évaluation prend la forme d’une liste de questions numérotées de 0 à 19. Pour chaque question, 5 réponses sont proposées. Les réponses sont numérotées de 1 à 5. Exactement une réponse est correcte par question et chaque candidat coche exactement une réponse par question. Pour chaque évaluation, on dispose de la correction sous forme d’une liste `corr` contenant pour chaque question, la bonne réponse&nbsp;; c’est-à-dire telle que `corr[i]` est la bonne réponse à la question `i`. Par exemple, on présente ci-dessous la correction de l’épreuve 0&nbsp;:

```python
corr0 = [4, 2, 1, 4, 3, 5, 3, 3, 2, 1, 1, 3, 3, 5, 4, 4, 5, 1, 3, 3]
```

Cette liste indique que pour l’épreuve 0, la bonne réponse à la question 0 est 4, et que la bonne réponse à la question 19 est 3.

Avant de mettre une note, on souhaite corriger les copies question par question&nbsp;; c’est-à-dire associer à chaque copie, une liste de booléens de longueur 20, indiquant pour chaque question, si la réponse donnée est la bonne. Le candidat Tom Matt a rendu la copie suivante pour l’épreuve 0&nbsp;:

```python
copTM = [4, 1, 5, 4, 3, 3, 1, 4, 5, 3, 5, 1, 5, 5, 5, 1, 3, 3, 3, 3]
```

La liste de booléens correspondante est alors&nbsp;:

```python
corrTM = [True, False, False, True, True, False, False, False, False, False,
          False, False, False, True, False, False, False, False, True, True]
```

<div class="sl-steps" markdown>

1. Écrire en Python une fonction `corrige` qui prend en paramètre `cop` et `corr`, deux listes d’entiers entre 1 et 5 et qui renvoie la liste des booléens associée à la copie `cop` selon la correction `corr`.
Par exemple, `corrige(copTM, corr0)` renvoie `corrTM`.

    //// html | div.reponse
    ```python linenums="1"
    def corrige(cop, corr):
        res = []
        for i in range(len(corr)):
            res.append(cop[i] == corr[i])
        return res
    ```
    ////

</div>

La note attribuée à une copie est simplement le nombre de bonnes réponses. Si on dispose de la liste de booléens associée à une copie selon la correction, il suffit donc de compter le nombre de `True` dans la liste. Tom Matt obtient ainsi 6/20 à l’épreuve 0. On remarque que la construction de cette liste de booléens n’est pas nécessaire pour calculer la note d’une copie.

<div class="sl-steps" start="2" markdown>

1. Écrire en Python une fonction `note` qui prend en paramètre `cop` et `corr`, deux listes d’entiers entre 1 et 5 et qui renvoie la note attribuée à la copie `cop` selon la correction `corr`, sans construire de liste auxiliaire.
Par exemple, `note(copTM, corr0)` renvoie `6`.

    //// html | div.reponse
    ```python linenums="1"
    def note(cop, corr):
        n = 0
        for i in range(len(corr)):
            if cop[i] == corr[i]:
                n = n + 1
        return n
    ```
    ////

</div>

L’institut EN souhaite automatiser totalement la correction de ses copies. Pour cela, il a besoin d’une fonction pour corriger des paquets de plusieurs copies. Un paquet de copies est donné sous la forme d’un dictionnaire dont les clés sont les noms des candidats et les valeurs sont les listes représentant les copies de ces candidats. On peut considérer un paquet `p1` de copies où l’on retrouve la copie de Tom Matt&nbsp;:

```python
p1 = {('Tom', 'Matt'): [4, 1, 5, 4, 3, 3, 1, 4, 5, 3, 5, 1, 5, 5, 5, 1, 3, 3, 3, 3],
      ('Lambert', 'Ginne'): [2, 4, 2, 2, 1, 2, 4, 2, 2, 5, 1, 2, 5, 5, 3, 1, 1, 1, 4, 4],
      ('Carl', 'Roth'): [5, 4, 4, 2, 1, 4, 5, 1, 5, 2, 2, 3, 2, 3, 3, 5, 2, 2, 3, 4],
      ('Kurt', 'Jett'): [2, 5, 5, 3, 4, 1, 5, 3, 2, 3, 1, 3, 4, 1, 3, 1, 3, 2, 4, 4],
      ('Ayet', 'Finzerb'): [4, 3, 5, 3, 2, 1, 2, 1, 2, 4, 5, 5, 1, 4, 1, 5, 4, 2, 3, 4]}
```

<div class="sl-steps" start="3" markdown>

1. Écrire en Python une fonction `notes_paquet` qui prend en paramètre un paquet de copies `p` et une correction `corr` et qui renvoie un dictionnaire dont les clés sont les noms des candidats du paquet `p` et les valeurs sont leurs notes selon la correction `corr`.
Par exemple, `notes_paquet(p1, corr0)` renvoie `{('Tom', 'Matt'): 6, ('Lambert', 'Ginne'): 4, ('Carl', 'Roth'): 2, ('Kurt', 'Jett'): 4, ('Ayet', 'Finzerb'): 3}`.
La fonction `notes_paquet` peut faire appel à la fonction `note` demandée en question 2, même si cette fonction n’a pas été écrite.

    //// html | div.reponse
    ```python linenums="1"
    def notes_paquet(p, corr):
        notes = {}
        for nom in p:
            notes[nom] = note(p[nom], corr)
        return notes
    ```
    ////

</div>

Pour éviter les problèmes d’identification des candidats qui porteraient les mêmes noms et prénoms, un employé de l’institut EN propose de prendre en compte les prénoms secondaires des candidats dans les clés des dictionnaires manipulés.

<div class="sl-steps" start="4" markdown>

1. Expliquer si on peut utiliser des listes de noms plutôt qu’un couple comme clés du dictionnaire.

    //// html | div.reponse
    **Non.** Les clés d’un dictionnaire Python doivent être non mutables (hachables). Une liste est mutable&nbsp;: l’utiliser comme clé provoque une erreur `TypeError: unhashable type: 'list'`. On peut en revanche utiliser des **tuples** de longueur quelconque, par exemple `('Tom', 'Pierre', 'Matt')`.
    ////

1. Proposer une autre solution pour éviter les problèmes d’identification des candidats portant les mêmes prénoms et noms. Cette proposition devra prendre en compte la sensibilité des données et être argumentée succinctement.

    //// html | div.reponse
    On attribue à chaque candidat un **identifiant unique** (un numéro de candidat ou d’anonymat), utilisé comme clé à la place du nom. La correspondance entre numéros et identités est conservée à part, dans un fichier protégé et accessible aux seules personnes autorisées.

    Cette solution garantit l’unicité des clés. Elle limite aussi la circulation de données personnelles (principe de minimisation du RGPD) et permet une correction anonyme, donc plus équitable. Au contraire, ajouter les seconds prénoms ou la date de naissance dans les clés multiplierait les données personnelles manipulées.
    ////

</div>

Un ingénieur de l’institut EN a démissionné en laissant une fonction Python énigmatique sur son poste. Le directeur est convaincu qu’elle sera très utile, mais encore faut-il comprendre à quoi elle sert.

Voici la fonction en question&nbsp;:

```python linenums="1"
def enigme(notes) :
    a = None
    b = None
    c = None
    d = {}
    for nom in notes :
        tmp = c
        if a == None or notes[nom] > a[1] :
           c = b
           b = a
           a = (nom, notes[nom])
        elif b == None or notes[nom] > b[1] :
           c = b
           b = (nom, notes[nom])
        elif c == None or notes[nom] > c[1] :
           c = (nom, notes[nom])
        else :
            d[nom] = notes[nom]
        if tmp != c and tmp != None :
            d[tmp[0]] = tmp[1]
    return (a, b, c, d)
```

<div class="sl-steps" start="6" markdown>

1. Calculer ce que renvoie la fonction `enigme` pour le dictionnaire `{('Tom', 'Matt'): 6, ('Lambert', 'Ginne'): 4, ('Carl', 'Roth'): 2, ('Kurt', 'Jett'): 4, ('Ayet', 'Finzerb'): 3}`.

    //// html | div.reponse
    * Tom (6)&nbsp;: `a = (Tom, 6)`&nbsp;;
    * Lambert (4)&nbsp;: `b = (Lambert, 4)`&nbsp;;
    * Carl (2)&nbsp;: `c = (Carl, 2)`&nbsp;;
    * Kurt (4)&nbsp;: 4 n’est pas > 6 ni > 4, mais 4 > 2&nbsp;: `c = (Kurt, 4)`, et l’ancien `c` (Carl) passe dans `d`&nbsp;;
    * Ayet (3)&nbsp;: 3 n’est pas > 4&nbsp;: il va dans `d`.

    ```python
    ((('Tom', 'Matt'), 6), (('Lambert', 'Ginne'), 4), (('Kurt', 'Jett'), 4),
     {('Carl', 'Roth'): 2, ('Ayet', 'Finzerb'): 3})
    ```
    ////

1. En déduire ce que calcule la fonction `enigme` lorsqu’on l’applique à un dictionnaire dont les clés sont les noms des candidats et les valeurs sont leurs notes.

    //// html | div.reponse
    Elle renvoie le **podium**&nbsp;: les trois meilleurs candidats `a`, `b` et `c` avec leur note (dans l’ordre décroissant des notes, le premier arrivé l’emportant en cas d’égalité), ainsi qu’un dictionnaire `d` contenant tous les autres candidats et leurs notes.
    ////

1. Expliquer ce que la fonction `enigme` renvoie s’il y a strictement moins de 3 entrées dans le dictionnaire passé en paramètre.

    //// html | div.reponse
    Les places du podium qui n’ont pas pu être remplies restent à `None`, et `d` est vide. Par exemple, avec une seule entrée, on obtient `((nom, note), None, None, {})`, et avec un dictionnaire vide `(None, None, None, {})`.
    ////

1. Écrire en Python une fonction `classement` prenant en paramètre un dictionnaire dont les clés sont les noms des candidats et les valeurs sont leurs notes et qui, en utilisant la fonction `enigme`, renvoie la liste des couples `((prénom, nom), note)` des candidats classés par notes décroissantes.
Par exemple, `classement({('Tom', 'Matt'): 6, ('Lambert', 'Ginne'): 4, ('Carl', 'Roth'): 2, ('Kurt', 'Jett'): 4, ('Ayet', 'Finzerb'): 3})` renvoie `[(('Tom', 'Matt'), 6), (('Lambert', 'Ginne'), 4), (('Kurt', 'Jett'), 4), (('Ayet', 'Finzerb'), 3), (('Carl', 'Roth'), 2)]`.

    //// html | div.reponse
    On extrait les trois premiers, puis on classe récursivement les autres (le dictionnaire `d`)&nbsp;:

    ```python linenums="1"
    def classement(notes):
        if len(notes) == 0:
            return []
        a, b, c, d = enigme(notes)
        podium = []
        for x in (a, b, c):
            if x is not None:
                podium.append(x)
        return podium + classement(d)
    ```

    `d` contient strictement moins d’éléments que `notes` (au moins `a` en est retiré), donc la récursion termine.
    ////

</div>

Le professeur Paul Tager a élaboré une évaluation particulièrement innovante de son côté. Toutes les questions dépendent des précédentes. Il est donc assuré que dès qu’un candidat s’est trompé à une question, alors toutes les réponses suivantes sont également fausses. M. Tager a malheureusement égaré ses notes, mais il a gardé les listes de booléens associées. Grâce à la forme particulière de son évaluation, on sait que ces listes sont de la forme

```python
[True, True, …, True, False, False, …, False]
```

Pour recalculer ses notes, il a écrit les deux fonctions Python suivantes (dont la seconde est incomplète)&nbsp;:

```python linenums="1"
def renote_express(copcorr) :
    c = 0
    while copcorr[c] :
        c = c + 1
    return c
```

```python linenums="1"
def renote_express2(copcorr) :
    gauche = 0
    droite = len(copcorr)
    while droite - gauche > 1 :
        milieu = (gauche + droite)//2
        if copcorr[milieu] :
            ...
        else :
            ...
    if copcorr[gauche] :
        return ...
    else :
        return ...
```

<div class="sl-steps" start="10" markdown>

1. Compléter le code de la fonction Python `renote_express2` pour qu’elle calcule la même chose que `renote_express`.

    //// html | div.reponse
    C’est une recherche dichotomique de la position du premier `False`. On maintient l’invariant suivant&nbsp;: les cases d’indice strictement inférieur à `gauche` valent `True`, et celles d’indice supérieur ou égal à `droite` valent `False`.

    ```python linenums="1"
    def renote_express2(copcorr) :
        gauche = 0
        droite = len(copcorr)
        while droite - gauche > 1 :
            milieu = (gauche + droite)//2
            if copcorr[milieu] :
                gauche = milieu
            else :
                droite = milieu
        if copcorr[gauche] :
            return gauche + 1
        else :
            return gauche
    ```

    Remarque&nbsp;: `renote_express` provoque une `IndexError` si toutes les réponses sont justes (la boucle dépasse la fin de la liste), alors que `renote_express2` renvoie bien la longueur de la liste dans ce cas.
    ////

1. Déterminer les coûts en temps de `renote_express` et `renote_express2` en fonction de la longueur `n` de la liste de booléens passée en paramètre.

    //// html | div.reponse
    * `renote_express` parcourt la liste jusqu’au premier `False`&nbsp;: coût **linéaire**, en $O(n)$ dans le pire cas.
    * `renote_express2` divise l’intervalle de recherche par deux à chaque tour de boucle&nbsp;: coût **logarithmique**, en $O(\log_2 n)$.
    ////

1. Expliquer comment adapter `renote_express2` pour obtenir une fonction qui corrige très rapidement une copie pour les futures évaluations de M. Tager s’il garde la même spécificité pour ses énoncés. Cette fonction ne devra pas construire la liste de booléens correspondant à la copie corrigée, mais directement calculer la note.

    //// html | div.reponse
    On prend en paramètres la copie `cop` et la correction `corr`, et on remplace chaque test `copcorr[i]` par la comparaison `cop[i] == corr[i]`. On ne compare ainsi la copie à la correction qu’en $O(\log n)$ positions&nbsp;:

    ```python linenums="1"
    def note_express(cop, corr):
        gauche = 0
        droite = len(cop)
        while droite - gauche > 1:
            milieu = (gauche + droite) // 2
            if cop[milieu] == corr[milieu]:
                gauche = milieu
            else:
                droite = milieu
        if cop[gauche] == corr[gauche]:
            return gauche + 1
        else:
            return gauche
    ```
    ////

</div>


## Exercice 3 – Application de cartographie GPS

*Cet exercice porte sur les graphes, les algorithmes sur les graphes, les bases de données et les requêtes SQL.*

La société CarteMap développe une application de cartographie-GPS qui permettra aux automobilistes de définir un itinéraire et d’être guidés sur cet itinéraire. Dans le cadre du développement d’un prototype, la société CarteMap décide d’utiliser une carte fictive simplifiée comportant uniquement 7 villes&nbsp;: A, B, C, D, E, F et G et 9 routes (toutes les routes sont considérées à double sens).

Voici une description de cette carte&nbsp;:

* A est relié à B par une route de 4 km de long&nbsp;;
* A est relié à E par une route de 4 km de long&nbsp;;
* B est relié à F par une route de 7 km de long&nbsp;;
* B est relié à G par une route de 5 km de long&nbsp;;
* C est relié à E par une route de 8 km de long&nbsp;;
* C est relié à D par une route de 4 km de long&nbsp;;
* D est relié à E par une route de 6 km de long&nbsp;;
* D est relié à F par une route de 8 km de long&nbsp;;
* F est relié à G par une route de 3 km de long.

<div class="sl-steps" markdown>

1. Représenter ces villes et ces routes sur sa copie en utilisant un graphe pondéré, nommé G1.

    //// html | div.reponse
    ![](assets/24-NSI-SUJET0A-3.1C.svg){ .center-img }
    ////

1. Déterminer le chemin le plus court possible entre les villes A et D.

    //// html | div.reponse
    **A → E → D**, de longueur 4 + 6 = **10 km**. Les autres chemins sont plus longs, par exemple A → E → C → D (16 km) ou A → B → F → D (19 km).
    ////

1. Définir la matrice d’adjacence du graphe G1 (en prenant les sommets dans l’ordre alphabétique).

    //// html | div.reponse
    En indiquant le poids de chaque arête (0 en l’absence d’arête), avec les sommets A, B, C, D, E, F, G dans l’ordre&nbsp;:

    $$
    \begin{pmatrix}
    0 & 4 & 0 & 0 & 4 & 0 & 0 \\
    4 & 0 & 0 & 0 & 0 & 7 & 5 \\
    0 & 0 & 0 & 4 & 8 & 0 & 0 \\
    0 & 0 & 4 & 0 & 6 & 8 & 0 \\
    4 & 0 & 8 & 6 & 0 & 0 & 0 \\
    0 & 7 & 0 & 8 & 0 & 0 & 3 \\
    0 & 5 & 0 & 0 & 0 & 3 & 0
    \end{pmatrix}
    $$

    (En remplaçant chaque poids non nul par 1, on obtient la matrice d’adjacence non pondérée. La matrice est symétrique car les routes sont à double sens.)
    ////

</div>

Dans la suite de l’exercice, on ne tiendra plus compte de la distance entre les différentes villes et le graphe, non pondéré et représenté ci-dessous, sera utilisé&nbsp;:

![](assets/24-NSI-SUJET0A-3.2.svg){ .center-img }
/// caption
Figure 1. Graphe G2
///

Chaque sommet est une ville, chaque arête est une route qui relie deux villes.

<div class="sl-steps" start="4" markdown>

1. Proposer une implémentation en Python du graphe G2 à l’aide d’un dictionnaire.

    //// html | div.reponse
    Chaque sommet est associé à la liste de ses voisins (ici dans l’ordre alphabétique)&nbsp;:

    ```python
    G2 = {'A': ['B', 'C', 'H'],
          'B': ['A', 'I'],
          'C': ['A', 'D', 'E'],
          'D': ['C', 'E'],
          'E': ['C', 'D', 'G'],
          'F': ['G', 'I'],
          'G': ['E', 'F', 'H'],
          'H': ['A', 'G', 'I'],
          'I': ['B', 'F', 'H']}
    ```
    ////

1. Proposer un parcours en largeur du graphe G2 en partant de A.

    //// html | div.reponse
    **A, B, C, H, I, D, E, G, F**

    On visite les voisins de A (B, C, H), puis les voisins non encore visités de B (I), de C (D, E), de H (G), et enfin F (voisin de I).
    ////

</div>

La société CarteMap décide d’implémenter la recherche des itinéraires permettant de traverser le moins de villes possible. Par exemple, dans le cas du graphe G2, pour aller de A à E, l’itinéraire A-C-E permet de traverser une seule ville (la ville C), alors que l’itinéraire A-H-G-E oblige l’automobiliste à traverser 2 villes (H et G).

Le programme Python suivant a donc été développé (programme p1)&nbsp;:

```python linenums="1"
tab_itineraires=[]
def cherche_itineraires(G, start, end, chaine=[]):
         chaine = chaine + [start]
         if start == end:
             return chaine
         for u in G[start]:
             if u not in chaine:
                 nchemin = cherche_itineraires(G, u, end, chaine)
                 if len(nchemin) != 0:
                     tab_itineraires.append(nchemin)
         return []

def itineraires_court(G,dep,arr):
    cherche_itineraires(G, dep, arr)
    tab_court = ...
    mini = float('inf')
    for v in tab_itineraires:
        if len(v) <= ... :
            mini = ...
    for v in tab_itineraires:
        if len(v) == mini:
            tab_court.append(...)
    return tab_court
```

La fonction `itineraires_court` prend en paramètre un graphe `G`, un sommet de départ `dep` et un sommet d’arrivée `arr`. Cette fonction renvoie une liste Python contenant tous les itinéraires pour aller de `dep` à `arr` en passant par le moins de villes possible.

Exemple (avec le graphe G2)&nbsp;:

```pycon
>>> itineraires_court(G2, 'A', 'F')
[['A', 'B', 'I', 'F'], ['A', 'H', 'G', 'F'], ['A', 'H', 'I', 'F']]
```

On rappelle les points suivants&nbsp;:

* la méthode `append` ajoute un élément à une liste Python&nbsp;; par exemple, `tab.append(el)` permet d’ajouter l’élément `el` à la liste Python `tab`&nbsp;;
* en Python, l’expression `['a'] + ['b']` vaut `['a', 'b']`&nbsp;;
* en Python `float('inf')` correspond à l’infini.

<div class="sl-steps" start="6" markdown>

1. Expliquer pourquoi la fonction `cherche_itineraires` peut être qualifiée de fonction récursive.

    //// html | div.reponse
    Elle s’appelle elle-même (ligne 8), sur un voisin `u` du sommet courant, avec une chaîne qui s’allonge d’un sommet. Le cas de base est atteint quand `start == end` (lignes 4-5), ou quand tous les voisins sont déjà dans la chaîne.
    ////

1. Expliquer le rôle de la fonction `cherche_itineraires` dans le programme p1.

    //// html | div.reponse
    Elle explore en profondeur tous les chemins élémentaires (sans repasser par une même ville) qui partent de `start`, et ajoute dans la liste globale `tab_itineraires` **tous les itinéraires** qui mènent de `start` à `end`. La fonction `itineraires_court` ne garde ensuite que les plus courts.
    ////

1. Compléter la fonction `itineraires_court`.

    //// html | div.reponse
    ```python linenums="13"
    def itineraires_court(G,dep,arr):
        cherche_itineraires(G, dep, arr)
        tab_court = []
        mini = float('inf')
        for v in tab_itineraires:
            if len(v) <= mini :
                mini = len(v)
        for v in tab_itineraires:
            if len(v) == mini:
                tab_court.append(v)
        return tab_court
    ```
    ////

</div>

Les ingénieurs sont confrontés à un problème lors du test du programme p1. Voici les résultats obtenus en testant dans la console la fonction `itineraires_court` deux fois de suite (sans exécuter le programme entre les deux appels à la fonction `itineraires_court`)&nbsp;:

```pycon
# exécution du programme p1
>>> itineraires_court(G2, 'A', 'E')
[['A', 'C', 'E']]
>>> itineraires_court(G2, 'A', 'F')
[['A', 'C', 'E']]
```

alors que dans le cas où le programme p1 est de nouveau exécuté entre les 2 appels à la fonction `itineraires_court`, on obtient des résultats corrects&nbsp;:

```pycon
# exécution du programme p1
>>> itineraires_court(G2, 'A', 'E')
[['A', 'C', 'E']]
# exécution du programme p1
>>> itineraires_court(G2, 'A', 'F')
[['A', 'B', 'I', 'F'], ['A', 'H', 'G', 'F'], ['A', 'H', 'I', 'F']]
```

<div class="sl-steps" start="9" markdown>

1. Donner une explication au problème décrit ci-dessus. Vous pourrez vous appuyer sur les tests donnés précédemment.

    //// html | div.reponse
    `tab_itineraires` est une variable **globale**, initialisée une seule fois à l’exécution du programme (ligne 1) et jamais vidée. Lors du second appel, les itinéraires de A vers F s’ajoutent à ceux de A vers E encore présents. Le plus court de tous est alors `['A', 'C', 'E']` (3 sommets, contre 4 pour aller à F), qui est renvoyé à tort.

    Pour corriger, il faut réinitialiser la liste au début de `itineraires_court` (par exemple `tab_itineraires.clear()`), ou mieux, passer la liste en paramètre plutôt que d’utiliser une variable globale.
    ////

</div>

La société CarteMap décide d’ajouter à son logiciel de cartographie des données sur les différentes villes, notamment des données classiques&nbsp;: nom, département, nombre d’habitants, superficie, …, mais également d’autres renseignements pratiques, comme par exemple, des informations sur les infrastructures sportives proposées par les différentes municipalités.

Dans un premier temps, la société a pour projet de stocker toutes ces données dans un fichier texte. Mais, après réflexion, les développeurs optent pour l’utilisation d’une base de données relationnelle.

<div class="sl-steps" start="10" markdown>

1. Expliquer en quoi le choix d’utiliser un système de gestion de base de données (SGBD) est plus pertinent que l’utilisation d’un simple fichier texte.

    //// html | div.reponse
    Un SGBD&nbsp;:

    * garantit l’**intégrité** des données grâce aux contraintes (clés primaires, clés étrangères, types)&nbsp;;
    * évite la **redondance** en répartissant les données dans plusieurs tables reliées entre elles&nbsp;;
    * permet des **recherches rapides** et complexes avec le langage SQL&nbsp;;
    * gère les **accès concurrents** (nombreux utilisateurs de l’application), les droits d’accès et la sécurité des données.
    ////

</div>

On donne les deux tables suivantes&nbsp;:

<div class="center-table" markdown>

| id | nom      | num_dep | nombre_hab | superficie |
|:--:|:--------:|:-------:|:----------:|:----------:|
| 1  | Annecy   | 74      | 125 694    | 67         |
| 2  | Tours    | 37      | 136 252    | 34.4       |
| 3  | Lyon     | 69      | 513 275    | 47.9       |
| 4  | Chamonix | 74      | 8 906      | 246        |
| 5  | Rennes   | 35      | 215 366    | 50.4       |
| 6  | Nice     | 06      | 342 522    | 72         |
| 7  | Bordeaux | 33      | 249 712    | 49.4       |

</div>
/// caption
Table ville
///

<div class="center-table" markdown>

| id | nom                     | type               | note | id_ville |
|:--:|:-----------------------:|:------------------:|:----:|:--------:|
| 1  | Richard Bozon           | piscine            | 9    | 4        |
| 2  | Bignon                  | terrain multisport | 7    | 5        |
| 3  | Ballons perdus          | terrain multisport | 6    | 1        |
| 4  | Mortier                 | piscine            | 8    | 2        |
| 5  | Block’Out               | mur d’escalade     | 8    | 2        |
| 6  | Trabets                 | mur d’escalade     | 7    | 4        |
| 7  | Centre aquatique du lac | piscine            | 9    | 2        |

</div>
/// caption
Table sport
///

Dans la table `ville`, on peut trouver les informations suivantes&nbsp;:

* l’identifiant de la ville (`id`)&nbsp;: chaque ville possède un `id` unique&nbsp;;
* le nom de la ville (`nom`)&nbsp;;
* le numéro du département où se situe la ville (`num_dep`)&nbsp;;
* le nombre d’habitants (`nombre_hab`)&nbsp;;
* la superficie de la ville en km² (`superficie`).

Dans la table `sport`, on peut trouver les informations suivantes&nbsp;:

* l’identifiant de l’infrastructure (`id`)&nbsp;: chaque infrastructure a un `id` unique&nbsp;;
* le nom de l’infrastructure (`nom`)&nbsp;;
* le type d’infrastructure (`type`)&nbsp;;
* la note sur 10 attribuée à l’infrastructure (`note`)&nbsp;;
* l’identifiant de la ville où se situe l’infrastructure (`id_ville`).

En lisant ces deux tables, on peut, par exemple, constater qu’il existe une piscine Richard Bozon à Chamonix.

<div class="sl-steps" start="11" markdown>

1. Donner le schéma relationnel de la table `ville`.

    //// html | div.reponse
    ville(<u>id</u>&nbsp;: INT, nom&nbsp;: TEXT, num_dep&nbsp;: TEXT, nombre_hab&nbsp;: INT, superficie&nbsp;: FLOAT)

    La clé primaire est `id`. (`num_dep` peut être un entier, mais le texte permet de conserver le 0 de «&nbsp;06&nbsp;» ou les départements 2A et 2B.)
    ////

1. Expliquer le rôle de l’attribut `id_ville` dans la table `sport`.

    //// html | div.reponse
    C’est une **clé étrangère** qui fait référence à la clé primaire `id` de la table `ville`&nbsp;: elle indique dans quelle ville se trouve chaque infrastructure et permet de joindre les deux tables.
    ////

1. Donner le résultat de la requête SQL suivante&nbsp;:

    ```sql
    SELECT nom
    FROM ville
    WHERE num_dep = 74 AND superficie > 70
    ```

    //// html | div.reponse
    Parmi les villes de Haute-Savoie (Annecy et Chamonix), seule Chamonix a une superficie supérieure à 70 km²&nbsp;:

    /// html | div.center-table
    | nom      |
    |:--------:|
    | Chamonix |
    ///
    ////

1. Écrire une requête SQL permettant de lister les noms de l’ensemble des piscines présentes dans la table `sport`.

    //// html | div.reponse
    ```sql
    SELECT nom
    FROM sport
    WHERE type = 'piscine';
    ```
    ////

</div>

Suite à de bons retours d’utilisateurs, la note du terrain multisport «&nbsp;Ballon perdus&nbsp;» est augmentée d’un point (elle passe de 6 à 7).

<div class="sl-steps" start="15" markdown>

1. Écrire une requête SQL permettant de modifier la note du terrain multisport «&nbsp;Ballon perdus&nbsp;» de 6 à 7.

    //// html | div.reponse
    ```sql
    UPDATE sport
    SET note = 7
    WHERE id = 3;
    ```

    On peut aussi écrire `WHERE nom = 'Ballons perdus'`, mais il faut alors écrire le nom exactement comme dans la table («&nbsp;Ballons&nbsp;» avec un s, alors que l’énoncé écrit «&nbsp;Ballon perdus&nbsp;»). Utiliser la clé primaire évite ce problème.
    ////

1. Écrire une requête SQL permettant d’ajouter la ville de Toulouse dans la table `ville`. Cette ville est située dans le département de la Haute-Garonne (31). Elle a une superficie de 118 km². En 2023, Toulouse comptait 471941 habitants. Cette ville aura l’identifiant 8.

    //// html | div.reponse
    ```sql
    INSERT INTO ville
    VALUES (8, 'Toulouse', 31, 471941, 118);
    ```
    ////

1. Écrire une requête SQL permettant de lister les noms des murs d’escalade disponibles à Annecy.

    //// html | div.reponse
    ```sql
    SELECT sport.nom
    FROM sport
    JOIN ville ON sport.id_ville = ville.id
    WHERE ville.nom = 'Annecy' AND sport.type = 'mur d’escalade';
    ```

    Sur l’extrait, le résultat est vide&nbsp;: aucun mur d’escalade n’est enregistré à Annecy.
    ////

</div>
