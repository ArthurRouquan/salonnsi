---
hide:
  - navigation
---

[:lucide-arrow-left: Retour aux sujets](../index.md#sujets-2023){ .retour }

# Sujet 2023 Liban Jour 1

/// html | div.pdf-links
[:lucide-file-down: Sujet complet](../pdfs/23-NSIJ1LI1.pdf){ download="23-NSIJ1LI1.pdf" }
[:lucide-file-down: Exercice 1](../pdfs/23-NSIJ1LI1-1.pdf){ download="23-NSIJ1LI1-1.pdf" }
[:lucide-file-down: Exercice 2](../pdfs/23-NSIJ1LI1-2.pdf){ download="23-NSIJ1LI1-2.pdf" }
[:lucide-file-down: Exercice 3](../pdfs/23-NSIJ1LI1-3.pdf){ download="23-NSIJ1LI1-3.pdf" }
///


## Exercice 1 – Palindromes

*Cet exercice porte sur l’algorithmique et la programmation.*

Un palindrome est un mot qui se lit de la même manière de la gauche vers la droite que de la droite vers la gauche (exemple&nbsp;: « kayak » est un palindrome).

On propose ci-dessous une fonction pour tester si un mot est un palindrome.

On précise que, pour une chaîne de caractères `chaine`&nbsp;:

* l’instruction `len(chaine)` renvoie sa longueur&nbsp;;
* l’instruction `chaine[-1]` renvoie son dernier caractère&nbsp;;
* l’instruction `chaine[1:-1]` renvoie la chaîne privée de son premier caractère et de son dernier caractère.

```python linenums="1"
def tester_palindrome(chaine):
    if len(chaine) < 2:
        return True
    elif chaine[0] != chaine[-1]:
        return False
    else:
        chaine = chaine[1:-1]
        return tester_palindrome(chaine)
```

<div class="sl-steps" markdown>

1. On saisit, dans la console, l’instruction suivante&nbsp;: `tester_palindrome('kayak')`

    Combien de fois est appelée la fonction `tester_palindrome` lors de l’exécution de cette instruction&nbsp;? On veillera à compter l’appel initial.

    //// html | div.reponse
    **3 fois**&nbsp;: `tester_palindrome('kayak')`, puis `tester_palindrome('aya')`, puis `tester_palindrome('y')` qui renvoie `True` (longueur 1 &lt; 2).
    ////

2. **a.** Justifier que la fonction `tester_palindrome` est récursive.

    //// html | div.reponse
    Elle s’appelle elle-même à la ligne 8.
    ////

    **b.** Expliquer pourquoi l’appel à la fonction `tester_palindrome` se terminera quelle que soit la chaîne de caractères sur laquelle elle s’applique.

    //// html | div.reponse
    À chaque appel récursif, la chaîne perd deux caractères&nbsp;: sa longueur, entier positif, diminue strictement. Elle finit donc par devenir inférieure à 2, cas de base où la fonction renvoie `True` sans nouvel appel (si elle ne s’est pas arrêtée avant en renvoyant `False`).
    ////

3. La saisie, dans la console, de l’instruction `tester_palindrome(53235)` génère une erreur.

    **a.** Parmi les quatre propositions suivantes, indiquer le type d’erreur affiché&nbsp;:

    * `ZeroDivisionError`
    * `ValueError`
    * `TypeError`
    * `IndexError`

    //// html | div.reponse
    `TypeError`&nbsp;: `len` ne peut pas s’appliquer à un entier (`object of type 'int' has no len()`).
    ////

    **b.** Proposer sur la copie une ou plusieurs instructions qu’on pourrait écrire entre la ligne 1 et la ligne 2 du code de la fonction `tester_palindrome` et permettant d’afficher clairement cette erreur à l’utilisateur.

    //// html | div.reponse
    ```python
        assert type(chaine) == str, "le paramètre doit être une chaîne de caractères"
    ```

    ou bien&nbsp;:

    ```python
        if type(chaine) != str:
            raise TypeError("le paramètre doit être une chaîne de caractères")
    ```
    ////

4. Écrire le code d’une fonction itérative (non récursive) `est_palindrome` qui prend en paramètre une chaîne de caractères et renvoie un booléen égal à `True` si la chaîne de caractères est un palindrome, `False` sinon.

    //// html | div.reponse
    On compare les caractères symétriques deux à deux&nbsp;:

    ```python
    def est_palindrome(chaine):
        n = len(chaine)
        for i in range(n // 2):
            if chaine[i] != chaine[n - 1 - i]:
                return False
        return True
    ```
    ////

</div>


## Exercice 2 – Pension pour animaux

*Cet exercice porte sur les bases de données, la représentation des données et les réseaux.*

Cet exercice utilise certains des mots-clés du langage SQL suivants&nbsp;: `DELETE`, `FROM`, `INSERT`, `INTO`, `JOIN`, `ON`, `SELECT`, `SET`, `UPDATE`, `VALUES`, `WHERE`.

Les vacances d’été se rapprochent et le propriétaire d’une pension pour animaux gère les places dont il dispose à l’aide d’une base de données dont voici le schéma relationnel&nbsp;:

* `client` (`num_client`, `nom_client`, `prenom_client`, `mail_client`, `tel_client`)
* `animal` (`num_animal`, `nom_animal`, `categorie_animal`, `taille_animal`, `num_client`)
* `cage` (`num_cage`, `taille_cage`, `secteur_cage`)
* `reservation` (`num_reservation`, `date_debut_reservation`, `date_fin_reservation`, `num_client`, `num_animal`, `num_cage`)

Ci-dessous, on donne des extraits des tables `client`, `animal`, `cage` et `reservation`.

<div class="center-table" markdown>

| num_client | nom_client | prenom_client | mail_client | tel_client |
|:--:|:--:|:--:|:--:|:--:|
| 16 | Dupont | Marc | marc.dupont@mail.com | 0604050401 |
| 345 | Morel | Fabien | fabien.morel@mail.com | 0700051020 |

</div>

/// caption
Extrait de la table `client`
///

<div class="center-table" markdown>

| num_animal | nom_animal | categorie_animal | taille_animal | num_client |
|:--:|:--:|:--:|:--:|:--:|
| 22 | Yuki | souris | petit | 16 |
| 112 | Balou | chat | moyen | 141 |
| 320 | Api | chien | grand | 237 |
| 423 | Rex | chien | moyen | 259 |
| 491 | Rex | chien | petit | 345 |

</div>

/// caption
Extrait de la table `animal`
///

<div class="center-table" markdown>

| num_cage | taille_cage | secteur_cage |
|:--:|:--:|:--:|
| 4 | grand | chien |
| 12 | petit | chien |
| 23 | moyen | chien |
| 31 | moyen | chien |
| 32 | petit | rongeur |
| 33 | grand | chat |

</div>

/// caption
Extrait de la table `cage`
///

<div class="center-table" markdown>

| num_reservation | date_debut_reservation | date_fin_reservation | num_client | num_animal | num_cage |
|:--:|:--:|:--:|:--:|:--:|:--:|
| 44 | 2022-08-23 | 2022-08-25 | 26 | 12 | 12 |
| 45 | 2022-07-11 | 2022-07-22 | 345 | 491 | 23 |
| 46 | 2022-08-11 | 2022-08-22 | 345 | 491 | 23 |
| 47 | 2022-08-23 | 2022-09-10 | 345 | 491 | 23 |
| 48 | 2022-10-11 | 2022-10-22 | 345 | 491 | 23 |

</div>

/// caption
Extrait de la table `reservation`
///

<div class="sl-steps" markdown>

1. Étude du schéma relationnel

    **a.** Pour chaque attribut de la relation `cage`, spécifier son type, en utilisant le tableau des types suivant&nbsp;:

    /// html | div.center-table
    | Type | Description |
    |:--|:--|
    | `CHAR(t)` | Texte de longueur fixe de t caractères. |
    | `VARCHAR(t)` | Texte de longueur variable de t caractères au maximum. |
    | `INT` | Nombre entier de −2^31^ à 2^31^−1 (signé) ou de 0 à 2^32^−1 (non signé). |
    | `FLOAT` | Réel à virgule flottante. |
    | `DATE` | Date format AAAA-MM-JJ. |
    | `DATETIME` | Date et heure format AAAA-MM-JJ HH:MI:SS. |
    ///

    //// html | div.reponse
    * `num_cage`&nbsp;: `INT`&nbsp;;
    * `taille_cage`&nbsp;: `VARCHAR(10)` (« petit », « moyen », « grand »)&nbsp;;
    * `secteur_cage`&nbsp;: `VARCHAR(20)` (« chien », « chat », « rongeur »…).
    ////

    **b.** Préciser, pour la relation `reservation`, le nom de la clé primaire pouvant être utilisée.

    //// html | div.reponse
    `num_reservation`, dont la valeur est différente pour chaque réservation.
    ////

    **c.** Indiquer, pour la relation `reservation`, la ou les clés étrangères (ou secondaires) et en indiquer l’utilité.

    //// html | div.reponse
    * `num_client`, qui fait référence à `client.num_client`&nbsp;;
    * `num_animal`, qui fait référence à `animal.num_animal`&nbsp;;
    * `num_cage`, qui fait référence à `cage.num_cage`.

    Elles relient chaque réservation au client, à l’animal et à la cage concernés et garantissent l’intégrité référentielle&nbsp;: on ne peut pas enregistrer une réservation pour un client, un animal ou une cage qui n’existe pas.
    ////

2. Requêtes

    **a.** Indiquer le résultat de l’exécution de la requête suivante&nbsp;:

    ```sql
    SELECT nom_animal
    FROM animal
    WHERE categorie_animal = 'chien';
    ```

    //// html | div.reponse
    Sur l’extrait&nbsp;:

    /// html | div.center-table
    | nom_animal |
    |:--:|
    | Api |
    | Rex |
    | Rex |
    ///
    ////

    **b.** Écrire une requête SQL permettant d’afficher les noms de tous les clients dont l’animal a occupé la cage numéro 23.

    //// html | div.reponse
    ```sql
    SELECT nom_client
    FROM client
    JOIN reservation ON client.num_client = reservation.num_client
    WHERE reservation.num_cage = 23;
    ```

    Un même nom apparaît autant de fois qu’il y a de réservations (ici « Morel » quatre fois)&nbsp;; on peut écrire `SELECT DISTINCT nom_client` pour éviter les doublons.
    ////

    **c.** Un nouvel animal doit être enregistré dans la base de données qui contient actuellement 491 animaux. Il s’appelle Suki, c’est un chat de petite taille dont le propriétaire a déjà été enregistré sous le numéro 342.

    Écrire la requête SQL permettant d’insérer ces nouvelles données dans la base de données.

    //// html | div.reponse
    ```sql
    INSERT INTO animal
    VALUES (492, 'Suki', 'chat', 'petit', 342);
    ```
    ////

3. Programmation Python

    Suite à une panne, le responsable de la pension n’a plus accès à sa base de données. Heureusement, il avait fait une sauvegarde de ses tables au format csv. Il les a importées à l’aide d’un programme Python, chacune sous la forme d’une liste de dictionnaires.

    Pour simplifier, on considérera que la table `reservation` est la liste de dictionnaires suivante&nbsp;:

    ```python
    reservation = [
    {'num_reservation' : 44, 'date_debut_reservation' : '2022-08-23',
     'date_fin_reservation' : '2022-08-25', 'num_client' : 26,
     'num_animal' : 12, 'num_cage' : 12},
    {'num_reservation' : 45, 'date_debut_reservation' : '2022-07-11',
     'date_fin_reservation' : '2022-07-22', 'num_client' : 345,
     'num_animal' : 491, 'num_cage' : 23},
    {'num_reservation' : 46, 'date_debut_reservation' : '2022-08-11',
     'date_fin_reservation' : '2022-08-22', 'num_client' : 345,
     'num_animal' : 491, 'num_cage' : 23},
    {'num_reservation' : 47, 'date_debut_reservation' : '2022-08-23',
     'date_fin_reservation' : '2022-09-10', 'num_client' : 345,
     'num_animal' : 491, 'num_cage' : 23},
    {'num_reservation' : 48, 'date_debut_reservation' : '2022-10-11',
     'date_fin_reservation' : '2022-10-22', 'num_client' : 345,
     'num_animal' : 491, 'num_cage' : 23}]
    ```

    **a.** On donne ci-dessous, le code Python d’une fonction `mystere`.

    ```python linenums="1"
    def mystere(table, date):
        liste = []
        for ligne in table:
            if ligne['date_debut_reservation'] == date:
                liste.append(ligne['num_client'])
        return liste
    ```

    On rappelle que l’appel `L.append(x)` ajoute l’élément `x` à la fin de la liste `L`.

    Indiquer l’affichage produit par l’exécution de la ligne de code suivante&nbsp;:

    ```python
    print(mystere(reservation, '2022-08-23'))
    ```

    //// html | div.reponse
    Les réservations 44 et 47 commencent le 2022-08-23&nbsp;; la fonction renvoie la liste des numéros de clients correspondants&nbsp;:

    ```
    [26, 345]
    ```
    ////

    **b.** Le responsable de la pension veut obtenir le nombre de réservations qui ont été effectuées pour un numéro de client donné.

    Écrire les lignes de code après la ligne 7 de la fonction `nombre_reservation` afin de respecter la spécification donnée ci-dessous.

    ```python linenums="1"
    def nombre_reservation(table, numero_client):
        """Paramètres :
        table : liste de dictionnaires, représentant les réservations
        numero_client : un entier, représentant le numéro du client
        concerné
        Valeur renvoyée : un entier donnant le nombre d'occurrences
        du numéro du client concerné. """
        # à compléter
    ```

    //// html | div.reponse
    ```python linenums="8"
        nb = 0
        for ligne in table:
            if ligne['num_client'] == numero_client:
                nb = nb + 1
        return nb
    ```

    Par exemple, `nombre_reservation(reservation, 345)` renvoie 4.
    ////

4. Protocole OSPF

    La sauvegarde de la base de données est stockée sur le réseau local L1, relié au routeur R1 du réseau suivant.

    ![](assets/23-NSIJ1LI1-2.1.svg){ .center-img }

    L’ordinateur de bureau du responsable de la pension fait partie du réseau local L2.

    Les réseaux locaux L1 et L2 font partie d’un réseau constitué de 5 routeurs (R1, R2, R3, R4, R5), de liaisons de communication dont les bandes passantes sont de 1 Gbit/s pour la Fibre, 100 Mbit/s pour Fast-Ethernet et 10 Mbit/s pour Ethernet.

    On s’intéresse ici au protocole de routage OSPF. Le protocole OSPF cherche à minimiser la somme des coûts des liaisons entre les routeurs empruntés par un paquet de données. Le coût $C$ d’une liaison est donné par&nbsp;:

    $$C = \frac{10^8}{d}$$

    où $d$ est la bande passante en bit/s de la liaison.

    **a.** Pour passer de L1 à L2, le chemin R1 - R2 - R5 utilisant la fibre a le coût le plus faible. Calculer ce coût.

    //// html | div.reponse
    Coûts des liaisons&nbsp;: Fibre 10^8^/10^9^ = 0,1&nbsp;; Fast-Ethernet 10^8^/10^8^ = 1&nbsp;; Ethernet 10^8^/10^7^ = 10.

    R1 – R2 est en Fast-Ethernet et R2 – R5 en fibre&nbsp;: coût total 1 + 0,1 = **1,1**.
    ////

    **b.** La liaison entre R2 et R5 a été coupée en raison de travaux. Déterminer la route permettant de relier le réseau L1 au réseau L2 selon le protocole OSPF. Justifier.

    //// html | div.reponse
    R2 n’est plus relié qu’à R1&nbsp;: il ne sert plus. Il reste&nbsp;:

    * R1 → R4 → R5&nbsp;: 10 + 1 = **11**&nbsp;;
    * R1 → R3 → R4 → R5&nbsp;: 10 + 1 + 1 = 12.

    La route choisie est **R1 → R4 → R5**, de coût 11.
    ////

</div>


## Exercice 3 – Notation polonaise inversée

*Cet exercice traite des piles, des arbres et de l’algorithmique.*

Dans cet exercice, on s’intéresse à la notation polonaise inversée (NPI) d’une expression mathématique. Dans cette notation, l’opérateur est placé après les nombres sur lesquels il s’applique. On se limitera aux expressions faisant intervenir des nombres entiers et les quatre opérateurs&nbsp;: $+$, $-$, $\times$, $/$

Par exemple, l’expression $4 \times (5 + 7)$ s’écrit, en NPI&nbsp;: $4\ 5\ 7 + \times$

L’évaluation de l’expression $12 / 2 - 4 + 5 \times 3$, écrite en NPI&nbsp;: $12\ 2\ /\ 4 - 5\ 3 \times +$ est détaillée ci-dessous. Cette expression s’évalue à 17 de la manière suivante&nbsp;:

* lorsqu’on rencontre un premier opérateur ($+$, $-$, $/$, $\times$), on évalue l’opération avec les deux nombres situés juste avant cet opérateur&nbsp;:

    $$\underbrace{12\ 2\ /}_{12/2\,=\,6}\ 4 - 5\ 3 \times +$$

* on remplace cette opération par le résultat&nbsp;:

    $$6\ 4 - 5\ 3 \times +$$

* on continue la lecture de l’expression&nbsp;:

    $$\underbrace{6\ 4\ -}_{6-4\,=\,2}\ 5\ 3 \times + \quad\text{devient}\quad 2\ \underbrace{5\ 3\ \times}_{5\times3\,=\,15} + \quad\text{devient}\quad 2\ 15 + \text{ qui vaut } 17.$$

<div class="sl-steps" markdown>

1. Donner la valeur de l’expression suivante écrite en NPI&nbsp;:

    $$15\ 5 - 4\ 12 + \times$$

    //// html | div.reponse
    $15\ 5 -$ donne 10, d’où $10\ 4\ 12 + \times$&nbsp;; puis $4\ 12 +$ donne 16, d’où $10\ 16 \times$ qui vaut **160**.
    ////

2. On donne l’arbre binaire suivant&nbsp;:

    ![](assets/23-NSIJ1LI1-3.1.svg){ .center-img }

    Indiquer, parmi les quatre différents parcours d’arbre ci-dessous celui qui permet d’obtenir la succession des symboles correspondant à la notation NPI suivante&nbsp;:

    $$20\ 11\ 3 + 5\ 2 + / -$$

    * un parcours en largeur&nbsp;;
    * un parcours en profondeur préfixe&nbsp;;
    * un parcours en profondeur infixe&nbsp;;
    * un parcours en profondeur postfixe (ou suffixe).

    //// html | div.reponse
    Le **parcours en profondeur postfixe (suffixe)**&nbsp;: chaque opérateur (nœud) est écrit après ses deux opérandes (sous-arbres gauche puis droit).
    ////

3. On utilisera une liste de symboles pour écrire la notation polonaise inversée d’une expression mathématique. Par exemple, $6\ 2\ 3 + \times\ 94\ 1 - +$ sera représentée par la liste&nbsp;: `[6, 2, 3, +, x, 94, 1, -, +]`

    On considère à présent l’algorithme ci-dessous, écrit en pseudo-code, qui reçoit une liste de symboles correspondant à la notation polonaise inversée d’une expression et renvoie l’arbre binaire associé.

    ```
    Algorithme créer_arbre(liste_symboles)
    P ← créer une pile vide
    pour chaque élément de liste_symboles :
        si élément est un entier :
            a ← construire l’arbre de racine élément et n’ayant pas de sous-arbre droit ni gauche
        sinon : # élément est le symbole d’un opérateur
            a_droit ← dépiler P
            a_gauche ← dépiler P
            a ← construire l’arbre de racine élément,
                ayant pour sous-arbre gauche a_gauche et pour sous-arbre droit a_droit
        empiler a dans P.
    a ← dépiler P
    renvoyer a
    ```

    L’algorithme précédent nécessite l’utilisation d’une pile, dont les éléments sont des arbres. On précise que&nbsp;:

    * l’action `empiler a dans P` insère l’élément `a` en haut de la pile `P`&nbsp;;
    * l’action `dépiler P` renvoie la valeur de l’élément en haut de la pile `P` et le supprime de la pile.

    **a.** Des deux acronymes LIFO et FIFO, indiquer lequel permet de décrire, de manière générale, la structure de pile. Donner la signification des quatre lettres qui composent cet acronyme.

    //// html | div.reponse
    **LIFO**&nbsp;: *Last In, First Out* (dernier entré, premier sorti).
    ////

    **b.** On applique l’algorithme précédent sur la liste `[6, 2, 3, +, x, 94, 1, -, +]`.

    À la fin de l’exécution du quatrième tour de la boucle pour, l’état de la pile est le suivant&nbsp;:

    ![](assets/23-NSIJ1LI1-3.2.svg){ .center-img }

    Indiquer le nombre d’élément(s) contenu(s) dans la pile P et dessiner l’état de la pile, à la fin de l’exécution du cinquième tour de la boucle pour.

    //// html | div.reponse
    Au cinquième tour, l’élément est l’opérateur `x`&nbsp;: on dépile l’arbre `+(2, 3)` (sous-arbre droit) puis l’arbre `6` (sous-arbre gauche), et on empile l’arbre de racine `x`. La pile contient **un seul élément**&nbsp;:

    ![](assets/23-NSIJ1LI1-3.2C.svg){ .center-img }
    ////

    **c.** Dessiner l’arbre binaire représentant l’expression mathématique dont la notation polonaise inversée est la liste `[6, 2, 3, +, x, 94, 1, -, +]`.

    //// html | div.reponse
    L’expression est $6 \times (2 + 3) + (94 - 1)$&nbsp;:

    ![](assets/23-NSIJ1LI1-3.3C.svg){ .center-img }
    ////

4. On souhaite écrire une fonction en langage Python qui permet d’évaluer une expression mathématique écrite avec la notation polonaise inversée NPI. On suppose qu’une telle expression est représentée par un arbre binaire obtenu à l’aide de l’algorithme précédent.

    On dispose pour cela de quatre fonctions&nbsp;:

    * `est_vide(arb)` qui renvoie `True` si l’arbre binaire `arb` est vide, `False` sinon&nbsp;;
    * `racine(arb)` qui renvoie la valeur de la racine de l’arbre binaire `arb`&nbsp;;
    * `gauche(arb)` qui renvoie le sous-arbre gauche de l’arbre binaire `arb`&nbsp;;
    * `droit(arb)` qui renvoie le sous-arbre droit de l’arbre binaire `arb`.

    La fonction `evaluer` donnée ci-dessous est écrite en Python. Cette fonction prend en paramètre un arbre binaire `arb` représentant une expression mathématique écrite en NPI et renvoie la valeur de cette expression.

    ```python linenums="1"
    def evaluer(arb):
        if est_vide(gauche(arb)) and à compléter (instruction 1):
            res = à compléter (instruction 2)
        elif à compléter (instruction 2) == "+":
            res = evaluer(à compléter (instruction 3)) + à compléter (instruction 4)
        elif à compléter (instruction 2) == "-":
            res = evaluer(à compléter (instruction 3)) - à compléter (instruction 4)
        elif à compléter (instruction 2) == "*":
            res = evaluer(à compléter (instruction 3)) * à compléter (instruction 4)
        else:
            res = evaluer(à compléter (instruction 3)) / à compléter (instruction 4)
        return res
    ```

    Quatre instructions seulement permettent de compléter ce code&nbsp;: ***instruction 1***, ***instruction 2***, ***instruction 3*** et ***instruction 4***.

    Écrire sur la copie le code de chacune de ces quatre instructions.

    //// html | div.reponse
    * instruction 1&nbsp;: `est_vide(droit(arb))` (le nœud est une feuille, donc un nombre)&nbsp;;
    * instruction 2&nbsp;: `racine(arb)`&nbsp;;
    * instruction 3&nbsp;: `gauche(arb)`&nbsp;;
    * instruction 4&nbsp;: `evaluer(droit(arb))`.

    ```python linenums="1"
    def evaluer(arb):
        if est_vide(gauche(arb)) and est_vide(droit(arb)):
            res = racine(arb)
        elif racine(arb) == "+":
            res = evaluer(gauche(arb)) + evaluer(droit(arb))
        elif racine(arb) == "-":
            res = evaluer(gauche(arb)) - evaluer(droit(arb))
        elif racine(arb) == "*":
            res = evaluer(gauche(arb)) * evaluer(droit(arb))
        else:
            res = evaluer(gauche(arb)) / evaluer(droit(arb))
        return res
    ```

    Remarque&nbsp;: la liste de la question 3 utilise le symbole `x` pour la multiplication alors que la fonction teste `"*"`&nbsp;; il faut employer le même symbole dans les deux cas.
    ////

</div>
