---
hide:
  - navigation
---

[:lucide-arrow-left: Retour aux sujets](../index.md#sujets-2025){ .retour }

# Sujet 2025 Nouvelle-Calédonie Jour 2

/// html | div.pdf-links
[:lucide-file-down: Sujet complet](../pdfs/25-NSIJ2NC1.pdf){ download="25-NSIJ2NC1.pdf" }
[:lucide-file-down: Exercice 1](../pdfs/25-NSIJ2NC1-1.pdf){ download="25-NSIJ2NC1-1.pdf" }
[:lucide-file-down: Exercice 2](../pdfs/25-NSIJ2NC1-2.pdf){ download="25-NSIJ2NC1-2.pdf" }
[:lucide-file-down: Exercice 3](../pdfs/25-NSIJ2NC1-3.pdf){ download="25-NSIJ2NC1-3.pdf" }
///


## Exercice 1 – Alice, Bob, Eve et Mallory

*Cet exercice porte sur la sécurisation des communications, la représentation des données et la programmation en Python.*

Alice et Bob cherchent à communiquer de manière sécurisée sur un réseau ouvert à tous. Eve veille et écoute tout ce qui passe sur le réseau. Mallory aimerait bien se faire passer pour quelqu’un d’autre. L’objectif de cet exercice est de s’intéresser à des protocoles de chiffrements et à un protocole de signature permettant d’authentifier l’auteur d’un message.

Alice, qui ne connaît Bob que par les réseaux sociaux, aimerait lui faire parvenir de manière secrète le message `m0` suivant&nbsp;:

```python
m0 = 'Rendez-vous à 16h place de la liberté. Signé : Alice.'
```

Si Alice transmet directement ce message `m0` sur le réseau, Eve, qui écoute le réseau en permanence, pourra en prendre connaissance.

### Partie A&nbsp;: Cryptographie symétrique

On se place dans le cadre d’un chiffrement symétrique avec une seule clé. On suppose disposer d’une fonction `code` en Python telle que `code(m, cle)` permet de chiffrer et de déchiffrer un message `m` à l’aide de la clé `cle`. Cette fonction prend en paramètres deux chaînes de caractères et renvoie une chaîne de caractères. On suppose que, pour tout message `m`, on a toujours&nbsp;: `code(code(m, cle), cle)` égal à `m`.

Ceci veut dire que l’on peut chiffrer un message à l’aide de la clé, puis le déchiffrer exactement de la même manière à l’aide de cette même clé.

Alice effectue donc l’instruction suivante&nbsp;:

```python
m1 = code(m0, cle)
```

Elle transmet à Bob le message `m1` ainsi que la clé `cle` sur le réseau.

<div class="sl-steps" markdown>

1. Donner l’instruction que doit écrire Bob pour déchiffrer le message d’Alice et affecter le résultat dans une variable `m2`.

    //// html | div.reponse
    ```python
    m2 = code(m1, cle)
    ```
    ////

</div>

Cependant, Eve dispose du message `m1` ainsi que de la `cle` qui ont tous les deux été transmis sur le réseau. Elle peut donc effectuer la même instruction que Bob et prendre connaissance du message secret.

### Partie B&nbsp;: Cryptographie asymétrique

On se place maintenant dans le cadre d’un chiffrement asymétrique avec cette fois-ci une paire clé privée/clé publique. Dans ce système, chaque individu possède une paire de clés associées `(cle1, cle2)`. On suppose toujours disposer d’une fonction `code` telle que `code(m, cle)` permet de chiffrer ou déchiffrer un message `m` à l’aide de la clé `cle`. On suppose cette fois-ci que, pour tout message `m` et pour toute paire de clés associées `(cle1, cle2)`, on a toujours&nbsp;: `code(code(m, cle1), cle2)` qui est égal à `code(code(m, cle2), cle1)` et qui sont tous les deux égaux à `m`.

Ceci veut dire que lorsque l’on transforme un message à l’aide d’une clé puis de l’autre clé associée on retrouve le message initial. On suppose que la connaissance d’une clé ne permet pas de trouver l’autre. On suppose aussi qu’il est impossible de retrouver un message chiffré par une clé sans connaître l’autre clé.

Alice et Bob ont tous les deux généré une paire de clés associées. On note `(cle1_a, cle2_a)` la paire de clés d’Alice et `(cle1_b, cle2_b)` la paire de clés de Bob. Alice diffuse sa clé `cle1_a` sur Internet mais pas sa clé `cle2_a` et de même Bob diffuse sa clé `cle1_b` sur Internet mais pas sa clé `cle2_b`.

Alice effectue l’instruction suivante, en utilisant la clé `cle1_b` de Bob qu’elle trouve sur Internet&nbsp;:

```python
m1 = code(m0, cle1_b)
```

Elle transmet ensuite ce message chiffré `m1` sur le réseau.

<div class="sl-steps" start="2" markdown>

1. Donner l’instruction que doit réaliser Bob pour déchiffrer le message d’Alice afin de connaître l’heure et le lieu du rendez-vous.

    //// html | div.reponse
    Le message a été chiffré avec `cle1_b`&nbsp;; Bob le déchiffre avec la clé associée, `cle2_b`, qu’il est seul à connaître&nbsp;:

    ```python
    m2 = code(m1, cle2_b)
    ```
    ////

1. Justifier qu’il est désormais impossible pour Eve de prendre connaissance du contenu du message secret.

    //// html | div.reponse
    Eve connaît `m1` et la clé publique `cle1_b`, mais pas `cle2_b`, qui n’a jamais circulé sur le réseau. Par hypothèse, la connaissance de `cle1_b` ne permet pas de trouver `cle2_b`, et on ne peut pas retrouver un message chiffré par `cle1_b` sans connaître `cle2_b`&nbsp;: Eve ne peut pas déchiffrer `m1`.
    ////

1. On parle de système de clé privée/clé publique. Dans l’échange précédent, indiquer quelle est la clé privée et quelle est la clé publique.

    //// html | div.reponse
    * Clé publique&nbsp;: `cle1_b`, diffusée sur Internet (et de même `cle1_a` pour Alice)&nbsp;;
    * clé privée&nbsp;: `cle2_b`, gardée secrète par Bob (et de même `cle2_a` pour Alice).
    ////

1. Bob souhaite accuser bonne réception de ce rendez-vous et transmettre à Alice le message suivant `'Bien reçu. Rendez-vous à 16h donc.'`, dont Eve ne doit pas pouvoir prendre connaissance. Donner, dans l’ordre, les instructions que doivent réaliser Bob et Alice pour sécuriser ce deuxième envoi.

    //// html | div.reponse
    Bob chiffre avec la clé publique d’Alice et transmet `r1` sur le réseau&nbsp;:

    ```python
    r1 = code('Bien reçu. Rendez-vous à 16h donc.', cle1_a)
    ```

    Alice déchiffre avec sa clé privée&nbsp;:

    ```python
    r2 = code(r1, cle2_a)
    ```
    ////

1. Expliquer pourquoi il est nécessaire d’avoir les deux clés au lieu de n’avoir que la clé privée.

    //// html | div.reponse
    Avec une seule clé (chiffrement symétrique), il faut que l’expéditeur et le destinataire partagent cette clé, donc qu’elle soit transmise&nbsp;: c’est exactement la faille de la partie A, Eve peut l’intercepter. Avec une paire de clés, la clé qui sert à chiffrer peut être rendue publique sans danger, et seule la clé privée, qui ne circule jamais, permet de déchiffrer. Il n’y a plus de secret à échanger.
    ////

</div>

### Partie C&nbsp;: Signature

Dans cette partie et la suivante, Alice et Bob ne cherchent plus à cacher le message et Alice transmet directement `m0` sur le réseau sans le chiffrer. Mallory souhaite envoyer le message suivant à Bob, en faisant croire que ce message provient d’Alice&nbsp;:

```python
m3 = 'Rendez-vous à 15h rue de la dictature. Signé : Alice.'
```

Il intercepte le message `m0` transmis par Alice sur le réseau, le supprime, et le remplace par le message `m3` qu’il transmet à Bob, qui n’a aucun moyen de savoir que le message ne provient pas d’Alice.

Pour éviter cela, on propose un protocole de signature permettant à Alice de certifier qu’un message a été écrit par elle.

Alice chiffre son message `m0` avec sa deuxième clé `cle2_a`, c’est-à-dire elle calcule `m0_s = code(m0, cle2_a)` que l’on appelle la signature du message `m0`. Elle transmet à la fois le message `m0` et sa signature `m0_s` sur le réseau à Bob. De manière générale, on suppose qu’il n’est pas possible de construire `m0_s` à partir de `m0` sans connaître la clé à l’origine de cette transformation.

<div class="sl-steps" start="7" markdown>

1. Expliquer en quoi les informations `m0`, `m0_s` et `cle1_a` connues de Bob permettent de garantir à la fois que le message provient bien d’Alice et que Mallory n’a pas pu envoyer le message `m3` à Bob en se faisant passer pour Alice.

    //// html | div.reponse
    Bob calcule `code(m0_s, cle1_a)` avec la clé publique d’Alice et compare le résultat au message reçu `m0`. S’ils sont égaux, la signature a été fabriquée avec `cle2_a`, la clé privée d’Alice, que seule Alice possède&nbsp;: le message vient bien d’elle.

    Mallory, lui, ne connaît pas `cle2_a`&nbsp;: il ne peut pas fabriquer la signature `code(m3, cle2_a)`. S’il envoie `m3` avec la signature `m0_s` d’Alice (ou une signature quelconque), la vérification de Bob donne `m0` (ou autre chose), qui est différent de `m3`&nbsp;: la fraude est détectée.
    ////

</div>

### Partie D&nbsp;: Signature par empreinte

Un des problèmes de l’approche précédente est qu’Alice doit transmettre à la fois `m0` et `m0_s`, ce qui double globalement la taille de chaque envoi. Pour résoudre ce problème, on va signer en utilisant une empreinte du message plutôt que le message lui-même.

On rappelle qu’un texte est représenté en machine à l’aide d’un encodage, par exemple l’encodage ASCII, que l’on supposera utilisé dans cet exercice. La fonction `ord` en Python permet d’obtenir le code d’un caractère.

Par exemple&nbsp;:

```pycon
>>> ord('a')
97
>>> ord('b')
98
>>> ord('c')
99
```

On rappelle que la valeur absolue d’un nombre $x$, que l’on note $|x|$ est la valeur de ce nombre sans tenir compte de son signe. On suppose disposer de la fonction `abs` en Python qui calcule la valeur absolue d’un nombre passé en paramètre.

Par exemple&nbsp;:

```pycon
>>> abs(4)
4
>>> abs(-6)
6
```

On considère la fonction de réduction qui prend en paramètre une chaîne de caractères de longueur $n$ et qui renvoie la somme, pour chaque indice $i$ entre 1 et $n - 1$, du produit de l’indice $i$ et de la valeur absolue de la différence entre le code du caractère d’indice $i$ et celui d’indice $i - 1$.

On considère par exemple la chaîne de caractères `s = 'abca'`, représentée ci-dessous avec les indices&nbsp;:

<div class="center-table" markdown>

| 0 | 1 | 2 | 3 |
|:-:|:-:|:-:|:-:|
| a | b | c | a |

</div>

Pour cette chaîne de caractères, on obtient donc une réduction&nbsp;:

$$1 \times |98 - 97| + 2 \times |99 - 98| + 3 \times |97 - 99| = 9$$

<div class="sl-steps" start="8" markdown>

1. Donner sans justifier la réduction de la chaîne de caractères `'bac'`.

    //// html | div.reponse
    $1 \times |97 - 98| + 2 \times |99 - 97| = 1 + 4 = $ **5**.
    ////

1. Écrire en Python une fonction `reduction` qui calcule l’entier correspondant à la réduction d’une chaîne de caractères.

    Par exemple&nbsp;:

    ```pycon
    >>> reduction('abca')
    9
    >>> reduction(m0)
    62073
    >>> reduction(m3)
    53681
    ```

    //// html | div.reponse
    ```python linenums="1"
    def reduction(s):
        total = 0
        for i in range(1, len(s)):
            total = total + i * abs(ord(s[i]) - ord(s[i - 1]))
        return total
    ```
    ////

</div>

Dans la suite, on peut utiliser la fonction `str` pour transformer l’entier correspondant à une réduction, en chaîne de caractères.

Alice calcule donc `m0_r = str(reduction(m0))` puis `m0_s = code(m0_r, cle2_a)` qui est la nouvelle signature de `m0`.

<div class="sl-steps" start="10" markdown>

1. Décrire ce que doit désormais réaliser Bob pour vérifier l’authenticité du message, c’est-à-dire qu’il a bien été envoyé par Alice.

    //// html | div.reponse
    Bob reçoit le message `m` et la signature `m0_s`. Il&nbsp;:

    * calcule l’empreinte du message reçu&nbsp;: `str(reduction(m))`&nbsp;;
    * déchiffre la signature avec la clé publique d’Alice&nbsp;: `code(m0_s, cle1_a)`&nbsp;;
    * compare les deux&nbsp;: s’ils sont égaux, le message est authentique (signé avec la clé privée d’Alice et non modifié)&nbsp;; sinon il le rejette.
    ////

</div>

Pour réduire davantage encore la taille de la signature, on propose de n’utiliser que les dix premiers indices du message `m0` dans le calcul de la réduction plutôt que le message en entier.

<div class="sl-steps" start="11" markdown>

1. Commenter cette approche.

    //// html | div.reponse
    C’est une mauvaise idée&nbsp;: la signature ne dépend plus que du début du message, et tout ce qui suit peut être modifié sans changer la signature. Ici, `m0` et `m3` commencent tous les deux par `'Rendez-vou'`&nbsp;: Mallory n’aurait qu’à envoyer `m3` accompagné de la signature `m0_s` d’Alice, et la vérification de Bob réussirait. Une empreinte doit dépendre de tout le message (et même ainsi, la réduction reste une empreinte faible&nbsp;: on utilise en pratique des fonctions de hachage cryptographiques).
    ////

</div>

### Partie E&nbsp;: Chiffrement et signature

Dans le protocole proposé dans la dernière partie, le message `m0` est envoyé sans être chiffré et Eve peut en prendre connaissance.

<div class="sl-steps" start="12" markdown>

1. Proposer un protocole qui permet à Alice d’envoyer un message à Bob de manière confidentielle en certifiant que ce message provient bien d’elle et de manière à ce que Eve ne puisse pas en prendre connaissance. Détailler également la procédure que doit suivre Bob pour déchiffrer le message et garantir qu’il provient d’Alice.

    //// html | div.reponse
    **Alice&nbsp;:**

    * elle signe&nbsp;: `s = code(str(reduction(m0)), cle2_a)` (avec sa clé privée)&nbsp;;
    * elle chiffre le message pour Bob&nbsp;: `c = code(m0, cle1_b)` (avec la clé publique de Bob)&nbsp;;
    * elle envoie `c` et `s`.

    **Bob&nbsp;:**

    * il déchiffre&nbsp;: `m = code(c, cle2_b)` (avec sa clé privée)&nbsp;;
    * il vérifie que `code(s, cle1_a) == str(reduction(m))`&nbsp;; si c’est le cas, le message vient bien d’Alice et n’a pas été modifié.

    Eve ne peut pas lire `m0`, car il faut `cle2_b` pour déchiffrer `c`&nbsp;; elle peut seulement lire la réduction contenue dans `s`, qui ne permet pas de reconstituer le message. Mallory ne peut pas fabriquer `s` sans `cle2_a`.
    ////

</div>


## Exercice 2 – Magasin de bricolage

*Cet exercice porte sur les bases de données et la programmation Python et la gestion de bugs.*

Dans cet exercice, on pourra utiliser les clauses du langage SQL pour&nbsp;:

* construire des requêtes d’interrogation à l’aide de `SELECT`, `FROM`, `WHERE` (avec les opérateurs logiques `AND`, `OR`) et `JOIN ... ON`&nbsp;;
* construire des requêtes d’insertion et de mise à jour à l’aide de `UPDATE`, `INSERT` et `DELETE`&nbsp;;
* affiner les recherches à l’aide de `DISTINCT` et `ORDER BY`.

Un magasin de bricolage utilise une base de données constituée de quatre tables dont voici des extraits.

<div class="center-table" markdown>

| ref_client | nom | prenom | email | telephone |
|:-:|:-:|:-:|:-:|:-:|
| 25123 | Renaud | Martine | renaudm@tmail.com | 0601020304 |
| 25137 | Dupont | Jacques | dj@mail.fr | 0604030201 |
| 25145 | Pasteur | Emile | pasteur0@dmail.fr | 0611121314 |
| 25149 | Eiffel | Franck | eiffel95@popmail.fr | 0614131211 |
| 25189 | Kanek | Elise | ekanek@mail.fr | 0600112233 |
| 25322 | Shar | Sofia | shs@fmail.fr | 0644332211 |
| … | … | … | … | … |

</div>
/// caption
client
///

<div class="center-table" markdown>

| ref_produit | designation | type | prix_unitaire |
|:-:|:-:|:-:|:-:|
| 85235 | Marteau TAP | Outillage | 15.89 |
| 86782 | Rouleau peinture | Outillage | 9.55 |
| 89363 | Niveau à bulle | Outillage | 8.2 |
| 89552 | Clous inox | Visserie | 4.5 |
| 89588 | Sac sable | Materiau | 11.6 |
| … | … | … | … |

</div>
/// caption
produit
///

<div class="center-table" markdown>

| ref_remise | designation | valeur | date_debut | date_fin |
|:-:|:-:|:-:|:-:|:-:|
| 289 | Client en or | 25.0 | 2025/01/01 | 2025/12/31 |
| 326 | Fin de serie | 40.0 | 2025/01/01 | 2025/12/31 |
| 275 | Jour fou | 30.0 | 2025/03/17 | 2025/03/19 |
| 263 | Soldes hiver | 20.0 | 2025/01/01 | 2025/02/01 |
| … | … | … | … | … |

</div>
/// caption
remise
///

<div class="center-table" markdown>

| ref_vente | date | ref_produit | ref_client | quantité | ref_remise |
|:-:|:-:|:-:|:-:|:-:|:-:|
| 25631 | 2025/03/16 | 86782 | 25123 | 2 | 289 |
| 25632 | 2025/03/16 | 89363 | 25123 | 1 | 289 |
| 25633 | 2025/03/17 | 85235 | 25149 | 1 | 326 |
| 25634 | 2025/03/18 | 89588 | 25145 | 5 | 275 |
| … | … | … | … | … | … |

</div>
/// caption
vente
///

* L’attribut `ref_client` est une clé primaire de la table `client`&nbsp;;
* l’attribut `ref_produit` est une clé primaire de la table `produit`&nbsp;;
* l’attribut `ref_remise` est une clé primaire de la table `remise`&nbsp;;
* l’attribut `ref_vente` est une clé primaire de la table `vente`&nbsp;;
* dans la table `remise`, l’attribut `valeur` correspond au taux de remise appliqué, exprimé en pourcentage.

<div class="sl-steps" markdown>

1. Expliquer le rôle d’une clé primaire et rappeler la contrainte dans le choix de celle-ci.

    //// html | div.reponse
    Une clé primaire permet d’identifier de manière unique chaque enregistrement d’une table (et d’y faire référence depuis d’autres tables, par des clés étrangères). Contrainte&nbsp;: ses valeurs doivent être **uniques** (deux enregistrements ne peuvent pas avoir la même valeur) et toujours renseignées.
    ////

</div>

Dans la table `vente`, les attributs `ref_produit` et `ref_client` sont des clés étrangères qui référencent respectivement les attributs `ref_produit` de la table `produit` et `ref_client` de la table `client`.

<div class="sl-steps" start="2" markdown>

1. À l’aide des extraits de tables, détailler un achat d’Emile Pasteur en précisant&nbsp;:

    * la date de son achat&nbsp;;
    * le ou les article(s) acheté(s)&nbsp;;
    * si c’est le cas, le taux de remise dont il a bénéficié.

    //// html | div.reponse
    Emile Pasteur a la référence client 25145&nbsp;; elle apparaît dans la vente 25634&nbsp;:

    * date&nbsp;: le **18 mars 2025**&nbsp;;
    * article&nbsp;: **5 sacs de sable** (produit 89588, «&nbsp;Sac sable&nbsp;», 11,60&nbsp;€ l’unité)&nbsp;;
    * remise 275, «&nbsp;Jour fou&nbsp;», valable du 17 au 19 mars 2025&nbsp;: **30&nbsp;%**.
    ////

</div>

Un nouveau client doit être entré dans la base, il s’agit de Gilles Bertaut, son email est `gbertaut@fmail.fr` et son numéro de téléphone est `0641424344`. Son identifiant (`ref_client`) dans la base sera 25345.

<div class="sl-steps" start="3" markdown>

1. Écrire une requête SQL permettant cet ajout.

    //// html | div.reponse
    ```sql
    INSERT INTO client
    VALUES (25345, 'Bertaut', 'Gilles', 'gbertaut@fmail.fr', '0641424344');
    ```
    ////

</div>

Une correction est à apporter dans la base, l’email de la cliente Shar Sofia n’a pas été correctement saisi, voici son email correct&nbsp;: `'shars@fmail.fr'`.

<div class="sl-steps" start="4" markdown>

1. Écrire une requête SQL permettant cette mise à jour.

    //// html | div.reponse
    ```sql
    UPDATE client
    SET email = 'shars@fmail.fr'
    WHERE ref_client = 25322;
    ```
    ////

</div>

Dans la base de données, toutes les dates sont de type chaîne de caractères au format `'aaaa/mm/jj'`. Cela permet de comparer des dates entre elles&nbsp;: par exemple l’opération `'2025/04/12' < '2025/05/03'` est vraie puisque la date du 12 avril 2025 est antérieure à celle du 3 mai 2025.

<div class="sl-steps" start="5" markdown>

1. Écrire une requête qui permet d’afficher les attributs `ref_client` de tous les clients ayant fait un achat à partir du 1^er^ janvier 2025. On souhaite qu’un même client n’apparaisse qu’une seule fois dans cet affichage.

    //// html | div.reponse
    ```sql
    SELECT DISTINCT ref_client
    FROM vente
    WHERE date >= '2025/01/01';
    ```
    ////

1. La tondeuse de référence 90222 vendue dans le magasin a un défaut de fabrication. Le responsable doit rappeler tous les clients qui ont acheté cette tondeuse depuis le 15 septembre 2024, date de mise en stock des tondeuses défectueuses. Écrire une requête qui permet d’obtenir le nom et le numéro de téléphone des clients à rappeler.

    //// html | div.reponse
    ```sql
    SELECT DISTINCT client.nom, client.telephone
    FROM client
    JOIN vente ON vente.ref_client = client.ref_client
    WHERE vente.ref_produit = 90222 AND vente.date >= '2024/09/15';
    ```
    ////

</div>

Dans cette partie on suppose que du code Python associé aux requêtes SQL est exécuté pour réaliser l’objectif souhaité. Pour cela, à chaque table de la base de données est associé un dictionnaire Python qui porte le nom de la table.

Le dictionnaire contient les éléments suivants&nbsp;: `cle_primaire : [attribut_1, attribut_2, ...]`. L’ordre des attributs est identique à celui des extraits de table présentés en début d’exercice.

Par exemple, pour la table `client`, le dictionnaire associé est le suivant&nbsp;:

```python
client = {25123:['Renaud','Martine','renaudm@tmail.com','0601020304'],
          25137:['Dupont', 'Jacques', 'dj@mail.fr','0604030201'],
          25145:['Pasteur','Emile','pasteur0@dmail.fr','0611121314'],
          25149:['Eiffel','Franck','eiffel95@popmail.fr'] }

vente = {25631 : ['2025/03/16', 86782, 25123, 2, 289],
         25632 : ['2025/03/16', 89363, 25123, 1, 289],
         25633 : ['2025/03/17', 85235, 25149, 1, 326],
         25634 : ['2025/03/18', 89588, 25145, 5, 275]}
```

On considère la fonction Python `select_tel` ci-dessous. Cette fonction est associée à une requête SQL demandant le numéro de téléphone d’un client connaissant son attribut `ref_client`. Elle prend en paramètres&nbsp;:

* `client`, un dictionnaire associé à la table `client`&nbsp;;
* `ref_client`, un entier correspondant à l’attribut `ref_client` d’un client.

Ainsi l’instruction Python `select_tel(client, 25137)` est associée à la requête SQL&nbsp;: `#!sql SELECT telephone FROM client WHERE ref_client = 25137;`

```python linenums="1"
def select_tel(client, ref_client):
    return client[...][...]
```

<div class="sl-steps" start="7" markdown>

1. Recopier et compléter la ligne 2 du code de la fonction `select_tel`.

    //// html | div.reponse
    Le téléphone est le 4^e^ élément (indice 3) de la liste associée au client&nbsp;:

    ```python linenums="2"
        return client[ref_client][3]
    ```
    ////

1. On considère le code de la fonction `select_tel` complétée. Ainsi l’exécution de l’instruction `select_tel(client, 25137)` renvoie le bon résultat `'0604030201'`. Mais l’exécution de l’instruction `select_tel(client, 1234)` provoque l’erreur ci-dessous&nbsp;:

    ```text
    KeyError: 1234
    ```

    Expliquer ce qui, concernant le dictionnaire `client`, est à l’origine de cette erreur et à quelle situation pour le magasin cela correspond.

    //// html | div.reponse
    `1234` n’est pas une clé du dictionnaire `client`&nbsp;: l’accès `client[1234]` lève une `KeyError`. Pour le magasin, cela correspond à une référence client qui n’existe pas&nbsp;: aucun client n’est enregistré avec ce numéro (client inconnu ou erreur de saisie).
    ////

1. Recopier le code de la fonction `select_tel` en proposant une modification pour que la fonction renvoie `None` plutôt que de provoquer une `KeyError` dans le cas où la situation précédente se présente.

    //// html | div.reponse
    ```python linenums="1"
    def select_tel(client, ref_client):
        if ref_client not in client:
            return None
        return client[ref_client][3]
    ```

    Remarque&nbsp;: dans l’extrait donné, la liste du client 25149 ne contient pas de téléphone&nbsp;; `select_tel(client, 25149)` provoquerait une `IndexError`.
    ////

</div>

On souhaite écrire le code de la fonction `nb_produits` qui prend comme paramètres&nbsp;:

* `vente`, un dictionnaire associé à la table `vente`&nbsp;;
* `ref_produit`, un entier associé à l’attribut `ref_produit` du dictionnaire associé à la table `vente`.

Cette fonction renvoie alors le nombre total de produits de cette référence vendus.

Par exemple pour connaître le nombre de «&nbsp;Marteau TAP&nbsp;» vendus, on écrit l’instruction&nbsp;: `nb_produits(vente, 85235)` où 85235 est le numéro identifiant le produit «&nbsp;Marteau TAP&nbsp;» et `vente` est le dictionnaire associé à la table `vente`.

<div class="sl-steps" start="10" markdown>

1. Écrire le code en Python de la fonction `nb_produits`.

    //// html | div.reponse
    Dans chaque vente, la référence du produit est à l’indice 1 et la quantité à l’indice 3&nbsp;:

    ```python linenums="1"
    def nb_produits(vente, ref_produit):
        total = 0
        for ref_vente in vente:
            if vente[ref_vente][1] == ref_produit:
                total = total + vente[ref_vente][3]
        return total
    ```
    ////

1. Dans cette question on considère que les tables de la base de données contiennent exactement ce qui est présenté dans les extraits en début d’exercice. On exécute la requête SQL&nbsp;: `#!sql DELETE FROM produit WHERE ref_produit = 89363;`. Celle-ci n’est pas exécutée et on obtient le message d’erreur `foreign key constraint failed`. Expliquer pourquoi il est nécessaire que la requête demandée ne soit pas exécutée et qu’elle affiche ce message d’erreur.

    //// html | div.reponse
    Le produit 89363 (niveau à bulle) est référencé par la vente 25632, via la clé étrangère `ref_produit`. Si on le supprimait, cette vente ferait référence à un produit qui n’existe plus&nbsp;: la base deviendrait incohérente. Le SGBD refuse donc la suppression pour garantir l’**intégrité référentielle**, et le signale par ce message.
    ////

</div>

On considère le code Python de la fonction associée `delete_prod` qui permet de supprimer un produit dont la référence est précisée. Cette fonction prend en paramètres&nbsp;:

* `produit`, un dictionnaire associé à la table `produit`&nbsp;;
* `ref_produit`, un entier correspondant à un attribut `ref_produit` de la table `produit`.

```python linenums="1"
def delete_prod(produit, vente, ref_produit):
    del produit[ref_produit]
```

<div class="sl-steps" start="12" markdown>

1. Réécrire le code de la fonction `delete_prod` en faisant toutes les modifications et ajouts nécessaires pour qu’à son appel, elle refuse la suppression du produit lorsqu’on rencontre la situation présentée à la question précédente.

    //// html | div.reponse
    On parcourt les ventes&nbsp;: si l’une d’elles fait référence au produit, on refuse la suppression.

    ```python linenums="1"
    def delete_prod(produit, vente, ref_produit):
        for ref_vente in vente:
            if vente[ref_vente][1] == ref_produit:
                print("foreign key constraint failed")
                return False
        if ref_produit in produit:
            del produit[ref_produit]
        return True
    ```

    La fonction renvoie `False` si la suppression est refusée et `True` sinon.
    ////

</div>


## Exercice 3 – Siteswap et jonglerie

*Cet exercice porte sur les structures de données, la programmation, les graphes.*

### Partie A

Le *siteswap* est une notation mathématique pour codifier les figures de jonglerie. Elle est aujourd’hui utilisée par des jongleurs et jongleuses dans le monde entier. Beaucoup de figures sont alors simplement désignées par leur siteswap, comme par exemple 441, 7531 ou encore 453.

On modélise le jonglage de la manière suivante&nbsp;: au lieu de calculer des trajectoires complexes, on considère simplement un rythme régulier sur lequel on jongle, et une balle est lancée à chacun de ses «&nbsp;temps&nbsp;».

Les lancers sont caractérisés par un nombre entier positif, représentant simplement le nombre de «&nbsp;temps&nbsp;» au bout duquel la balle revient dans la main du jongleur et peut être relancée.

À un instant donné, on peut représenter ce qu’on appelle un *état*, c’est-à-dire une sorte de photographie des balles «&nbsp;en l’air&nbsp;». On notera ces états sous forme de tableaux Python, contenant des 0 et des 1. Un 0 représente un espace vide et un 1 représente une balle.

Si on considère l’état `e1 = [1, 0, 0, 1, 1, 0]`&nbsp;: son premier élément, `e1[0]` vaut 1, et représente donc la balle prête à être relancée. Si `e1[0]` valait 0, aucune balle à relancer ne serait présente. Ensuite chaque `e1[i]` représente la présence ou non d’une balle qui atterrira dans la main de la jongleuse au bout de `i` temps.

![](assets/25-NSIJ2NC1-3.1.svg){ .center-img }
/// caption
Figure 1. Représentation de l’état `e1`
///

L’état `e1` ci-dessus représente donc un instant d’une figure à 3 balles, l’une est dans la main de la jongleuse, et deux autres balles sont plus haut, et retomberont dans la main dans respectivement 3 et 4 temps puisque `e1[3]` et `e1[4]` sont égaux à 1 et les autres à 0.

Comme l’indice maximal est de 5 dans le tableau, on dira que la hauteur maximale est 5.

Lorsque la jongleuse attrape la balle, elle va la relancer, dans un emplacement en l’air qui est «&nbsp;libre&nbsp;», car elle ne souhaite pas recevoir à un moment donné deux balles en même temps.

Dans l’exemple `e1 = [1, 0, 0, 1, 1, 0]`, la jongleuse peut effectuer un lancer de 1, un lancer de 2 ou un lancer de 5, car les emplacements `e1[1]`, `e1[2]` et `e1[5]` sont à 0, donc «&nbsp;libres&nbsp;». Elle ne peut pas lancer un 3 ou un 4.

![](assets/25-NSIJ2NC1-3.2.svg){ .center-img }
/// caption
Figure 2. Transitions possibles depuis l’état `e1`
///

Si le premier élément de l’état est à 0, cela signifie que la jongleuse n’a aucune balle dans sa main à cet instant. Elle ne peut donc pas lancer de balle, et on appellera ça, par convention, un lancer «&nbsp;0&nbsp;». Un lancer «&nbsp;0&nbsp;» n’est possible que dans cette situation.

<div class="sl-steps" markdown>

1. Si on se donne l’état `e2 = [1, 1, 0, 1, 0, 0]` indiquer quels sont les lancers possibles.

    //// html | div.reponse
    La main contient une balle et les emplacements libres sont d’indices 2, 4 et 5&nbsp;: les lancers possibles sont **2, 4 et 5**.
    ////

1. Même question pour l’état `e3 = [0, 1, 1, 0, 1]`.

    //// html | div.reponse
    `e3[0]` vaut 0&nbsp;: la main est vide, seul le lancer **0** est possible.
    ////

1. Recopier et compléter les lignes 4, 7 et 8 du code de la fonction `lancer_possible` ci-dessous. Elle prend en argument un tableau `etat` représentant un état et un entier `lancer`, et renvoie `True` si le lancer est possible, et `False` sinon.

    ```python linenums="1"
    def lancer_possible(etat, lancer):
        if lancer >= len(etat) or lancer < 0:
            return False
        if lancer == 0 and ...
            return False
        if lancer > 0:
            if etat[0] == 0 or ...
                ...
        return True
    ```

    //// html | div.reponse
    ```python linenums="4"
        if lancer == 0 and etat[0] == 1:
            return False
        if lancer > 0:
            if etat[0] == 0 or etat[lancer] == 1:
                return False
    ```

    Un lancer 0 est impossible si la main contient une balle&nbsp;; un lancer non nul est impossible si la main est vide ou si l’emplacement visé est déjà occupé.
    ////

</div>

Lorsqu’on lance une balle, elle vient se placer là où on l’a prévu, puis la gravité fait son effet et toutes les balles redescendent d’un cran.

Ainsi, si depuis l’état `e1 = [1, 0, 0, 1, 1, 0]` on lance un 2, on obtient l’état `[0, 0, 1, 1, 1, 0]` puis l’état `[0, 1, 1, 1, 0, 0]` après effet de la gravité&nbsp;:

![](assets/25-NSIJ2NC1-3.3.svg){ .center-img }
/// caption
Figure 3. État `e1`, puis lancer de 2, puis effet de la gravité
///

<div class="sl-steps" start="4" markdown>

1. Depuis l’état `e2 = [1, 1, 0, 1, 0, 0]`, on effectue un lancer de 5. Donner l’état qu’on obtient après le lancer et l’effet de la gravité.

    //// html | div.reponse
    Après le lancer&nbsp;: `[0, 1, 0, 1, 0, 1]`&nbsp;; après la gravité&nbsp;: **`[1, 0, 1, 0, 1, 0]`**.
    ////

</div>

On souhaite écrire une fonction `lancer_balle` qui prend en paramètres un état `etat` de jonglage (comme décrit ci-dessus) et un entier positif `lancer` qui représente un lancer. Elle ne doit pas modifier l’état passé en paramètre, mais doit renvoyer un nouvel état correspondant au résultat du lancer. On suppose sans le vérifier que le lancer est forcément valide.

<div class="sl-steps" start="5" markdown>

1. Recopier et compléter la ligne 4 du code de la fonction `lancer_balle` ci-dessous. On peut insérer plusieurs lignes si besoin.

    ```python linenums="1"
    def lancer_balle(etat, lancer):
        # copie de l'état pour ne pas le modifier
        nouvel_etat = [balle for balle in etat]
        ...
        return nouvel_etat
    ```

    //// html | div.reponse
    ```python linenums="1"
    def lancer_balle(etat, lancer):
        # copie de l'état pour ne pas le modifier
        nouvel_etat = [balle for balle in etat]
        # lancer : la balle quitte la main et va à la position lancer
        nouvel_etat[0] = 0
        if lancer > 0:
            nouvel_etat[lancer] = 1
        # gravité : toutes les balles descendent d'un cran
        for i in range(len(nouvel_etat) - 1):
            nouvel_etat[i] = nouvel_etat[i + 1]
        nouvel_etat[len(nouvel_etat) - 1] = 0
        return nouvel_etat
    ```
    ////

</div>

### Partie B

<div class="sl-steps" start="6" markdown>

1. Écrire une fonction `liste_lancers_possibles` qui prend en paramètre un état `etat` et qui renvoie une liste d’entiers correspondant à l’ensemble des lancers possibles à partir de cet état.

    Par exemple&nbsp;:

    ```pycon
    >>> liste_lancers_possibles(e1)
    [1, 2, 5]
    >>> liste_lancers_possibles([0, 1, 1, 1, 0])
    [0]
    ```

    //// html | div.reponse
    ```python linenums="1"
    def liste_lancers_possibles(etat):
        lancers = []
        for lancer in range(len(etat)):
            if lancer_possible(etat, lancer):
                lancers.append(lancer)
        return lancers
    ```
    ////

</div>

On souhaite maintenant générer toutes les suites de lancers possibles à partir d’un état donné, c’est-à-dire tous les lancers consécutifs qu’on peut faire à partir de cet état.

Par exemple, à partir de l’état `e1 = [1, 0, 0, 1, 1, 0]` on peut lancer un 1, un 2 ou un 5. Si on a lancé un 1 on obtient l’état `[1, 0, 1, 1, 0, 0]` (on rappelle que cet état est obtenu après le lancer et l’effet de gravité) et on peut lancer un 1, un 4 ou un 5. Et de même pour les états obtenus à partir de lancers 2 ou 5.

On peut alors calculer qu’à partir de `e1` on peut faire les séries de lancers de longueur 2 suivantes (notées sous forme de listes Python)&nbsp;: `[1, 1]`, `[1, 4]`, `[1, 5]`, `[2, 0]`, ou `[5, 0]`.

On aimerait obtenir tous les lancers possibles d’une longueur donnée à partir d’un état.

Pour cela on propose la méthode suivante&nbsp;:

* si la longueur demandée est 0, alors la seule séquence possible est la séquence vide&nbsp;;
* sinon, on calcule quels sont les lancers possibles à partir de cet état. Pour chacun de ces lancers, on va&nbsp;:
    * calculer le nouvel état obtenu&nbsp;;
    * chercher l’ensemble des séquences possibles à partir de ce nouvel état (d’une longueur un de moins)&nbsp;;
    * pour toutes ces séquences, on ajoutera le numéro du lancer au début et on la mettra dans une liste `s_possibles` à renvoyer au final.

Voici la fonction `calcule_sequences` partiellement écrite&nbsp;:

```python linenums="1"
def calcule_sequences(etat, n):
    """ etat est un état de jonglerie, n est un entier.
    Calcule et renvoie l'ensemble des siteswaps (listes
    d'entiers) de longueur n qu'on peut effectuer à
    partir de cet état."""
    if n == 0:
        return [[]]
    else:
        s_possibles = []
        l_lancers = ...
        for lancer in l_lancers:
            etat2 = ...
            s_etat2 = calcule_sequences(etat2, n-1)
            for ...
                s_possibles.append([lancer] + ...)
        return s_possibles
```

<div class="sl-steps" start="7" markdown>

1. Justifier qu’il s’agit d’une fonction récursive.

    //// html | div.reponse
    La fonction `calcule_sequences` s’appelle elle-même (ligne 13), avec le nouvel état et la longueur `n-1`.
    ////

1. Expliquer brièvement pourquoi elle se termine si `n` est un entier positif. On admet que les boucles `for` présentes sont bornées et donc terminent.

    //// html | div.reponse
    Chaque appel récursif se fait avec `n-1`&nbsp;: la valeur de `n` diminue strictement de 1 à chaque niveau. Partant d’un entier positif, elle finit par atteindre 0, qui est le cas de base (ligne 6) traité sans appel récursif. La profondeur des appels est donc au plus `n`, et comme les boucles terminent, la fonction termine.
    ////

1. Recopier et compléter les lignes 10, 12, 14 et 15 de cette fonction.

    //// html | div.reponse
    ```python linenums="10"
            l_lancers = liste_lancers_possibles(etat)
            for lancer in l_lancers:
                etat2 = lancer_balle(etat, lancer)
                s_etat2 = calcule_sequences(etat2, n-1)
                for sequence in s_etat2:
                    s_possibles.append([lancer] + sequence)
    ```

    On retrouve bien, pour `calcule_sequences(e1, 2)`, la liste `[[1, 1], [1, 4], [1, 5], [2, 0], [5, 0]]`.
    ////

</div>

### Partie C

Plutôt que de calculer l’ensemble des séquences possibles à partir d’un état donné, on préfère calculer d’un coup, dès le début, l’ensemble des états et des lancers possibles.

On représentera ces données par un graphe orienté, dont les sommets sont les états, et on a un arc d’un état `e` à un état `f` si le lancer `n` permet de passer de l’état `e` à l’état `f`. Dans ce cas on inscrit le `n` à proximité de l’arc entre `e` et `f` et on dit que c’est l’étiquette de l’arc.

On travaille donc avec un graphe orienté étiqueté.

Ce graphe est également appelé *automate des états*.

Voici par exemple l’automate des états des jonglages à deux balles, de hauteur maximale 4.

![](assets/25-NSIJ2NC1-3.4.svg){ .center-img }
/// caption
Figure 4. Ensemble des états et lancers, à deux balles et hauteur maximale 4
///

On a choisi de représenter les états par des chaînes de caractères&nbsp;: `'11000'` représente l’état `[1, 1, 0, 0, 0]` dans les parties précédentes.

On souhaite stocker ce graphe sous forme de dictionnaire de listes d’adjacences&nbsp;: les clés sont les états, et les valeurs sont des listes de tuples&nbsp;: le premier élément est un entier, le numéro du lancer possible, et le second est l’état qu’on obtient lorsqu’on applique ce lancer.

<div class="sl-steps" start="10" markdown>

1. Recopier et compléter le code Python permettant de représenter l’automate de la figure 4 dans une variable `automate`&nbsp;:

    ```python linenums="1"
    automate = { '11000': [(3, '10100'), (2, '11000'), (4, '10010')],
                 '01010': [(0, '10100')],
                 '10100': ...,
                 ...: [(0, '11000')],
                 ... : ...,
                 ... : ...}
    ```

    //// html | div.reponse
    ```python linenums="1"
    automate = { '11000': [(3, '10100'), (2, '11000'), (4, '10010')],
                 '01010': [(0, '10100')],
                 '10100': [(1, '11000'), (3, '01100'), (4, '01010')],
                 '01100': [(0, '11000')],
                 '10010': [(1, '10100'), (2, '01100'), (4, '00110')],
                 '00110': [(0, '01100')]}
    ```
    ////

1. Écrire le code de la fonction `lancer_balle_automate` qui prend en arguments un automate `automate` comme décrit plus haut, un état `etat` et un entier `lancer` représentant un lancer et qui renvoie l’état obtenu lorsqu’on lance `lancer` depuis l’état `etat`. On renvoie la chaîne vide si le lancer n’est pas possible.

    Par exemple, pour l’automate de la Figure 4&nbsp;:

    ```pycon
    >>> lancer_balle_automate(automate, '10010', 2)
    '01100'
    >>> lancer_balle_automate(automate, '11000', 1)
    ''
    ```

    //// html | div.reponse
    ```python linenums="1"
    def lancer_balle_automate(automate, etat, lancer):
        for (l, etat_suivant) in automate[etat]:
            if l == lancer:
                return etat_suivant
        return ''
    ```
    ////

</div>

Un siteswap est une suite de lancers qui correspond à un cycle dans l’automate&nbsp;: autrement dit cela correspond à des lancers qu’on peut répéter en boucle&nbsp;: c’est une «&nbsp;figure&nbsp;» de jonglage.

Par exemple dans le graphe de la Figure 4, la séquence 3, 1 est un siteswap&nbsp;: on part de l’état `'11000'` puis le lancer de 3 nous amène dans l’état `'10100'`, le lancer de 1 nous ramène dans l’état `'11000'` et on peut recommencer cette figure.

La séquence 1, 2, 3, 4, 0 est également un siteswap (partant de l’état `'10100'`, les lancers successifs sont possibles et on revient bien à l’état de départ).

La séquence 2 est également un siteswap (reste dans l’état `'11000'`).

On souhaite écrire une fonction `parcours_sequence_depart` qui prend en argument un automate, un état de départ, et une liste de lancers, et qui renvoie l’état dans lequel on arrive en suivant la séquence de lancers, ou bien `None` si l’un des lancers était impossible.

Par exemple&nbsp;:

```pycon
>>> parcours_sequence_depart(automate, '11000', [3, 1])
'11000'
>>> parcours_sequence_depart(automate, '10010', [4, 0])
'01100'
>>> parcours_sequence_depart(automate, '10100', [3, 4])
None
```

<div class="sl-steps" start="12" markdown>

1. Écrire le code de la fonction `parcours_sequence_depart`. On peut utiliser la fonction `lancer_balle_automate`.

    //// html | div.reponse
    ```python linenums="1"
    def parcours_sequence_depart(automate, depart, lancers):
        etat = depart
        for lancer in lancers:
            etat = lancer_balle_automate(automate, etat, lancer)
            if etat == '':
                return None
        return etat
    ```
    ////

</div>

Grâce à la fonction précédente, il est possible de vérifier qu’un siteswap est valide, c’est-à-dire qu’il existe un état à partir duquel réaliser la figure de jonglage.

On souhaite à présent écrire une fonction `departs_siteswap` qui prend en argument un automate et une liste de lancers (un potentiel siteswap), et renvoie la liste des états de l’automate qui valident le siteswap.

Par exemple&nbsp;:

```pycon
>>> departs_siteswap(automate, [1, 2, 3, 4, 0])
['10100']
>>> departs_siteswap(automate, [2, 1, 0])
[]
```

<div class="sl-steps" start="13" markdown>

1. Écrire la fonction `departs_siteswap`. On peut utiliser la fonction `parcours_sequence_depart`, et vérifier si le siteswap est possible à partir de chaque état de l’automate.

    //// html | div.reponse
    Un état valide le siteswap si la séquence de lancers est possible depuis cet état et y ramène&nbsp;:

    ```python linenums="1"
    def departs_siteswap(automate, lancers):
        departs = []
        for etat in automate:
            if parcours_sequence_depart(automate, etat, lancers) == etat:
                departs.append(etat)
        return departs
    ```
    ////

</div>
