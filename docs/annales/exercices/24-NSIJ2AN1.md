---
hide:
  - navigation
---

[:lucide-arrow-left: Retour aux sujets](../index.md#sujets-2024){ .retour }

# Sujet 2024 Amérique du Nord Jour 2

/// html | div.pdf-links
[:lucide-file-down: Sujet complet](../pdfs/24-NSIJ2AN1.pdf){ download="24-NSIJ2AN1.pdf" }
[:lucide-file-down: Exercice 1](../pdfs/24-NSIJ2AN1-1.pdf){ download="24-NSIJ2AN1-1.pdf" }
[:lucide-file-down: Exercice 2](../pdfs/24-NSIJ2AN1-2.pdf){ download="24-NSIJ2AN1-2.pdf" }
[:lucide-file-down: Exercice 3](../pdfs/24-NSIJ2AN1-3.pdf){ download="24-NSIJ2AN1-3.pdf" }
///


## Exercice 1 – Tri de Stooge

*Cet exercice porte sur les algorithmes de tri et la programmation en Python.*

On se propose dans cet exercice de se pencher sur un algorithme pour trier un tableau appelé le tri de Stooge.

Pour trier les éléments situés entre les indices `i` et `j`, où `i < j`, dans un tableau `t` par ce tri, on procède ainsi&nbsp;:

* si les éléments d’indice `i` et `j` sont mal placés, on les échange&nbsp;;
* si il y a au moins trois éléments entre les indices `i` et `j`
    * on trie les deux premiers tiers du tableau avec cette méthode&nbsp;;
    * on trie les deux derniers tiers du tableau avec cette méthode&nbsp;;
    * on trie à nouveau les deux premiers tiers du tableau avec cette méthode.

Pour réaliser ce découpage en tiers, on considère l’entier `k` défini par l’expression `(j – i + 1) // 3`, et on considère les indices intermédiaires `i+k` et `j-k`.

![](assets/24-NSIJ2AN1-1.1.svg){ .center-img }

Voici le code partiel de l’algorithme du tri de Stooge en Python qui trie donc les éléments d’un tableau par ordre croissant.

```python linenums="1"
def triStooge(tab, i, j):
    if tab[i] > tab[j]:
        echange(tab, i, j)
    if (j - i) > 1:
        k = (j - i + 1)//3
        triStooge(...)
        triStooge(...)
        triStooge(...)
```

<div class="sl-steps" markdown>

1. Écrire la fonction `echange(tab, i, j)` qui prend en arguments une liste Python `tab` et deux indices `i`, `j`, et réalise sur place l’échange des valeurs dans `tab` à ces indices. La fonction ne renvoie rien.

    //// html | div.reponse
    ```python
    def echange(tab, i, j):
        temp = tab[i]
        tab[i] = tab[j]
        tab[j] = temp
    ```
    ////

1. Finaliser le programme précédent en complétant les lignes 6, 7 et 8 sur votre copie.

    //// html | div.reponse
    ```python linenums="6"
            triStooge(tab, i, j - k)
            triStooge(tab, i + k, j)
            triStooge(tab, i, j - k)
    ```
    ////

1. Indiquer en le justifiant si cet algorithme est itératif ou récursif.

    //// html | div.reponse
    Il est **récursif**&nbsp;: la fonction `triStooge` s’appelle elle-même (trois fois), sur des portions plus petites du tableau.
    ////

</div>

Soit l’appel `triStooge(A, 0, 5)` avec `A = [5, 6, 4, 2, 3, 1]`.

<div class="sl-steps" start="4" markdown>

1. Déterminer la valeur numérique prise par `k` lors de ce premier appel. Une justification est attendue.

    //// html | div.reponse
    $k = (5 - 0 + 1) \mathbin{//} 3 = 6 \mathbin{//} 3 = 2$.
    ////

</div>

La figure ci-dessous présente l’arbre (incomplet) des appels récursifs effectués depuis l’appel `triStooge(A, 0, 5)`.

![](assets/24-NSIJ2AN1-1.2.svg){ .center-img }
/// caption
Figure 1. Arbre des appels récursifs pour triStooge(A, 0, 5)
///

<div class="sl-steps" start="5" markdown>

1. Dénombrer le nombre d’appels récursifs effectués lors du tri sans compter l’appel initial.

    //// html | div.reponse
    3 appels au premier niveau, $3 \times 3 = 9$ au deuxième, et $9 \times 3 = 27$ au troisième. Ces derniers portent sur deux éléments (`j - i = 1`) et ne font plus d’appel. Au total&nbsp;: $3 + 9 + 27 = 39$ appels récursifs.
    ////

1. Déterminer les appels effectués dans les cases 1, 2 et 3 de cet arbre des appels récursifs.

    //// html | div.reponse
    * Case 1&nbsp;: pour `triStooge(A,0,3)`, $k = 4 \mathbin{//} 3 = 1$&nbsp;; le deuxième appel est `triStooge(A,1,3)`.
    * Case 2&nbsp;: pour `triStooge(A,2,4)`, $k = 1$&nbsp;; le premier appel est `triStooge(A,2,3)`.
    * Case 3&nbsp;: le troisième appel de la racine trie à nouveau les deux premiers tiers&nbsp;: `triStooge(A,0,3)`.

    ![](assets/24-NSIJ2AN1-1.2C.svg){ .center-img }
    ////

1. Dans cette question, `A = [5, 4, 6, 2]`. Recopier le tableau ci-dessous et le compléter (remplacer les ??).

    /// html | div.center-table
    | Appel              | Valeur de A avant l’appel | Valeur de A après l’appel |
    |:-------------------|:--------------------------|:--------------------------|
    | `triStooge(A,0,3)` | `[5, 6, 4, 2]`            | ??                        |
    | ??                 | `[2, 6, 4, 5]`            | ??                        |
    | `triStooge(A,1,3)` | `[2, 4, 6, 5]`            | ??                        |
    | ??                 | `[2, 4, 5, 6]`            | `[2, 4, 5, 6]`            |
    ///

    //// html | div.reponse
    Le tableau correspond à `A = [5, 6, 4, 2]` (et non `[5, 4, 6, 2]` comme l’écrit l’énoncé). Pour `triStooge(A,0,3)`, on échange d’abord 5 et 2, puis $k = 1$&nbsp;: les appels sont `(0,2)`, `(1,3)`, `(0,2)`.

    /// html | div.center-table
    | Appel              | Valeur de A avant l’appel | Valeur de A après l’appel |
    |:-------------------|:--------------------------|:--------------------------|
    | `triStooge(A,0,3)` | `[5, 6, 4, 2]`            | `[2, 4, 5, 6]`            |
    | `triStooge(A,0,2)` | `[2, 6, 4, 5]`            | `[2, 4, 6, 5]`            |
    | `triStooge(A,1,3)` | `[2, 4, 6, 5]`            | `[2, 4, 5, 6]`            |
    | `triStooge(A,0,2)` | `[2, 4, 5, 6]`            | `[2, 4, 5, 6]`            |
    ///
    ////

</div>

On montre que le coût en temps dans le pire des cas de l’algorithme de Stooge est de l’ordre de $n^e$, avec $e$ environ égal à $\dfrac{8}{3}$.

<div class="sl-steps" start="8" markdown>

1. Donner un algorithme de tri dont le coût est strictement meilleur.

    //// html | div.reponse
    Le **tri fusion**, de coût $n \log_2 n$ dans le pire des cas. Même le tri par insertion ou le tri par sélection, de coût quadratique ($n^2$), font mieux que $n^{8/3}$.
    ////

</div>

## Exercice 2 – Pharmacie

*Cet exercice porte sur le langage SQL et les bases de données.*

Un pharmacien nouvellement installé décide de créer son propre système de gestion des médicaments qu’il délivre à ses clients.

Pour sa base de données relationnelle, il a déjà élaboré la première relation à l’aide des données indiquées sur les cartes vitales de ses deux premiers clients&nbsp;:

```text
client (id_client : INT, nom_client : VARCHAR(30),
        prenom_client : VARCHAR(30), num_secu_sociale : VARCHAR(15))
```

<div class="center-table" markdown>

| id_client | nom_client | prenom_client | num_secu_sociale |
|:---------:|:----------:|:-------------:|:----------------:|
| 1         | Martin     | Sophie        | 202103812326129  |
| 2         | Dufour     | Marc          | 105073817009595  |

</div>
/// caption
client
///

<div class="sl-steps" markdown>

1. Écrire le résultat de l’exécution de la requête SQL suivante&nbsp;:

    ```sql
    SELECT nom_client, prenom_client
    FROM client
    ORDER BY nom_client;
    ```

    //// html | div.reponse
    Les clients triés par ordre alphabétique du nom&nbsp;:

    /// html | div.center-table
    | nom_client | prenom_client |
    |:----------:|:-------------:|
    | Dufour     | Marc          |
    | Martin     | Sophie        |
    ///
    ////

</div>

Pour écrire la relation `medicament`, il doit utiliser les informations fournies par la notice des médicaments. En voici une ci-dessous&nbsp;:

> **Paracétamol 1 Gramme CP**
>
> Qu’est-ce que Paracétamol 1 gramme CP et dans quel cas est-il utilisé&nbsp;?
> Paracétamol 1 gramme CP est un antalgique (calme la douleur)
>
> Que contient un comprimé de Paracétamol 1 gramme CP&nbsp;?
> La substance active est le paracétamol&nbsp;: 1 gramme pour un comprimé.
>
> Sous quelle forme se présente Paracétamol 1 gramme CP&nbsp;?
> Ce médicament se présente sous la forme de comprimé. Chaque boite contient 8 comprimés.

/// caption
Figure 1. Informations extraites de la notice du médicament Paracétamol 1 gramme CP.
///

La relation `medicament` suivante a été obtenue à l’aide de ces notices&nbsp;:

```text
medicament (id_medic : INT, nom_medic : VARCHAR(30),
            categorie : VARCHAR(20), conditionnement : INT,
            quantite : INT, prix : FLOAT)
```

La table des médicaments de son officine est présentée ci-dessous.

<div class="center-table" markdown>

| id_medic | nom_medic                   | categorie    | conditionnement | quantite | prix |
|:--------:|:----------------------------|:------------:|:---------------:|:--------:|:----:|
| 1        | Paracétamol 1 gramme CP     | antalgique   | 8               | 50       | 3,50 |
| 2        | Acide acétylsalicylique     | antalgique   | 8               | 20       | 2,30 |
| 3        | Gel hydroalcoolique 100 ml  | désinfectant | 1               | 300      | 2,30 |
| 4        | Acide ascorbique            | vitamine     | 10              | 450      | 5,50 |

</div>
/// caption
medicament
///

<div class="sl-steps" start="2" markdown>

1. Écrire une requête SQL permettant d’afficher les noms de tous les médicaments dont le prix est strictement inférieur à 3 euros.

    //// html | div.reponse
    ```sql
    SELECT nom_medic
    FROM medicament
    WHERE prix < 3;
    ```
    ////

</div>

Madame Martin présente au pharmacien une nouvelle ordonnance&nbsp;:

> CENTRE MEDICAL
>
> Dr Louis FARTI — Grenoble, le 13 décembre 2023
>
> Mme Sophie MARTIN
>
> \- Paracétamol 1 gramme CP (boite de 8)
> Prendre, par voie orale, 1 comprimé par prise, à renouveler en cas de besoin au bout de 4 heures minimum, avec au maximum 3 comprimés par jour, pendant 2 jours.
>
> \- Acide ascorbique (vitamine C) 500 mg comprimé effervescent (boite de 10)
> Un comprimé par jour pendant 4 semaines.

/// caption
Figure 2. Ordonnance de Madame Sophie Martin.
///

Il saisit les informations de cette ordonnance dans la relation `ordonnance`, chaque médicament prescrit correspondant à un enregistrement dans la table ci-dessous.

<div class="center-table" markdown>

| id_ordo | id_client | date_ordo  | id_medic | nb_boites |
|:-------:|:---------:|:----------:|:--------:|:---------:|
| 6       | 2         | 2023-11-29 | 2        | 2         |
| 7       | 1         | 2023-12-13 | 1        | …         |
| 8       | 1         | 2023-12-13 | 4        | …         |

</div>
/// caption
ordonnance
///

<div class="sl-steps" start="3" markdown>

1. Ecrire une requête SQL permettant d’ajouter les informations de la carte vitale de sa troisième cliente présentée ci-dessous&nbsp;:

    > **Carte Vitale** (carte d’assurance maladie, spécimen) — émise le 01/01/2007
    > NATHALIE DURAND
    > 2 69 05 49 588 157 80

    /// caption
    Figure 3. Image de la carte vitale extraite de la page wikipédia (d’après https://fr.wikipedia.org/wiki/Carte_Vitale)
    ///

    //// html | div.reponse
    ```sql
    INSERT INTO client
    VALUES (3, 'Durand', 'Nathalie', '269054958815780');
    ```

    Le numéro de sécurité sociale est une chaîne de 15 caractères, écrite sans les espaces.
    ////

1. Donner les attributs qui doivent être déclarés comme clés étrangères de la relation `ordonnance` et en préciser l’utilité.

    //// html | div.reponse
    * `id_client`, qui référence `client.id_client`&nbsp;;
    * `id_medic`, qui référence `medicament.id_medic`.

    Ces contraintes garantissent l’intégrité référentielle&nbsp;: on ne peut pas enregistrer une ordonnance pour un client ou un médicament qui n’existe pas, ni supprimer un client ou un médicament encore référencé par une ordonnance.
    ////

1. Indiquer, pour les lignes 7 et 8 de la table `ordonnance`, le nombre de boites prescrites.

    //// html | div.reponse
    * Ligne 7 (paracétamol)&nbsp;: au plus 3 comprimés par jour pendant 2 jours, soit 6 comprimés&nbsp;: **1 boite** de 8 suffit.
    * Ligne 8 (acide ascorbique)&nbsp;: 1 comprimé par jour pendant 4 semaines, soit 28 comprimés&nbsp;: **3 boites** de 10.
    ////

1. Écrire la requête SQL mettant à jour la quantité du médicament Acide ascorbique en stock dans l’officine du pharmacien suite au passage de Madame Martin.

    //// html | div.reponse
    Trois boites ont été délivrées&nbsp;:

    ```sql
    UPDATE medicament
    SET quantite = quantite - 3
    WHERE nom_medic = 'Acide ascorbique';
    ```

    (ou directement `SET quantite = 447 WHERE id_medic = 4`).
    ////

1. Calculer le coût total des médicaments fournis à Madame Martin (on ne demande pas d’écrire une requête ici, mais de calculer le coût total en justifiant le calcul).

    //// html | div.reponse
    1 boite de paracétamol à 3,50&nbsp;€ et 3 boites d’acide ascorbique à 5,50&nbsp;€&nbsp;: $3{,}50 + 3 \times 5{,}50 = 3{,}50 + 16{,}50 = 20$&nbsp;€.
    ////

1. Écrire la requête SQL permettant d’afficher le nom du médicament pour l’ordonnance ayant l’`id_ordo` numéro 6.

    //// html | div.reponse
    ```sql
    SELECT medicament.nom_medic
    FROM medicament
    JOIN ordonnance ON medicament.id_medic = ordonnance.id_medic
    WHERE ordonnance.id_ordo = 6;
    ```

    (Résultat&nbsp;: Acide acétylsalicylique.)
    ////

</div>

## Exercice 3 – Blockchain

*Cet exercice porte sur la programmation objet, les structures de données, les réseaux et l’architecture matérielle.*

On considère un réseau local constitué des trois machines de Alice, Bob et Charlie dont les adresses IP sont les suivantes&nbsp;:

* la machine d’Alice a pour adresse `192.168.1.1`&nbsp;;
* la machine de Bob a pour adresse `192.168.1.2`.

On rappelle que l’adresse `192.168.1.255` est l’adresse de diffusion qui sert à communiquer avec toutes les machines du réseau local et le masque de ce réseau local est `255.255.255.0`. Cette adresse de diffusion est réservée et ne peut être attribuée à une machine.

### Partie A

<div class="sl-steps" markdown>

1. Donner une adresse IP possible pour la machine de Charlie afin qu’elle puisse communiquer avec celles d’Alice et Bob dans le réseau local. Justifier votre réponse en donnant toutes les conditions à respecter dans le choix de cette adresse IP

    //// html | div.reponse
    Par exemple `192.168.1.3`. Les conditions sont les suivantes&nbsp;:

    * les trois premiers octets doivent être `192.168.1`, puisque le masque `255.255.255.0` impose la même partie réseau&nbsp;;
    * le dernier octet ne doit être ni 0 (adresse du réseau) ni 255 (adresse de diffusion)&nbsp;;
    * l’adresse ne doit pas être déjà attribuée&nbsp;: ni `.1` (Alice) ni `.2` (Bob).

    Le dernier octet est donc un entier entre 3 et 254.
    ////

</div>

Ce réseau est utilisé pour effectuer des transactions financières en monnaie numérique *nsicoin* entre les trois utilisateurs. Pour cela, on crée la classe `Transaction` ci-dessous&nbsp;:

```python linenums="1"
class Transaction:
    def __init__(self, expediteur, destinataire, montant):
        self.expediteur = expediteur
        self.destinataire = destinataire
        self.montant = montant
```

<div class="sl-steps" start="2" markdown>

1. Toutes les dix minutes, les transactions réalisées pendant cet intervalle de temps sont regroupées par ordre d’apparition dans une liste Python. Dans un intervalle de dix minutes, Alice envoie dix *nsicoin* à Charlie puis Bob envoie cinq *nsicoin* à Alice. Écrire la liste Python correspondante à ces transactions.

    //// html | div.reponse
    ```python
    [Transaction("Alice", "Charlie", 10), Transaction("Bob", "Alice", 5)]
    ```
    ////

</div>

Pour garder une trace de toutes les transactions effectuées, on utilise une liste chaînée de blocs (ou *blockchain*) dont le code Python est fourni ci-dessous. Toutes les dix minutes un nouveau bloc contenant les nouvelles transactions est créé et ajouté à la *blockchain*.

```python linenums="1"
class Bloc:
    def __init__(self, liste_transactions, bloc_precedent):
        self.liste_transactions = liste_transactions
        self.bloc_precedent = bloc_precedent # de type Bloc

class Blockchain:
    def __init__(self):
        self.tete = self.creer_bloc_0()

    def self.creer_bloc_0(self):
        """
        Crée le premier bloc qui distribue 100 nsicoin à tous les utilisateurs
        (un pseudo-utilisateur Genesis est utilisé comme expéditeur)
        """
        liste_transactions = [
             Transaction("Genesis", "Alice", 100),
             Transaction("Genesis", "Bob", 100),
             Transaction("Genesis", "Charlie", 100)
        ]
        return Bloc(liste_transactions, None)
```

<div class="sl-steps" start="3" markdown>

1. La figure 1 représente les trois premiers blocs d’une *Blockchain*. Expliquer pourquoi la valeur de l’attribut `bloc_precedent` du `bloc0` est `None`.

    ![](assets/24-NSIJ2AN1-3.1.svg){ .center-img }
    /// caption
    Figure 1. Blockchain
    ///

    //// html | div.reponse
    `bloc0` est le premier bloc de la chaîne&nbsp;: aucun bloc ne le précède. `None` marque la fin de la liste chaînée, comme le maillon final d’une liste.
    ////

1. Donner la valeur de l’attribut `bloc_precedent` du `bloc1` afin que celui-ci soit lié au `bloc0`.

    //// html | div.reponse
    L’attribut `bloc_precedent` de `bloc1` doit être (une référence vers) l’objet `bloc0` lui-même.
    ////

1. À l’aide des classes `Bloc` et `Blockchain`, écrire le code Python permettant de créer un objet `ma_blockchain` de type `Blockchain` représenté par la figure 1.

    //// html | div.reponse
    ```python
    ma_blockchain = Blockchain()          # contient déjà bloc0 en tête
    bloc1 = Bloc([Transaction('Alice', 'Charlie', 50),
                  Transaction('Charlie', 'Bob', 30)], ma_blockchain.tete)
    bloc2 = Bloc([Transaction('Bob', 'Charlie', 20),
                  Transaction('Bob', 'Charlie', 20),
                  Transaction('Charlie', 'Alice', 30)], bloc1)
    ma_blockchain.tete = bloc2
    ```

    Remarque&nbsp;: la ligne 10 de la classe `Blockchain` doit s’écrire `def creer_bloc_0(self):`. La syntaxe `def self.creer_bloc_0(self)` est invalide.
    ////

1. Donner le solde en *nsicoin* de Bob à l’issue du `bloc2`.

    //// html | div.reponse
    Bob reçoit 100 (bloc0) puis 30 de Charlie (bloc1), et envoie deux fois 20 à Charlie (bloc2)&nbsp;: $100 + 30 - 20 - 20 = 90$ *nsicoin*.
    ////

1. On souhaite doter la classe `Blockchain` d’une méthode `ajouter_bloc` qui prend en paramètre la liste des transactions des dix dernières minutes et l’ajoute dans un nouveau bloc. Écrire le code Python de cette méthode ci-dessous.

    ```python linenums="1"
    def ajouter_bloc(self, liste_transactions):
        # A compléter
    ```

    //// html | div.reponse
    Le nouveau bloc pointe vers l’ancienne tête, puis devient la tête&nbsp;:

    ```python linenums="1"
    def ajouter_bloc(self, liste_transactions):
        self.tete = Bloc(liste_transactions, self.tete)
    ```
    ////

1. Lorsqu’un utilisateur ajoute un nouveau bloc à la *Blockchain*, il l’envoie aux autres membres. Ainsi chaque utilisateur dispose sur sa propre machine d’une copie identique de la *Blockchain*. Donner le nom et la valeur de l’adresse IP à utiliser pour effectuer cet envoi.

    //// html | div.reponse
    L’**adresse de diffusion** (*broadcast*) du réseau&nbsp;: `192.168.1.255`.
    ////

1. On souhaite doter la classe `Bloc` d’une nouvelle méthode `calculer_solde` permettant de renvoyer le solde à l’issue de ce bloc. Recopier et compléter sur votre copie le code Python de cette méthode&nbsp;:

    ```python linenums="1"
    def calculer_solde(self, utilisateur):
        if self.precedent is None: # cas de base
            solde = 0
        else:
            solde = ... # appel récursif : calcul du solde au bloc précédent
            for transaction in bloc.liste_transactions
                if ... == utilisateur:
                    solde = solde - ....
                elif ... :
                    ...
            return solde
    ```

    //// html | div.reponse
    Le squelette contient plusieurs erreurs&nbsp;: l’attribut s’appelle `bloc_precedent`, il faut écrire `self.liste_transactions` (et non `bloc.`), et il manque `:` après le `for`. Surtout, il faut aussi compter les transactions du `bloc0` (les 100 *nsicoin* initiaux). La boucle et le `return` doivent donc être placés hors du `else`&nbsp;:

    ```python linenums="1"
    def calculer_solde(self, utilisateur):
        if self.bloc_precedent is None:  # cas de base
            solde = 0
        else:
            solde = self.bloc_precedent.calculer_solde(utilisateur)
        for transaction in self.liste_transactions:
            if transaction.expediteur == utilisateur:
                solde = solde - transaction.montant
            elif transaction.destinataire == utilisateur:
                solde = solde + transaction.montant
        return solde
    ```
    ////

1. Écrire l’appel à la fonction `calculer_solde` permettant de calculer le solde actuel de Alice

    //// html | div.reponse
    Le solde actuel est celui à l’issue du dernier bloc, la tête&nbsp;:

    ```python
    ma_blockchain.tete.calculer_solde("Alice")
    ```

    Il vaut $100 - 50 + 30 = 80$.
    ////

</div>

### Partie B

Dans cette partie, on va améliorer la sécurité de la *blockchain*. Pour cela on enrichit la classe `Bloc` comme indiqué ci-dessous&nbsp;:

```python linenums="1"
class Bloc:
    def __init__(self, liste_transactions, bloc_precedent):
        self.liste_transactions = liste_transactions
        self.bloc_precedent = bloc_precedent
        # Définition de trois nouveaux attributs
        self.hash_bloc_precedent = self.donner_hash_precedent()
        self.nonce = 0 # Fixé arbitrairement et temporairement à 0 avant le minage du bloc
        self.hash = self.calculer_hash()

    # Définition de trois nouvelles méthodes
    def donner_hash_precedent(self):
        if self.bloc_precedent is not None:
            return self.bloc_precedent.hash
        else :
            return "0"

    def calculer_hash(self):
        """calcule et renvoie le hash du bloc courant"""
        # Le code python n'est pas étudié dans cet exercice

    def minage_bloc(self):
        """modifie le nonce d'un bloc pour que son hash commence par '00'"""
        # A compléter
```

La fonction `calculer_hash` produit une chaîne de caractères appelée *hash* qui possède les propriétés suivantes&nbsp;:

* Le *hash* d’un bloc dépend de toutes les données contenues dans le bloc et uniquement de ces données&nbsp;;
* Le calcul du *hash* d’un bloc est rapide et facile à calculer par une machine&nbsp;;
* La moindre modification dans le bloc produit un *hash* complètement différent&nbsp;;
* Il est impossible de déduire le bloc à partir de son *hash*.
* Si deux blocs ont le même *hash*, c’est qu’ils sont parfaitement identiques.

<div class="sl-steps" start="11" markdown>

1. L’attribut `nonce` est de type entier. Miner un bloc signifie trouver une valeur de `nonce` de telle façon que l’attribut `hash` du bloc commence par les deux caractères “00”. Compte tenu des propriétés précédentes, la seule façon de trouver cette valeur est de procéder à une recherche exhaustive. Expliquer en quoi consiste le fait de trouver une valeur par recherche exhaustive.

    //// html | div.reponse
    On essaie **toutes** les valeurs possibles l’une après l’autre (0, 1, 2, …). Pour chacune, on calcule le *hash* et on vérifie la condition, jusqu’à trouver une valeur qui convient. Comme le *hash* est imprévisible, aucune méthode ne permet de deviner directement le bon `nonce`.
    ////

</div>

Dans la suite de l’exercice, on considère que tous les utilisateurs cherchent à miner le nouveau bloc. Le premier qui réussit, l’ajoute à la *blockchain* et gagne une récompense en *nsicoin*.

<div class="sl-steps" start="12" markdown>

1. En justifiant votre réponse, donner la valeur de l’attribut `hash_bloc_precedent` du `bloc0`.

    //// html | div.reponse
    `bloc0` n’a pas de bloc précédent (`bloc_precedent` vaut `None`)&nbsp;: `donner_hash_precedent` renvoie donc `"0"`.
    ////

1. Sachant que le *hash* est écrit sur 256 bits, donner le calcul permettant d’obtenir le nombre de *hash* possibles.

    //// html | div.reponse
    Chaque bit vaut 0 ou 1&nbsp;: il y a $2^{256}$ *hash* possibles (environ $1{,}16 \times 10^{77}$).
    ////

1. Recopier et compléter sur votre copie le code python de la méthode `minage_bloc`.

    ```python linenums="1"
    def minage_bloc(self):
        """modifie le nonce d'un bloc pour que son hash commence par
        '00' en énumérant tous les entiers naturels en partant de 0."""
        self.nonce = 0
        self.hash = self.calculer_hash()
        while ... :
            self.nonce = ...
            self.hash = ...
    ```

    //// html | div.reponse
    ```python linenums="5" hl_lines="1-3"
        while self.hash[0:2] != "00":
            self.nonce = self.nonce + 1
            self.hash = self.calculer_hash()
    ```
    ////

</div>
