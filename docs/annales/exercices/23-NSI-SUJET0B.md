---
hide:
  - navigation
---

[:lucide-arrow-left: Retour aux sujets](../index.md#sujets-2023){ .retour }

# Sujet zéro 2023 B

/// html | div.pdf-links
[:lucide-file-down: Sujet complet](../pdfs/23-NSI-SUJET0B.pdf){ download="23-NSI-SUJET0B.pdf" }
[:lucide-file-down: Exercice 1](../pdfs/23-NSI-SUJET0B-1.pdf){ download="23-NSI-SUJET0B-1.pdf" }
[:lucide-file-down: Exercice 2](../pdfs/23-NSI-SUJET0B-2.pdf){ download="23-NSI-SUJET0B-2.pdf" }
[:lucide-file-down: Exercice 3](../pdfs/23-NSI-SUJET0B-3.pdf){ download="23-NSI-SUJET0B-3.pdf" }
///


## Exercice 1 – Ligne de commande et bases de données

*Cet exercice est consacré aux commandes de base en lignes de commande sous Linux, au traitement des données en tables et aux bases de données (modèle relationnel, base de données relationnelle, langage SQL).*

<div class="sl-steps" markdown>

1. Sur une machine équipée du système d’exploitation GNU/Linux, les informations sont enregistrées dans un fichier du répertoire `collections`.

    Dans le schéma ci-dessous, on trouve des répertoires (encadrés par un rectangle, exemple&nbsp;: `travail`) et des fichiers (les noms non encadrés, comme `rapport.odt`).

    ![](assets/23-NSI-SUJET0B-1.1.svg){ .center-img }

    **a.** Sachant que le répertoire courant est le répertoire `fiches`, indiquer sur la copie les numéros de toutes les commandes parmi celles proposées ci-dessous qui permettent de se positionner dans le répertoire `timbres`&nbsp;:

    * Commande 1&nbsp;: `cd /home/documents/collections/timbres`
    * Commande 2&nbsp;: `cd ./collections/timbres`
    * Commande 3&nbsp;: `cd /timbres`
    * Commande 4&nbsp;: `cd documents/collections/timbres`
    * Commande 5&nbsp;: `cd ../collections/timbres`
    * Commande 6&nbsp;: `cd timbres`

    //// html | div.reponse
    Les commandes **1** et **5**.

    * La commande 1 utilise le chemin absolu de `timbres`, valable quel que soit le répertoire courant.
    * La commande 5 remonte de `fiches` à `documents` (`..`), puis descend dans `collections/timbres`.
    * Les commandes 2, 4 et 6 cherchent un sous-répertoire de `fiches` qui n’existe pas, et la commande 3 cherche un répertoire `timbres` directement sous la racine.
    ////

    **b.** Donner une commande qui permet d’accéder au répertoire `timbres` à partir de la racine.

    //// html | div.reponse
    `cd /home/documents/collections/timbres` (ou, si le répertoire courant est la racine, `cd home/documents/collections/timbres`).
    ////

1. On considère le réseau ci-dessous dans lequel&nbsp;:

    * les nœuds A, B, C, D, E, F et G sont des routeurs,
    * le type de liaison est précisé entre chaque routeur.

    ![](assets/23-NSI-SUJET0B-1.2.svg){ .center-img }

    On rappelle que la bande passante des liaisons FTTH (fibre optique&nbsp;: *Fiber To The Home*) est de 10 Gbit/s et celle des liaisons FastEthernet de 100 Mbit/s.

    On s’intéresse au protocole de routage OSPF. Le protocole OSPF est un protocole de routage qui cherche à minimiser la somme des coûts des liaisons entre les routeurs empruntés par un paquet. Le coût $C$ d’une liaison est donné par $C=\dfrac{10^8}{d}$, où $d$ est la bande passante en bit/s de la liaison.

    **a.** Calculer le coût d’une liaison de communication par la technologie FastEthernet.

    //// html | div.reponse
    $d = 100~\mathrm{Mbit/s} = 10^8~\mathrm{bit/s}$, donc $C = \dfrac{10^8}{10^8} = 1$.

    (Pour une liaison FTTH&nbsp;: $C = \dfrac{10^8}{10^{10}} = 0{,}01$.)
    ////

    **b.** Le fichier `collections_timbres.csv` contenu dans une machine reliée au routeur A doit être envoyé à une machine reliée au routeur G. Déterminer la route permettant de relier le routeur A au routeur G et minimisant la somme des coûts selon le protocole OSPF.

    //// html | div.reponse
    G n’est relié qu’à F, par une liaison FastEthernet (coût 1) qu’il faut forcément emprunter. Pour aller de A à F&nbsp;:

    * A → B → C → E → F n’utilise que des liaisons FTTH&nbsp;: $4\times0{,}01 = 0{,}04$&nbsp;;
    * toute route passant par la liaison A–D ou D–E (FastEthernet) coûte au moins 1.

    La route optimale est donc **A → B → C → E → F → G**, de coût $0{,}04 + 1 = 1{,}04$.
    ////

1. Un extrait des informations stockées dans le fichier `collection_timbres.csv` au format CSV est donné ci-dessous&nbsp;:

    ```text
    nom_timbre;annee_fabrication;nom_collectionneur
    Gustave Eiffel;1950;Dupont
    Marianne;1989;Durand
    Alan Turing;2012;Dupont
    ```

    Donner les différents descripteurs de ce fichier CSV. Pour chacun de ces descripteurs, donner les valeurs associées.

    //// html | div.reponse
    Les descripteurs sont donnés par la première ligne&nbsp;:

    * `nom_timbre`&nbsp;: Gustave Eiffel, Marianne, Alan Turing&nbsp;;
    * `annee_fabrication`&nbsp;: 1950, 1989, 2012&nbsp;;
    * `nom_collectionneur`&nbsp;: Dupont, Durand, Dupont.
    ////

1. On cherche maintenant à stocker une partie de ces informations dans une base de données relationnelle. La relation suivante a été proposée&nbsp;:

    /// html | div.center-table
    | nom            | annee_fabrication |
    |:--------------:|:-----------------:|
    | Gustave Eiffel | 1950              |
    | Marianne       | 1989              |
    | Alan Turing    | 2012              |
    | Gustave Eiffel | 1989              |
    | Ada Lovelace   | 1951              |
    ///

    /// caption
    timbres
    ///

    **a.** Définir la notion de clé primaire d’une relation.

    //// html | div.reponse
    Une clé primaire est un attribut (ou un ensemble d’attributs) dont la valeur identifie de manière unique chaque enregistrement de la relation&nbsp;: deux enregistrements ne peuvent pas avoir la même valeur de clé primaire.
    ////

    **b.** L’attribut `nom` peut-il jouer le rôle de clé primaire&nbsp;?

    //// html | div.reponse
    Non&nbsp;: la valeur «&nbsp;Gustave Eiffel&nbsp;» apparaît deux fois.
    ////

    **c.** Même question pour l’attribut `annee_fabrication`.

    //// html | div.reponse
    Non plus&nbsp;: la valeur 1989 apparaît deux fois.
    ////

    **d.** Dans le cas d’une réponse par la négative aux deux questions ci-dessus, proposer une solution permettant d’avoir une clé primaire dans la relation `timbres`.

    //// html | div.reponse
    On ajoute un attribut `id` (un entier, différent pour chaque timbre, par exemple 1, 2, 3…), qui servira de clé primaire.

    On pourrait aussi prendre le couple (`nom`, `annee_fabrication`) comme clé primaire, unique sur cet extrait&nbsp;; mais rien ne garantit qu’on n’aura jamais deux timbres de même nom fabriqués la même année.
    ////

1. On considère maintenant la relation suivante&nbsp;:

    /// html | div.center-table
    | ref_licence | nom    | prenom      | annee_naissance | nbre_timbres |
    |:-----------:|:------:|:-----------:|:---------------:|:------------:|
    | Hqdfapo     | Dupuis | Daniel      | 1953            | 53           |
    | Dfacqpe     | Dupond | Jean-Pierre | 1961            | 157          |
    | Qdfqnay     | Zaouï  | Jamel       | 1973            | 200          |
    | Aerazri     | Pierre | Jean        | 1967            | 130          |
    | Nzxoeqg     | Dupond | Alexandra   | 1960            | 61           |
    ///

    /// caption
    collectionneurs
    ///

    **a.** Décrire le résultat de la requête SQL ci-dessous&nbsp;:

    ```sql
    UPDATE collectionneurs
    SET ref_licence = 'Ythpswz'
    WHERE nom = 'Dupond';
    ```

    //// html | div.reponse
    La requête remplace la valeur de `ref_licence` par `'Ythpswz'` pour tous les collectionneurs dont le nom est Dupond, c’est-à-dire pour Jean-Pierre Dupond et Alexandra Dupond.
    ////

    **b.** Expliquer pourquoi, suite à cette requête, l’attribut `ref_licence` ne peut plus être une clé primaire de la relation `collectionneurs`.

    //// html | div.reponse
    Deux enregistrements ont maintenant la même valeur `'Ythpswz'` pour `ref_licence`&nbsp;: elle n’identifie plus un collectionneur de manière unique.

    (En pratique, si `ref_licence` avait été déclarée clé primaire, le SGBD aurait refusé cette mise à jour.)
    ////

1. Écrire une requête SQL qui affiche, pour chacune des personnes nées en 1963 ou après, le nom, le prénom et le nombre de timbres qu’elles possèdent dans leur collection, enregistrées dans la relation `collectionneurs`. On pourra utiliser certaines des clauses usuelles suivantes&nbsp;: `SELECT`, `FROM`, `WHERE`, `JOIN`, `UPDATE`, `INSERT`, `DELETE`.

    //// html | div.reponse
    ```sql
    SELECT nom, prenom, nbre_timbres
    FROM collectionneurs
    WHERE annee_naissance >= 1963;
    ```

    On obtient Zaouï Jamel (200) et Pierre Jean (130).
    ////

</div>


## Exercice 2 – Programmes récursifs

*Cet exercice est consacré à l’analyse et à l’écriture de programmes récursifs.*

<div class="sl-steps" markdown>

1. **a.** Expliquer en quelques mots ce qu’est une fonction récursive.

    //// html | div.reponse
    Une fonction récursive est une fonction qui s’appelle elle-même dans sa propre définition. Pour qu’elle se termine, elle doit comporter un cas de base (traité sans appel récursif), et chaque appel récursif doit rapprocher les paramètres de ce cas de base.
    ////

    **b.** On considère la fonction Python suivante&nbsp;:

    ```python linenums="1"
    def compte_rebours(n):
        """ n est un entier positif ou nul """
        if n >= 0:
            print(n)
            compte_rebours(n - 1)
    ```

    L’appel `compte_rebours(3)` affiche successivement les nombres 3, 2, 1 et 0. Expliquer pourquoi le programme s’arrête après l’affichage du nombre 0.

    //// html | div.reponse
    Après avoir affiché 0, la fonction appelle `compte_rebours(-1)`. Dans cet appel, la condition `n >= 0` est fausse&nbsp;: rien n’est affiché et il n’y a pas de nouvel appel récursif (c’est le cas de base). Cet appel se termine, puis tous les appels précédents se terminent à leur tour, car l’appel récursif est leur dernière instruction.
    ////

1. En mathématiques, la factorielle d’un entier naturel $n$ est le produit des nombres entiers strictement positifs inférieurs ou égaux à $n$. Par convention, la factorielle de 0 est 1. Par exemple&nbsp;:

    * la factorielle de 1 est 1
    * la factorielle de 2 est $2\times1=2$
    * la factorielle de 3 est $3\times2\times1=6$
    * la factorielle de 4 est $4\times3\times2\times1=24$…

    Recopier et compléter sur votre copie le programme donné ci-dessous afin que la fonction récursive `fact` renvoie la factorielle de l’entier passé en paramètre de cette fonction.

    Exemple&nbsp;: `fact(4)` renvoie 24.

    ```python linenums="1"
    def fact(n):
        """ Renvoie le produit des nombres entiers
        strictement positifs inférieurs à n """
        if n == 0:
            return à compléter
        else:
            return à compléter
    ```

    //// html | div.reponse
    On utilise $n! = n\times(n-1)!$ et $0!=1$&nbsp;:

    ```python linenums="1" hl_lines="5 7"
    def fact(n):
        """ Renvoie le produit des nombres entiers
        strictement positifs inférieurs à n """
        if n == 0:
            return 1
        else:
            return n * fact(n - 1)
    ```

    (La docstring devrait dire «&nbsp;inférieurs ou égaux à n&nbsp;».)
    ////

1. La fonction `somme_entiers_rec` ci-dessous permet de calculer la somme des entiers, de 0 à l’entier naturel `n` passé en paramètre.

    Par exemple&nbsp;:

    * Pour `n = 0`, la fonction renvoie la valeur 0.
    * Pour `n = 1`, la fonction renvoie la valeur $0 + 1 = 1$.
    * …
    * Pour `n = 4`, la fonction renvoie la valeur $0 + 1 + 2 + 3 + 4 = 10$.

    ```python linenums="1"
    def somme_entiers_rec(n):
        """ Permet de calculer la somme des entiers,
        de 0 à l'entier naturel n """
        if n == 0:
            return 0
        else:
            print(n) #pour vérification
            return n + somme_entiers_rec(n - 1)
    ```

    L’instruction `print(n)` de la ligne 7 dans le code précédent a été insérée afin de mettre en évidence le mécanisme en œuvre au niveau des appels récursifs.

    **a.** Écrire ce qui sera affiché dans la console après l’exécution de la ligne suivante&nbsp;:

    ```python
    res = somme_entiers_rec(3)
    ```

    //// html | div.reponse
    L’affichage a lieu avant chaque appel récursif, pour $n=3$, puis 2, puis 1 (l’appel avec $n=0$ n’affiche rien)&nbsp;:

    ```text
    3
    2
    1
    ```
    ////

    **b.** Quelle valeur sera alors affectée à la variable `res`&nbsp;?

    //// html | div.reponse
    `res` vaut $3 + 2 + 1 + 0 = 6$.
    ////

1. Écrire en Python une fonction `somme_entiers` non récursive&nbsp;: cette fonction devra prendre en argument un entier naturel `n` et renvoyer la somme des entiers de 0 à `n` compris. Elle devra donc renvoyer le même résultat que la fonction `somme_entiers_rec` définie à la question 3.

    Exemple&nbsp;: `somme_entiers(4)` renvoie 10.

    //// html | div.reponse
    ```python linenums="1"
    def somme_entiers(n):
        somme = 0
        for i in range(n + 1):
            somme = somme + i
        return somme
    ```

    (On peut aussi utiliser la formule $\dfrac{n(n+1)}{2}$&nbsp;: `return n * (n + 1) // 2`.)
    ////

</div>


## Exercice 3 – Arbre binaire de recherche

*Cet exercice est consacré aux arbres binaires de recherche et à la notion d’objet.*

<div class="sl-steps" markdown>

1. Voici la définition d’une classe nommée `ArbreBinaire`, en Python&nbsp;:

    ```python linenums="1"
    class ArbreBinaire:
        """ Construit un arbre binaire """
        def __init__(self, valeur):
            """ Crée une instance correspondant
            à un état initial """
            self.valeur = valeur
            self.enfant_gauche = None
            self.enfant_droit = None
        def insert_gauche(self, valeur):
            """ Insère le paramètre valeur
            comme fils gauche """
            if self.enfant_gauche is None:
                self.enfant_gauche = ArbreBinaire(valeur)
            else:
                new_node = ArbreBinaire(valeur)
                new_node.enfant_gauche = self.enfant_gauche
                self.enfant_gauche = new_node
        def insert_droit(self, valeur):
            """ Insère le paramètre valeur
            comme fils droit """
            if self.enfant_droit is None:
                self.enfant_droit = ArbreBinaire(valeur)
            else:
                new_node = ArbreBinaire(valeur)
                new_node.enfant_droit = self.enfant_droit
                self.enfant_droit = new_node
        def get_valeur(self):
            """ Renvoie la valeur de la racine """
            return self.valeur
        def get_gauche(self):
            """ Renvoie le sous arbre gauche """
            return self.enfant_gauche
        def get_droit(self):
            """ Renvoie le sous arbre droit """
            return self.enfant_droit
    ```

    **a.** En utilisant la classe définie ci-dessus, donner un exemple d’attribut, puis un exemple de méthode.

    //// html | div.reponse
    Attribut&nbsp;: `valeur` (ou `enfant_gauche`, `enfant_droit`). Méthode&nbsp;: `insert_gauche` (ou `insert_droit`, `get_valeur`, `get_gauche`, `get_droit`, `__init__`).
    ////

    **b.** Après avoir défini la classe `ArbreBinaire`, on exécute les instructions Python suivantes&nbsp;:

    ```python linenums="1"
    r = ArbreBinaire(15)
    r.insert_gauche(6)
    r.insert_droit(18)
    a = r.get_valeur()
    b = r.get_gauche()
    c = b.get_valeur()
    ```

    Donner les valeurs associées aux variables `a` et `c` après l’exécution de ce code.

    //// html | div.reponse
    `a` vaut 15 (la valeur de la racine). `b` est le sous-arbre gauche, de racine 6, donc `c` vaut 6.
    ////

</div>

On utilise maintenant la classe `ArbreBinaire` pour implémenter un arbre binaire de recherche.

On utilisera la définition suivante&nbsp;: un arbre binaire de recherche est un arbre binaire, dans lequel&nbsp;:

* on peut comparer les valeurs des nœuds&nbsp;: ce sont par exemple des nombres entiers, ou des lettres de l’alphabet.
* si `x` est un nœud de cet arbre et `y` est un nœud du sous-arbre gauche de `x`, alors il faut que `y.valeur <= x.valeur`.
* si `x` est un nœud de cet arbre et `y` est un nœud du sous-arbre droit de `x`, alors il faut que `y.valeur >= x.valeur`.

<div class="sl-steps" start="2" markdown>

1. On exécute le code Python suivant. Représenter graphiquement l’arbre ainsi obtenu.

    ```python linenums="1"
    racine_r = ArbreBinaire(15)
    racine_r.insert_gauche(6)
    racine_r.insert_droit(18)

    r_6 = racine_r.get_gauche()
    r_6.insert_gauche(3)
    r_6.insert_droit(7)

    r_18 = racine_r.get_droit()
    r_18.insert_gauche(17)
    r_18.insert_droit(20)

    r_3 = r_6.get_gauche()
    r_3.insert_gauche(2)
    ```

    //// html | div.reponse
    ![](assets/23-NSI-SUJET0B-3.1C.svg){ .center-img }
    ////

1. On a représenté sur la figure 1 ci-dessous un arbre. Justifier qu’il ne s’agit pas d’un arbre binaire de recherche. Redessiner cet arbre sur votre copie en conservant l’ensemble des valeurs {2, 3, 5, 10, 11, 12, 13} pour les nœuds afin qu’il devienne un arbre binaire de recherche.

    ![](assets/23-NSI-SUJET0B-3.2.svg){ .center-img }
    /// caption
    Figure 1
    ///

    //// html | div.reponse
    13 est dans le sous-arbre gauche de 12, alors que $13 > 12$ (et 11 est dans le sous-arbre droit de 12, alors que $11 < 12$)&nbsp;: ce n’est pas un arbre binaire de recherche.

    Il suffit d’échanger 11 et 13&nbsp;:

    ![](assets/23-NSI-SUJET0B-3.2C.svg){ .center-img }
    ////

1. On considère qu’on a implémenté un objet `ArbreBinaire` nommé `A` représenté sur la figure 2.

    ![](assets/23-NSI-SUJET0B-3.3.svg){ .center-img }
    /// caption
    Figure 2
    ///

    On définit la fonction `parcours_infixe` suivante, qui prend en paramètre un objet `ArbreBinaire` `T` et un second paramètre `parcours` de type liste.

    ```python linenums="1"
    def parcours_infixe(T, parcours):
        """ Affiche la liste des valeurs de l’arbre """
        if T is not None:
            parcours_infixe(T.get_gauche(), parcours)
            parcours.append(T.get_valeur())
            parcours_infixe(T.get_droit(), parcours)
        return parcours
    ```

    Donner la liste renvoyée par l’appel suivant&nbsp;: `parcours_infixe(A, [])`.

    //// html | div.reponse
    Le parcours infixe visite le sous-arbre gauche, puis la racine, puis le sous-arbre droit. Pour un arbre binaire de recherche, on obtient les valeurs dans l’ordre croissant&nbsp;:

    ```python
    [1, 6, 10, 15, 16, 18, 25]
    ```
    ////

</div>
