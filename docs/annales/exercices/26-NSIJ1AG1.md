---
hide:
  - navigation
---

[:lucide-arrow-left: Retour aux sujets](../index.md#sujets-2026){ .retour }

# Sujet 2026 Antilles-Guyane Jour 1

/// html | div.pdf-links
[:lucide-file-down: Sujet complet](../pdfs/26-NSIJ1AG1.pdf){ download="26-NSIJ1AG1.pdf" }
[:lucide-file-down: Exercice 1](../pdfs/26-NSIJ1AG1-1.pdf){ download="26-NSIJ1AG1-1.pdf" }
[:lucide-file-down: Exercice 2](../pdfs/26-NSIJ1AG1-2.pdf){ download="26-NSIJ1AG1-2.pdf" }
[:lucide-file-down: Exercice 3](../pdfs/26-NSIJ1AG1-3.pdf){ download="26-NSIJ1AG1-3.pdf" }
///


## Exercice 1 – Réservations de pizzas

*Cet exercice porte sur le modèle relationnel, les systèmes de gestion de bases de données relationnelles et le langage SQL.*

Le restaurant Pizzayolo cherche à moderniser son système de réservation de pizzas et fait appel à un prestataire informatique qui lui propose d’utiliser un système de gestion de bases de données relationnelles.

<div class="sl-steps" markdown>

1. Donner deux avantages que peut apporter un système de gestion de bases de données par rapport à l’utilisation d’un simple tableur dans lequel on ajouterait chaque nouvelle commande sur une ligne.

    //// html | div.reponse
    Par exemple (deux suffisent)&nbsp;:

    * les données ne sont pas dupliquées (un client ou une pizza n’est décrit qu’une fois), ce qui évite les incohérences&nbsp;;
    * le SGBD garantit l’intégrité des données (clés primaires, clés étrangères, types)&nbsp;;
    * il gère les accès simultanés de plusieurs utilisateurs et les droits d’accès&nbsp;;
    * il permet des requêtes complexes et efficaces, même sur de grands volumes de données.
    ////

</div>

Le prestataire propose une base de données constituée de trois relations selon le schéma relationnel suivant, les clés primaires des tables étant soulignées.

> client (<u>id</u>&nbsp;: entier, nom&nbsp;: texte, prenom&nbsp;: texte)
>
> pizza (<u>num</u>&nbsp;: entier, couleur&nbsp;: texte, prix&nbsp;: flottant)
>
> commande (<u>code</u>&nbsp;: entier, id_client&nbsp;: entier, num_pizza&nbsp;: entier, date&nbsp;: texte, livraison&nbsp;: entier, paiement&nbsp;: entier)

Voici un extrait des tables `client`, `pizza` et `commande`&nbsp;:

<div class="center-table" markdown>
| id | nom | prenom |
|:---:|:---:|:---:|
| 103 | Esposito | Giulia |
| 106 | Panzini | Raffaele |
</div>
/// caption
Table `client`
///

<div class="center-table" markdown>
| num | couleur | prix |
|:---:|:---:|:---:|
| 1 | Rossa | 11.5 |
| 2 | Bianca | 11.5 |
| 3 | Nera | 12.5 |
| 4 | Bianca | 15.5 |
</div>
/// caption
Table `pizza`
///

<div class="center-table" markdown>
| code | id_client | num_pizza | date | livraison | paiement |
|:---:|:---:|:---:|:---:|:---:|:---:|
| 42362 | 103 | 2 | 2025-01-02 | 1 | 1 |
| 42363 | 103 | 3 | 2025-01-02 | 1 | 1 |
| 42364 | 106 | 1 | 2025-01-03 | 1 | 0 |
| 42365 | 103 | 1 | 2025-01-03 | 0 | 1 |
</div>
/// caption
Table `commande`
///

Chaque pizza commandée par un client donne lieu à une commande différente. Ainsi, un même client peut, par exemple, commander plusieurs pizzas le même jour&nbsp;: ceci se traduit dans la table par plusieurs commandes de codes différents. La pizza d’une commande peut avoir été livrée ou non&nbsp;: l’attribut `livraison` vaut 1 si la pizza a été livrée et 0 sinon. Le client peut avoir payé sa commande ou non&nbsp;: l’attribut `paiement` vaut 1 si la commande a été réglée et 0 sinon.

<div class="sl-steps" start="2" markdown>

2. Indiquer, en justifiant, s’il est possible d’avoir deux pizzas avec le même numéro de pizza, le même prix et avec une couleur de pizza différente.

    //// html | div.reponse
    Non&nbsp;: `num` est la clé primaire de la relation `pizza`, donc deux pizzas distinctes ont forcément des numéros différents, quels que soient leurs prix et leurs couleurs.
    ////

3. Donner un exemple de clé étrangère en précisant la relation à laquelle elle appartient ainsi que l’attribut et la relation qu’elle référence.

    //// html | div.reponse
    L’attribut `id_client` de la relation `commande` est une clé étrangère qui référence l’attribut `id` de la relation `client`.

    (De même, `num_pizza` de `commande` référence `num` de `pizza`.)
    ////

</div>

Dans cet exercice, on pourra utiliser les clauses du langage SQL pour&nbsp;:

* construire des requêtes d’interrogation à l’aide de `#!sql SELECT`, `#!sql FROM`, `#!sql WHERE` (avec les opérateurs logiques `#!sql AND`, `#!sql OR`), `#!sql JOIN ... ON`&nbsp;;
* construire des requêtes d’insertion et de mise à jour à l’aide de `#!sql UPDATE`, `#!sql INSERT`, `#!sql DELETE`&nbsp;;
* affiner les recherches à l’aide de `#!sql DISTINCT`, `#!sql ORDER BY`.

Les fonctions d’agrégation `#!sql COUNT(attribut)`, `#!sql AVG(attribut)`, `#!sql MAX(attribut)`, `#!sql MIN(attribut)` et `#!sql SUM(attribut)` renvoient, respectivement, le nombre, la moyenne, la plus grande, la plus petite et la somme des valeurs de l’attribut sélectionné.

Par exemple, la requête `#!sql SELECT MAX(prix) FROM pizza;` renvoie le prix de la pizza la plus chère et `#!sql SELECT SUM(livraison) FROM commande;` renvoie le nombre total de pizzas qui ont été livrées.

<div class="sl-steps" start="4" markdown>

4. Écrire le résultat renvoyé par la requête SQL suivante, en s’appuyant uniquement sur les extraits des tables fournis précédemment.

    ```sql
    SELECT prix FROM pizza WHERE couleur = 'Bianca';
    ```

    //// html | div.reponse
    /// html | div.center-table
    | prix |
    |:---:|
    | 11.5 |
    | 15.5 |
    ///
    ////

5. Écrire une requête SQL qui donne les couleurs des pizzas dont le prix est strictement supérieur à 15&nbsp;€.

    //// html | div.reponse
    ```sql
    SELECT couleur FROM pizza WHERE prix > 15;
    ```
    ////

6. Écrire une requête SQL qui donne les prénoms des clients qui n’ont pas payé une pizza qui leur a pourtant été livrée.

    //// html | div.reponse
    ```sql
    SELECT DISTINCT client.prenom
    FROM client
    JOIN commande ON commande.id_client = client.id
    WHERE commande.livraison = 1 AND commande.paiement = 0;
    ```

    Sur l’extrait, on obtient Raffaele.
    ////

7. Écrire une requête SQL qui donne le prix moyen de vente des pizzas commandées par un client de nom «&nbsp;Esposito&nbsp;».

    //// html | div.reponse
    ```sql
    SELECT AVG(pizza.prix)
    FROM commande
    JOIN pizza ON pizza.num = commande.num_pizza
    JOIN client ON client.id = commande.id_client
    WHERE client.nom = 'Esposito';
    ```

    Sur l’extrait&nbsp;: (11.5 + 12.5 + 11.5) / 3 ≈ 11.83.
    ////

</div>

La commande de code 42365 vient tout juste d’être livrée.

<div class="sl-steps" start="8" markdown>

8. Écrire une requête SQL qui permet de mettre à jour la base de données en conséquence.

    //// html | div.reponse
    ```sql
    UPDATE commande SET livraison = 1 WHERE code = 42365;
    ```
    ////

</div>

Le 3 janvier 2025, Emanuele Girasole, qui n’a jamais encore commandé dans ce restaurant, souhaite se faire livrer la pizza numéro 2.

<div class="sl-steps" start="9" markdown>

9. Écrire, dans le bon ordre, les requêtes SQL qui permettent de mettre à jour la base de données en conséquence. On suppose que l’identifiant client 107 et que le code de commande 42366 n’ont pas encore été attribués dans la base de données.

    //// html | div.reponse
    Il faut d’abord créer le client, puisque la commande le référence&nbsp;:

    ```sql
    INSERT INTO client VALUES (107, 'Girasole', 'Emanuele');
    INSERT INTO commande VALUES (42366, 107, 2, '2025-01-03', 0, 0);
    ```

    La pizza n’est encore ni livrée ni payée.
    ////

</div>

La gérante de la pizzéria décide de retirer de la vente la pizza d’identifiant 1 et exécute la requête suivante&nbsp;:

```sql
DELETE FROM pizza
WHERE num = 1;
```

<div class="sl-steps" start="10" markdown>

10. Indiquer le problème que peut poser l’exécution de cette requête.

    //// html | div.reponse
    Des commandes (42364 et 42365) référencent la pizza 1 par la clé étrangère `num_pizza`. La supprimer violerait la contrainte d’intégrité référentielle&nbsp;: le SGBD refuse la suppression (ou, s’il l’acceptait, ces commandes référenceraient une pizza qui n’existe plus et l’historique deviendrait incohérent).
    ////

</div>

La gérante aimerait que l’on ajoute dans la base de données un moyen de retrouver les ingrédients utilisés pour chaque pizza. Chaque pizza comporte divers ingrédients et un même ingrédient peut être utilisé sur plusieurs pizzas. Il est donc nécessaire de proposer un nouveau schéma relationnel en ajoutant deux relations&nbsp;: une table `ingredient` et une table `composition` qui permet de faire le lien entre les ingrédients et les pizzas.

<div class="sl-steps" start="11" markdown>

11. Écrire le schéma relationnel des deux nouvelles tables en indiquant clairement les clés primaires et les clés étrangères.

    //// html | div.reponse
    Clés primaires soulignées, clés étrangères précédées de #&nbsp;:

    > ingredient (<u>id_ingredient</u>&nbsp;: entier, nom&nbsp;: texte)
    >
    > composition (<u>#num_pizza&nbsp;: entier, #id_ingredient&nbsp;: entier</u>)

    `num_pizza` référence `pizza.num` et `id_ingredient` référence `ingredient.id_ingredient`. La clé primaire de `composition` est le couple, car une pizza a plusieurs ingrédients et un ingrédient est utilisé dans plusieurs pizzas.
    ////

</div>

Afin de pouvoir permettre à chaque client de consulter sur Internet l’historique de ses commandes, le prestataire propose de mettre la base de données sur un serveur accessible par des requêtes extérieures et non uniquement via le réseau interne utilisé par le restaurant.

<div class="sl-steps" start="12" markdown>

12. Indiquer les problèmes soulevés par cette démarche et les précautions à prendre pour y remédier.

    //// html | div.reponse
    **Problèmes&nbsp;:** la base contient des données personnelles (noms, commandes, paiements) qui deviennent exposées à des attaques (accès non autorisé, injection SQL, modification ou suppression de données)&nbsp;; le restaurant doit respecter le RGPD.

    **Précautions&nbsp;:**

    * ne pas exposer directement le SGBD&nbsp;: passer par une application web qui authentifie chaque client (identifiant et mot de passe) et ne lui montre que ses propres commandes&nbsp;;
    * donner à cette application des droits restreints (lecture seule sur les tables utiles)&nbsp;;
    * utiliser des requêtes préparées pour éviter les injections SQL&nbsp;;
    * chiffrer les échanges (HTTPS), protéger le serveur par un pare-feu, le maintenir à jour et faire des sauvegardes régulières.
    ////

</div>

## Exercice 2 – Plus longue sous-liste commune

*Cet exercice porte sur l’algorithmique et la programmation Python.*

La recherche d’une plus longue sous-liste commune à deux listes est un problème connu sous le nom de «&nbsp;Longest Common Subsequence&nbsp;» (LCS).

Les éléments d’une plus longue sous-liste commune sont des éléments communs aux deux listes initiales, où ils apparaissent dans le même ordre, mais pas nécessairement de façon contiguë. Ainsi, les listes `L_1 = [9, 3, 7, 5, 8]` et `L_2 = [9, 7, 8, 3, 7, 3]` ont notamment en commun les sous-listes `[]`, `[9]`, `[3]`, `[9, 7]`, `[9, 3, 7]` ou `[9, 7, 8]`. Les plus longues sous-listes communes à ces deux listes sont `[9, 3, 7]` et `[9, 7, 8]`, de longueur commune égale à 3.

En Python, il est possible d’obtenir la concaténée de deux valeurs de types `list` en utilisant `+`. Par exemple, `#!py [1, 2] + [3, 4]` s’évalue à `#!py [1, 2, 3, 4]` et `#!py [] + [1]` s’évalue à `#!py [1]`.

### Partie A

Dans cette partie, on s’attache à déterminer une LCS selon la stratégie de «&nbsp;recherche exhaustive&nbsp;». La première fonction implémentée construit toutes les sous-listes d’une liste passée en paramètre, en appliquant l’algorithme suivant&nbsp;:

```text
Fonction sous_listes(L: list, accumulateur: list[list])
         ->list[list]
Début
| Si L est vide alors
| | renvoyer l'accumulateur (initialement égal à [[]])
| Sinon
| | Extraire e le dernier élément de L
| | Créer L_t une liste temporaire vide
| | Ajouter dans L_t chaque sous-liste présente dans
| | l'accumulateur, après lui avoir ajouté, en tête, e
| | Renvoyer le résultat d'un nouvel appel à la fonction
| | avec pour paramètres
| | - la liste diminuée de cet élément e
| | - l'union des éléments de l'accumulateur et de la
| | liste temporaire
| FinSi
Fin
```

<div class="sl-steps" markdown>

1. Recopier et compléter le tableau suivant, en indiquant la valeur des paramètres lors des appels récursifs, pour un appel initial `sous_listes([9, 3, 7], [[]])`.

    /// html | div.center-table
    | Appel | liste | accumulateur |
    |:---:|:---:|:---:|
    | appel initial | `[9, 3, 7]` | `[[]]` |
    | 1^er^ sous-appel | `[9, 3]` | `[[], [7]]` |
    | 2^nd^ sous-appel | | |
    | dernier sous-appel | | |
    ///

    //// html | div.reponse
    /// html | div.center-table
    | Appel | liste | accumulateur |
    |:---:|:---:|:---:|
    | appel initial | `[9, 3, 7]` | `[[]]` |
    | 1^er^ sous-appel | `[9, 3]` | `[[], [7]]` |
    | 2^nd^ sous-appel | `[9]` | `[[], [7], [3], [3, 7]]` |
    | dernier sous-appel | `[]` | `[[], [7], [3], [3, 7], [9], [9, 7], [9, 3], [9, 3, 7]]` |
    ///

    Le dernier appel renvoie ses huit sous-listes.
    ////

</div>

La fonction suivante implémente l’algorithme étudié précédemment.

```python linenums="1"
def sous_listes(liste: list, accumulateur = [[]]):
    if len(liste) == 0:
        return accumulateur
    element = liste.pop()
    tmp = []
    for sous_liste in accumulateur:
        tmp.append(...)
    return sous_listes(...)
```

<div class="sl-steps" start="2" markdown>

2. Recopier et compléter les lignes 7 et 8 du code de la fonction `sous_listes`.

    //// html | div.reponse
    ```python linenums="7"
            tmp.append([element] + sous_liste)
        return sous_listes(liste, accumulateur + tmp)
    ```

    `liste.pop()` a déjà retiré `element` de `liste`.
    ////

</div>

On implémente la fonction `est_extraite` ci-dessous qui renvoie `#!py True` si une sous-liste peut être extraite d’une liste donnée et `#!py False` sinon.

```python linenums="1"
def est_extraite(sous_liste: list, liste: list):
    index_ss_liste, index_liste = 0, 0
    while index_ss_liste < len(sous_liste) and index_liste < len(liste):
        if sous_liste[index_ss_liste] == liste[index_liste]:
            index_ss_liste += 1
        index_liste += 1
    return index_ss_liste == len(sous_liste)
```

On implémente la fonction `lcs_force_brute` ci-dessous qui détermine une plus longue sous-liste commune à deux listes données et qui renvoie cette liste.

```python linenums="1"
def lcs_force_brute(liste_1: list, liste_2: list):
    tmp = sous_listes(liste_1)
    resultat, maxi = [], 0
    for element in tmp:
        if est_extraite(element, liste_2) and len(element) > maxi:
            resultat = element
            maxi = len(element)
    return resultat
```

<div class="sl-steps" start="3" markdown>

3. Expliquer pourquoi l’exécution de la fonction `lcs_force_brute` risque de prendre beaucoup de temps selon la longueur des listes passées en paramètre. Justifier.

    //// html | div.reponse
    Une liste de $m$ éléments possède $2^m$ sous-listes (chaque élément est pris ou non)&nbsp;: `sous_listes` construit les $2^m$ listes, puis on appelle `est_extraite` sur chacune, ce qui coûte jusqu’à $n$ comparaisons. Le coût est de l’ordre de $n \times 2^m$, **exponentiel**&nbsp;: chaque élément ajouté à `liste_1` double le temps de calcul (et la mémoire utilisée). Pour $m = 50$, on dépasse déjà $10^{15}$ sous-listes.
    ////

</div>

### Partie B

Soient $m$ et $n$ deux entiers naturels, $m'$ et $n'$ des entiers tels que $0 \leq m' < m$ et $0 \leq n' < n$. On suppose, dans cette partie, disposer d’une fonction `lcs` qui, pour deux listes quelconques `L_1` et `L_2`, de tailles respectives $m$ et $n$, et des entiers $m'$ et $n'$ passés en paramètres, renvoie une plus longue sous-liste commune à&nbsp;:

* la sous-liste de `L_1` constituée des $m'$ premiers éléments&nbsp;;
* et la sous-liste de `L_2` constituée des $n'$ premiers éléments.

Ainsi,

* `lcs([9, 3, 7, 5, 8], 0, [9, 7, 8, 3, 7, 3], 0)` est une plus longue sous-liste commune à deux listes vides, soit `[]`&nbsp;;
* `lcs([9, 3, 7, 5, 8], 3, [9, 7, 8, 3, 7, 3], 2)` est une plus longue sous-liste commune à `[9, 3, 7]` et `[9, 7]`, soit la sous-liste `[9, 7]`.

<div class="sl-steps" start="4" markdown>

4. Indiquer ce que renvoie l’appel suivant&nbsp;:

    ```python
    lcs([9, 3, 7, 5, 8], 1, [9, 7, 8, 3, 7, 3], 1)
    ```

    //// html | div.reponse
    On cherche une LCS de `[9]` et `[9]`&nbsp;: l’appel renvoie `#!py [9]`.
    ////

</div>

On suppose, dans cette question, que `L_1` et `L_2` sont des listes non vides dont les derniers éléments sont identiques&nbsp;: $m \geq 1$, $n \geq 1$, `L_1[m-1]` et `L_2[n-1]` égaux.

Exemple&nbsp;: $m = 5$, $n = 3$, `L_1 = [9, 3, 7, 5, 8]` et `L_2 = [9, 7, 8]`.

<div class="sl-steps" start="5" markdown>

5. Écrire la relation de récurrence pour obtenir une plus longue sous-liste commune aux deux listes `L_1` et `L_2` à partir du résultat de `lcs(L_1, m-1, L_2, n-1)`.

    //// html | div.reponse
    On ajoute le dernier élément commun à la fin d’une LCS des listes privées de leur dernier élément&nbsp;:

    ```python
    lcs(L_1, m, L_2, n) = lcs(L_1, m-1, L_2, n-1) + [L_1[m-1]]
    ```

    Sur l’exemple&nbsp;: `lcs(L_1, 4, L_2, 2)` vaut `[9, 7]`, d’où `[9, 7, 8]`.
    ////

</div>

A contrario, lorsque les derniers éléments des listes sont différents ($m \geq 1$, $n \geq 1$, `L_1[m-1]` et `L_2[n-1]` distincts), une plus longue sous-suite commune aux deux listes `L_1` et `L_2` s’obtient en choisissant une plus grande liste parmi les résultats de `lcs(L_1, m-1, L_2, n)` et `lcs(L_1, m, L_2, n-1)`.

Par exemple, avec $m = 5$, $n = 4$, `L_1 = [9, 3, 7, 5, 8]` et `L_2 = [9, 7, 8, 3]`, on compare les longueurs d’une LCS de `[9, 3, 7, 5]` et `L_2 = [9, 7, 8, 3]` (soit `[9, 7]`) et d’une LCS de `L_1 = [9, 3, 7, 5, 8]` et `[9, 7, 8]` (soit `[9, 7, 8]`), ce qui permet d’obtenir la LCS `[9, 7, 8]` pour `L_1` et `L_2`.

On implémente donc la fonction suivante qui prend en paramètres deux listes et qui renvoie une plus longue sous-liste commune&nbsp;:

```python linenums="1"
def lcs_top_down(liste_x: list, liste_y: list):
    def aux(liste_x, index_x, liste_y, index_y):
        if (index_x < 0) or (index_y < 0):
            return []
        if liste_x[index_x] == liste_y[index_y]:
            return aux(liste_x, index_x-1, liste_y, index_y-1) + [liste_x[index_x]]
        resultat_1 = aux(liste_x, index_x, liste_y, index_y-1)
        resultat_2 = aux(liste_x, index_x-1, liste_y, index_y)
        if len(resultat_1) >= len(resultat_2):
            return resultat_1
        return resultat_2
    return aux(liste_x, len(liste_x)-1, liste_y, len(liste_y)-1)
```

<div class="sl-steps" start="6" markdown>

6. Justifier que la fonction `aux` contenue dans la fonction `lcs_top_down` est récursive.

    //// html | div.reponse
    La fonction `aux` s’appelle elle-même (lignes 6, 7 et 8)&nbsp;; elle est donc récursive. Le cas de base (ligne 3) est atteint car chaque appel diminue `index_x`, `index_y` ou les deux.
    ////

7. Détailler le risque d’un tel choix dans la présente situation, lorsque les listes `L_1` et `L_2` sont très grandes.

    //// html | div.reponse
    * Lorsque les derniers éléments diffèrent, `aux` fait **deux** appels récursifs, qui recalculent de nombreuses fois les mêmes sous-problèmes `(index_x, index_y)`&nbsp;: le nombre d’appels peut croître exponentiellement et le temps d’exécution devenir prohibitif.
    * La profondeur de récursion peut atteindre $m + n$&nbsp;: pour de très grandes listes, on dépasse la limite de la pile d’appels de Python (environ 1000 appels), ce qui provoque une erreur `RecursionError`.
    ////

8. Proposer une solution pour éviter le problème évoqué à la question 7.

    //// html | div.reponse
    Utiliser la **programmation dynamique**&nbsp;: on mémorise le résultat de chaque sous-problème pour ne le calculer qu’une fois. Avec une mémoïsation&nbsp;:

    ```python
    def lcs_memo(liste_x, liste_y):
        memo = {}
        def aux(index_x, index_y):
            if index_x < 0 or index_y < 0:
                return []
            if (index_x, index_y) not in memo:
                if liste_x[index_x] == liste_y[index_y]:
                    memo[(index_x, index_y)] = aux(index_x-1, index_y-1) + [liste_x[index_x]]
                else:
                    r1 = aux(index_x, index_y-1)
                    r2 = aux(index_x-1, index_y)
                    memo[(index_x, index_y)] = r1 if len(r1) >= len(r2) else r2
            return memo[(index_x, index_y)]
        return aux(len(liste_x)-1, len(liste_y)-1)
    ```

    On fait ainsi au plus $m \times n$ calculs. Pour supprimer aussi le risque de dépassement de la pile, on peut remplir le tableau des résultats de façon itérative («&nbsp;de bas en haut&nbsp;»)&nbsp;: `t[i][j]` contient une LCS des `i` premiers éléments de `liste_x` et des `j` premiers éléments de `liste_y`, calculée à partir de `t[i-1][j-1]`, `t[i-1][j]` et `t[i][j-1]`.
    ////

</div>

## Exercice 3 – Communication sécurisée Alice–Bob

*Cet exercice porte sur les protocoles de routage, la sécurisation des communications et la programmation orientée objet.*

Bob, un particulier, souhaite communiquer de façon sécurisée avec un serveur web qui héberge un site dont le nom de domaine est alice.fr.

Dans tout l’exercice, pour plus de simplicité d’écriture, on appelle Bob le navigateur et Alice le serveur web.

### Partie A

On donne ci-après le réseau entre Alice et Bob. Le coût d’une liaison est marqué à côté de chaque arête.

![](assets/26-NSIJ1AG1-3.1.svg){ .center-img }
/// caption
Figure 1. Schéma du réseau.
///

La première fois que l’URL http://alice.fr est saisie dans la barre d’adresse de Bob, ce dernier envoie tout d’abord une première requête au serveur DNS afin d’obtenir l’adresse IP d’Alice avant de pouvoir envoyer une requête à Alice.

Le protocole RIP est un protocole de routage qui minimise le nombre de routeurs par lesquels les paquets transitent.

<div class="sl-steps" markdown>

1. Donner, en utilisant le protocole RIP, le chemin que les paquets emprunteront afin qu’une requête de Bob parvienne au serveur DNS. On ne fera apparaître que les routeurs traversés.

    //// html | div.reponse
    R1 → R2 → R3 → R8 (4 routeurs, c’est le minimum).
    ////

</div>

Le protocole OSPF est un protocole de routage qui minimise le coût du transit des paquets.

<div class="sl-steps" start="2" markdown>

2. On suppose que Bob a l’adresse IP d’Alice. Donner, en utilisant le protocole OSPF, le chemin que les paquets emprunteront afin qu’une requête de Bob parvienne à Alice. On ne fera apparaître que les routeurs traversés.

    //// html | div.reponse
    R1 → R2 → R3 → R7 → R6 → R4 → R5.

    La liaison directe R2–R4 coûte 10&nbsp;: il vaut mieux faire le détour par R3, R7 et R6.
    ////

3. Donner le coût du chemin identifié dans la question 2.

    //// html | div.reponse
    1 + 1 + 0,1 + 0,1 + 0,01 + 1 = **3,21**.

    (Par comparaison&nbsp;: R1 → R2 → R3 → R6 → R4 → R5 coûte 4,01 et R1 → R2 → R4 → R5 coûte 12.)
    ////

4. Expliquer ce qui se passerait si le routeur R3 tombe en panne. On n’attend pas l’écriture des tables de routage.

    //// html | div.reponse
    Les routeurs voisins détectent que R3 ne répond plus et le protocole OSPF recalcule les routes. Depuis R2, la seule possibilité restante est la liaison R2–R4&nbsp;: les paquets suivent R1 → R2 → R4 → R5, de coût 12. La communication reste possible, mais par un chemin plus coûteux.
    ////

5. Indiquer un protocole permettant à un navigateur et un serveur web de communiquer en chiffrant leurs données.

    //// html | div.reponse
    Le protocole **HTTPS** (HTTP sécurisé par TLS).
    ////

</div>

Bob et Alice souhaitent communiquer de façon sécurisée.

Bob génère une clé symétrique qu’il doit transmettre à Alice. Bob et Alice possèdent alors cette même clé symétrique.

<div class="sl-steps" start="6" markdown>

6. Expliquer le rôle qu’aura cette clé symétrique dans leur communication.

    //// html | div.reponse
    Elle sert à chiffrer et à déchiffrer tous les messages échangés&nbsp;: l’émetteur chiffre avec la clé, le destinataire déchiffre avec la même clé. Un tiers qui intercepte les messages sans posséder la clé ne peut pas les lire. Le chiffrement symétrique est rapide, il est donc adapté à toute la suite des échanges.
    ////

</div>

Bob doit transmettre la clé symétrique qu’il a générée à Alice sans qu’un tiers puisse l’intercepter et l’utiliser pour les espionner. Pour cela, Alice génère un couple de clés composé d’une clé publique et d’une clé privée.

<div class="sl-steps" start="7" markdown>

7. Expliquer comment Alice et Bob vont utiliser cette clé publique et cette clé privée afin que Bob puisse transmettre de façon sécurisée sa clé symétrique à Alice. On ne parlera, dans cette question, ni de signature ni de certificat.

    //// html | div.reponse
    * Alice envoie sa clé publique à Bob (elle peut être connue de tous) et garde sa clé privée secrète.
    * Bob chiffre la clé symétrique avec la clé publique d’Alice et envoie le résultat.
    * Seule la clé privée d’Alice permet de déchiffrer ce message&nbsp;: Alice récupère la clé symétrique, et un tiers qui intercepte le message ne peut pas la retrouver.
    ////

</div>

Lorsqu’Alice reçoit la clé symétrique chiffrée censée provenir de Bob, elle veut avoir la certitude que c’est bien Bob qui la lui a envoyée.

Pour cela, Bob utilise un système de signature digitale basé sur un couple (clé privée, clé publique) et dans lequel seule la clé privée permet de chiffrer et la clé publique permet de déchiffrer. On parle alors de signer plutôt que de chiffrer, et de signature plutôt que de chiffrement. Bob procède alors de la façon suivante&nbsp;:

* il envoie sa clé publique à Alice&nbsp;;
* il crée un résumé, appelé condensé, des données de la clé symétrique qu’il veut transmettre à Alice. Il est alors possible de comparer le résumé et la clé pour voir s’ils correspondent bien l’un à l’autre&nbsp;;
* il signe ce condensé en utilisant sa propre clé privée&nbsp;;
* il transmet à Alice l’ensemble composé de la clé symétrique et de la signature, après l’avoir comme précédemment chiffré grâce à la clé publique transmise par Alice.

<div class="sl-steps" start="8" markdown>

8. Expliquer pourquoi Alice est la seule à pouvoir accéder à la clé symétrique et peut avoir la certitude que c’est bien Bob qui la lui a envoyée.

    //// html | div.reponse
    * **Confidentialité&nbsp;:** l’ensemble est chiffré avec la clé publique d’Alice&nbsp;; seule sa clé privée, qu’elle est seule à posséder, permet de le déchiffrer.
    * **Authenticité&nbsp;:** après déchiffrement, Alice déchiffre la signature avec la clé publique de Bob et obtient un condensé. Elle calcule elle-même le condensé de la clé symétrique reçue et compare. S’ils correspondent, la signature a forcément été produite avec la clé privée de Bob, que lui seul possède&nbsp;: c’est bien Bob qui a envoyé la clé, et elle n’a pas été modifiée en chemin.

    (Il faut toutefois qu’Alice soit sûre que la clé publique reçue est bien celle de Bob&nbsp;: c’est le rôle des certificats.)
    ////

</div>

### Partie B

Dans cette partie, on se propose de coder, dans un module que l’on nommera `outils`, quelques fonctions qui serviront pour la suite de l’exercice.

<div class="sl-steps" start="9" markdown>

9. Écrire le code d’une fonction `somme` qui prend en paramètre un tableau (type `list` en Python) d’entiers et renvoie la somme des éléments de ce tableau.

    Exemple&nbsp;:

    ```pycon
    >>> somme([1, 3, 5, 7, 9])
    25
    ```

    //// html | div.reponse
    ```python
    def somme(tab):
        s = 0
        for x in tab:
            s = s + x
        return s
    ```
    ////

10. Écrire le code d’une fonction `permuter` qui&nbsp;:

    * prend en paramètres un tableau `tab` (type `list` en Python) et deux entiers `i` et `j`&nbsp;;
    * modifie le tableau `tab` en permutant ses éléments d’indices `i` et `j`.

    Exemple&nbsp;:

    ```pycon
    >>> liste = [1, 3, 5, 7, 9]
    >>> permuter(liste, 1, 3)
    >>> liste
    [1, 7, 5, 3, 9]
    ```

    //// html | div.reponse
    ```python
    def permuter(tab, i, j):
        tmp = tab[i]
        tab[i] = tab[j]
        tab[j] = tmp
    ```
    ////

11. Recopier et compléter la ligne 3 du code ci-après de la fonction `inverser` qui modifie le tableau passé en paramètre en inversant l’ordre de ses éléments.

    ```python linenums="1"
    def inverser(tab):
        for i in range(len(tab) // 2):
            permuter(...)
    ```

    //// html | div.reponse
    ```python linenums="3"
            permuter(tab, i, len(tab) - 1 - i)
    ```

    On échange le premier et le dernier, le deuxième et l’avant-dernier, etc.
    ////

</div>

On appelle sac un tableau (type `list` en Python) de 8 éléments entiers construit de la manière suivante.

* Le premier élément du sac est un entier choisi au hasard entre 1 et 5 tous deux inclus.
* Pour ajouter un nouvel entier au sac&nbsp;:
    * on calcule la somme `S` de tous les éléments du sac&nbsp;;
    * on choisit au hasard un entier entre `S+1` et `2*S` tous deux inclus&nbsp;;
    * on ajoute cet entier dans le sac à la suite des précédents.
* Une fois que le sac contient ses huit entiers, on inverse l’ordre de ses éléments afin que le premier élément du sac soit le plus grand.

On rappelle que la fonction `randint(a, b)` du module `random` renvoie un nombre entier choisi aléatoirement entre `a` et `b` tous deux inclus.

<div class="sl-steps" start="12" markdown>

12. Recopier et compléter les lignes 7 à 13 du code ci-après de la fonction `generer_sac`.

    ```python linenums="1"
    from random import randint
    def generer_sac():
        '''
        renvoie un sac (8 entiers)
        : return (list) un sac
        '''
        sac = ...
        for i in range(7):
            s = ...
            nouvel_entier = ...
            sac.append(nouvel_entier)
        ...
        return sac
    ```

    //// html | div.reponse
    ```python linenums="7"
        sac = [randint(1, 5)]
        for i in range(7):
            s = somme(sac)
            nouvel_entier = randint(s + 1, 2 * s)
            sac.append(nouvel_entier)
        inverser(sac)
        return sac
    ```
    ////

</div>

### Partie C

Dans cette partie, on code une classe `Cle_symetrique` qui permet d’instancier une clé (sac) qui permet de chiffrer un octet en calculant un nombre entier et qui permet de déchiffrer un nombre entier en retrouvant l’octet d’origine.

Un octet est représenté par un tableau (type `list` en Python) dont les éléments sont les huit bits de l’octet.

Par exemple, le tableau `#!py [1, 0, 1, 1, 1, 1, 0, 1]` représente l’octet `10111101`.

Cette classe est initialisée avec un unique attribut `sac` qui est un tableau renvoyé par la fonction `generer_sac` du module `outils`.

Afin de chiffrer un octet, on multiplie chaque bit d’indice `i` dans le tableau qui le représente par l’entier d’indice `i` du sac de l’instance de `Cle_symetrique` puis on renvoie la somme de tous les produits obtenus. Le chiffrement d’un octet est donc un entier.

Par exemple, si la clé est `#!py [568, 205, 71, 32, 10, 6, 2, 1]`, on peut chiffrer `#!py [1, 0, 1, 1, 1, 1, 0, 1]` par $568 \times 1 + 205 \times 0 + 71 \times 1 + 32 \times 1 + 10 \times 1 + 6 \times 1 + 2 \times 0 + 1 \times 1 = 688$.

<div class="sl-steps" start="13" markdown>

13. Recopier et compléter la ligne 4 du code de la classe `Cle_symetrique` ci-après.

    ```python linenums="1"
    import outils
    class Cle_symetrique():
        def __init__(self):
            ... = ...
    ```

    //// html | div.reponse
    ```python linenums="4"
            self.sac = outils.generer_sac()
    ```
    ////

14. Recopier et compléter les lignes 8 à 11 du code de la méthode `chiffrer` ci-après.

    ```python linenums="1"
    def chiffrer(self, octet):
        '''
        renvoie le chiffrement de octet
        : paramètre octet (list) un tableau de huit 0 ou 1
        : return (int)
        '''
        tab_produits = []
        for i in range(...):
            produit = ... * ...
            tab_produits.append(produit)
        s = ...
        return s
    ```

    //// html | div.reponse
    ```python linenums="8"
        for i in range(8):
            produit = octet[i] * self.sac[i]
            tab_produits.append(produit)
        s = outils.somme(tab_produits)
    ```
    ////

</div>

Afin de déchiffrer un entier et de retrouver l’octet auquel il correspond, on utilise la méthode `dechiffrer` ci-après.

Pour chaque indice `i` allant de 0 à 7 tous deux inclus&nbsp;:

* si l’entier à déchiffrer est supérieur ou égal à l’entier d’indice `i` du sac de l’instance de `Cle_symetrique` alors&nbsp;:
    * le bit d’indice `i` vaut 1&nbsp;;
    * on soustrait à l’entier à déchiffrer l’entier d’indice `i` du sac.
* sinon le bit d’indice `i` vaut 0.

<div class="sl-steps" start="15" markdown>

15. Justifier qu’avec la méthode `dechiffrer`, le déchiffrement du nombre 688 est `#!py [1, 0, 1, 1, 1, 1, 0, 1]`.

    //// html | div.reponse
    Avec le sac `#!py [568, 205, 71, 32, 10, 6, 2, 1]`&nbsp;:

    /// html | div.center-table
    | i | entier | sac[i] | bit | reste |
    |:---:|:---:|:---:|:---:|:---:|
    | 0 | 688 | 568 | 1 | 120 |
    | 1 | 120 | 205 | 0 | 120 |
    | 2 | 120 | 71 | 1 | 49 |
    | 3 | 49 | 32 | 1 | 17 |
    | 4 | 17 | 10 | 1 | 7 |
    | 5 | 7 | 6 | 1 | 1 |
    | 6 | 1 | 2 | 0 | 1 |
    | 7 | 1 | 1 | 1 | 0 |
    ///

    On obtient bien `#!py [1, 0, 1, 1, 1, 1, 0, 1]`. Cela fonctionne parce que chaque élément du sac est strictement supérieur à la somme des suivants&nbsp;: un élément ne peut pas être «&nbsp;remplacé&nbsp;» par des éléments plus petits.
    ////

16. Écrire le code de la méthode `dechiffrer` de la classe `Cle_symetrique` qui prend en paramètre un entier à déchiffrer et renvoie un tableau représentant l’octet correspondant à cet entier.

    Exemple&nbsp;:

    ```pycon
    >>> ma_cle = Cle_symetrique()
    >>> ma_cle.sac
    [568, 205, 71, 32, 10, 6, 2, 1]
    >>> ma_cle.dechiffrer(688)
    [1, 0, 1, 1, 1, 1, 0, 1]
    ```

    //// html | div.reponse
    ```python
    def dechiffrer(self, entier):
        octet = []
        for i in range(8):
            if entier >= self.sac[i]:
                octet.append(1)
                entier = entier - self.sac[i]
            else:
                octet.append(0)
        return octet
    ```
    ////

</div>
