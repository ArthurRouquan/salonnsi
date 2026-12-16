---
hide:
  - navigation
---

[:lucide-arrow-left: Retour aux sujets](../index.md#sujets-2023){ .retour }

# Sujet 2023 Amérique du Sud Jour 1

/// html | div.pdf-links
[:lucide-file-down: Sujet complet](../pdfs/23-NSIJ1AS1.pdf){ download="23-NSIJ1AS1.pdf" }
[:lucide-file-down: Exercice 1](../pdfs/23-NSIJ1AS1-1.pdf){ download="23-NSIJ1AS1-1.pdf" }
[:lucide-file-down: Exercice 2](../pdfs/23-NSIJ1AS1-2.pdf){ download="23-NSIJ1AS1-2.pdf" }
[:lucide-file-down: Exercice 3](../pdfs/23-NSIJ1AS1-3.pdf){ download="23-NSIJ1AS1-3.pdf" }
///


## Exercice 1 – Routage RIP et base de données

*Les deux parties sont indépendantes.*

### Partie A

La responsable informatique doit gérer le réseau informatique de son entreprise représenté ci-dessous dans lequel R1, R2, R3, R4, R5, R6, R7 et R8 sont des routeurs. Elle décide d’utiliser le protocole RIP pour configurer les tables de routages.

Ce protocole est un protocole à vecteurs de distance. La métrique permettant de décider du meilleur chemin vers un routeur distant est le nombre de sauts.

![](assets/23-NSIJ1AS1-1.1.svg){ .center-img }

<div class="sl-steps" markdown>

1. La table de routage de R1 débute ainsi&nbsp;:

    /// html | div.center-table
    | Destination | Passerelle | Métrique |
    |:-----------:|:----------:|:--------:|
    | R1          | R1         | 0        |
    | R2          | R3         | 2        |
    | R3          | R3         | 1        |
    ///

    Recopier puis compléter la table de routage de R1 selon le protocole RIP.

    //// html | div.reponse
    R1 est relié directement à R3 et à R8&nbsp;:

    /// html | div.center-table
    | Destination | Passerelle | Métrique |
    |:-----------:|:----------:|:--------:|
    | R1          | R1         | 0        |
    | R2          | R3         | 2        |
    | R3          | R3         | 1        |
    | R4          | R3         | 3        |
    | R5          | R3         | 2        |
    | R6          | R3         | 2        |
    | R7          | R3         | 2        |
    | R8          | R8         | 1        |
    ///

    Pour R6, la passerelle R8 convient aussi (R1–R8–R6, 2 sauts).
    ////

</div>

On donne le constructeur de la classe `Routeur`

```python
class Routeur :
    def __init__(self, name) :
        self.nom = name
        self.table_routage = { self : (self, 0) }
        # le routeur est lié à lui-même (self)
```

L’attribut `table_routage` est un dictionnaire dont les clés sont des objets de type `Routeur` et la valeur est le couple `(pasr, m)` où `pasr` est un objet de type `Routeur` et `m` est la métrique selon le protocole RIP entre le routeur de la clé et le routeur `pasr`.

<div class="sl-steps" start="2" markdown>

1. La méthode `ajout_destination(self, dest, pasr, m)` de la classe `Routeur`, prend en paramètres un routeur de destination `dest`, un routeur passerelle `pasr` et un entier `m`. Elle ajoute à la table de routage de `self` le routeur `dest` associé à la passerelle `pasr` et à la métrique `m`.

    Par exemple, on crée les routeurs R1, R2 et R3 puis on ajoute les destinations R2 et R3 à la table de routage de R1 à l’aide des commandes suivantes&nbsp;:

    ```python
    r1 = Routeur("R1")
    r2 = Routeur("R2")
    r3 = Routeur("R3")
    r1.ajout_destination(r2, r3, 2)
    r1.ajout_destination(r3, r3, 1)
    ```

    On dispose d’une méthode `afficher(self)` qui permet d’obtenir la table de routage du routeur `self`.

    Par exemple, la commande `r1.afficher()` affiche&nbsp;:

    ```text
    ROUTEUR R1 : table de routage
    dest.   | pass.   | metrique
    R1      | R1      | 0
    R2      | R3      | 2
    R3      | R3      | 1
    ```

    **a.** Proposer les commandes nécessaires permettant d’ajouter les routeurs R4, R5 à la table de routage de R1.

    //// html | div.reponse
    ```python
    r4 = Routeur("R4")
    r5 = Routeur("R5")
    r1.ajout_destination(r4, r3, 3)
    r1.ajout_destination(r5, r3, 2)
    ```
    ////

    **b.** Écrire la méthode `ajout_destination(self, dest, pasr, m)`.

    //// html | div.reponse
    ```python
    def ajout_destination(self, dest, pasr, m):
        self.table_routage[dest] = (pasr, m)
    ```
    ////

1. Écrire la méthode `voisins(self)` qui renvoie la liste des routeurs directement connectés au routeur `self`.

    Par exemple, `r1.voisins()` renverra la liste `[r3, r8]`, où `r3` et `r8` sont des objets de types `Routeur`.

    //// html | div.reponse
    Les voisins sont les destinations situées à une métrique de 1&nbsp;:

    ```python
    def voisins(self):
        liste = []
        for dest in self.table_routage:
            pasr, m = self.table_routage[dest]
            if m == 1:
                liste.append(dest)
        return liste
    ```
    ////

1. La méthode `calcul_route(self, dest)` de la classe `Routeur` prend en paramètre un routeur de destination `dest` et renvoie la liste des routeurs parcourus lors d’une communication entre les routeurs `self` et `dest`.

    Par exemple, `r1.calcul_route(r7)` renverra la liste `[r1, r3, r7]` où `r1`, `r3` et `r7` sont des objets de types `Routeur`.

    Recopier et compléter le code de la méthode `calcul_route(self, dest)` ci-dessous

    ```python
    def calcul_route(self, dest) :
        route = [self]
        routeur_courant = route[-1]
        while ... :

            ...          # plusieurs lignes

        return route
    ```

    //// html | div.reponse
    À chaque étape, on lit dans la table du routeur courant la passerelle vers `dest`&nbsp;:

    ```python
    def calcul_route(self, dest) :
        route = [self]
        routeur_courant = route[-1]
        while routeur_courant != dest :
            passerelle, m = routeur_courant.table_routage[dest]
            route.append(passerelle)
            routeur_courant = passerelle
        return route
    ```

    On suppose que les tables de routage de tous les routeurs traversés sont complètes.
    ////

</div>

### Partie B

Dans cette partie, on pourra utiliser les mots clés suivants du langage SQL.

`SELECT`, `INSERT INTO`, `WHERE`, `UPDATE`, `JOIN`, `ORDER BY`

La commande `ORDER BY propriété` permet de trier dans l’ordre croissant les résultats d’une requête selon l’attribut `propriété`.

Pour gérer son réseau informatique, la responsable achète son matériel à la société BeauReseau qui dispose d’une base de données dont le schéma relationnel est ci-dessous.

* `Routeur` (<u>`id`</u>&nbsp;: `INT`, `nom`&nbsp;: `VARCHAR(20)`, `prix`&nbsp;: `INT`)
* `Commande` (<u>`#idClient`</u>&nbsp;: `INT`, <u>`#idRouteur`</u>&nbsp;: `INT`, `quantite`&nbsp;: `INT`)
* `Client` (<u>`id`</u>&nbsp;: `INT`, `nom`&nbsp;: `VARCHAR(20)`, `adresse`&nbsp;: `TEXT`, `courriel`&nbsp;: `VARCHAR(30)`)

Les clés primaires sont soulignées et les clés étrangères sont précédées du caractère #. Ainsi l’attribut `idRouteur` de la relation `Commande` est une clé étrangère qui fait référence à l’attribut `id` de la relation `Routeur` et l’attribut `idClient` de la relation `Commande` est une clé étrangère qui fait référence à l’attribut `id` de la relation `Client`.

Pour les questions où on demande des résultats de requêtes, on considérera les extraits des tables remplies ainsi&nbsp;:

<div class="center-table" markdown>

| id | nom       | prix |
|:--:|:---------:|:----:|
| 1  | C6Po-1000 | 1200 |
| 2  | Coq6-300  | 6000 |
| 3  | Al-200    | 6000 |
| 4  | C6Po-9000 | 9000 |

</div>

/// caption
Table Routeur
///

<div class="center-table" markdown>

| id | nom      | adresse              | courriel              |
|:--:|:--------:|:--------------------:|:---------------------:|
| 1  | Knuth    | rue Donald, Tampa    | dknuth@usa.org        |
| 2  | Hooper   | rue Grace, Boston    | ghooper@usa.org       |
| 3  | Torvalds | rue Linus, Helsinki  | ltorvalds@finland.org |
| 4  | Pouzin   | rue Louis, Paris     | lpouzin@france.fr     |

</div>

/// caption
Table Client
///

<div class="center-table" markdown>

| idClient | idRouteur | quantite |
|:--------:|:---------:|:--------:|
| 1        | 1         | 4        |
| 1        | 3         | 1        |
| 2        | 1         | 1        |
| 2        | 1         | 5        |
| 3        | 2         | 3        |
| 4        | 4         | 1        |
| 4        | 1         | 5        |

</div>

/// caption
Table Commande
///

<div class="sl-steps" start="5" markdown>

1. On considère la requête d’insertion suivante

    ```sql
    INSERT INTO Routeur(id, nom, prix) VALUES(3, 'Dali-32', 4000)
    ```

    Expliquer pourquoi cette requête renvoie une erreur.

    //// html | div.reponse
    `id` est la clé primaire de `Routeur` et la valeur 3 est déjà utilisée (routeur Al-200)&nbsp;: l’insertion violerait la contrainte d’unicité de la clé primaire.
    ////

1. Proposer une requête qui renvoie le nom de tous les routeurs dont le prix est compris entre 2500 (inclus) et 7000 euro (inclus).

    //// html | div.reponse
    ```sql
    SELECT nom
    FROM Routeur
    WHERE prix >= 2500 AND prix <= 7000;
    ```

    (Le mot-clé `AND` ne figure pas dans la liste, mais il est indispensable.) On obtient Coq6-300 et Al-200.
    ////

1. On considère la requête suivante&nbsp;:

    ```sql
    SELECT nom FROM Client
    JOIN Commande ON Commande.idClient = Client.id
    WHERE Commande.quantite = 1
    ```

    En considérant les extraits des tables fournies, préciser ce que renvoie cette requête.

    //// html | div.reponse
    Les noms des clients ayant passé une commande d’un seul routeur&nbsp;: les commandes de quantité 1 sont celles des clients 1, 2 et 4, d’où **Knuth**, **Hooper** et **Pouzin**.
    ////

1. Proposer une requête qui renvoie les noms triés dans l’ordre croissant des routeurs achetés par le client n°2.

    //// html | div.reponse
    ```sql
    SELECT Routeur.nom
    FROM Routeur
    JOIN Commande ON Commande.idRouteur = Routeur.id
    WHERE Commande.idClient = 2
    ORDER BY Routeur.nom;
    ```

    Sur l’extrait, le nom C6Po-1000 apparaît deux fois (deux commandes)&nbsp;; `SELECT DISTINCT` éviterait ce doublon. Remarque&nbsp;: ces deux commandes ont le même couple (`idClient`, `idRouteur`) = (2, 1), ce qui est incompatible avec la clé primaire annoncée pour `Commande`.
    ////

</div>


## Exercice 2 – Arbres mobiles

Tous les arbres de cet exercice auront des nœuds avec au plus deux enfants. On considère des arbres dont les étiquettes sont des nombres entiers positifs. On appelle poids d’un tel arbre la somme de toutes ses étiquettes. On dira qu’un arbre est un arbre mobile si pour chaque nœud, tous ses sous-arbres sont des arbres mobiles de même poids.

Voici un exemple d’arbre mobile.

![](assets/23-NSIJ1AS1-2.1.svg){ .center-img }

Voici un exemple d’arbre non-mobile.

![](assets/23-NSIJ1AS1-2.2.svg){ .center-img }

<div class="sl-steps" markdown>

1. Recopier et compléter l’arbre ci-dessous de sorte qu’il soit un arbre mobile.

    ![](assets/23-NSIJ1AS1-2.3.svg){ .center-img }

    //// html | div.reponse
    On complète en partant du bas&nbsp;:

    * sous le nœud 1 de gauche, les deux sous-arbres doivent avoir le même poids que la feuille 2&nbsp;: la feuille vide vaut **2**, et ce sous-arbre pèse $1+2+2=5$&nbsp;;
    * sous le nœud 5, le sous-arbre gauche (nœud vide au-dessus de la feuille 1) doit peser 5&nbsp;: ce nœud vaut **4**. Le sous-arbre de racine 5 pèse $5+5+5=15$&nbsp;;
    * en bas à droite, les deux feuilles doivent être égales&nbsp;: la feuille vide vaut **3**&nbsp;;
    * le nœud au-dessus de 3 et 3 doit donner un sous-arbre de poids 7 (comme la feuille 7)&nbsp;: il vaut **1**&nbsp;;
    * le sous-arbre droit de la racine doit peser 15&nbsp;: sa racine vaut $15-7-7=$ **1**.

    ![](assets/23-NSIJ1AS1-2.3C.svg){ .center-img }
    ////

1. Chaque nœud d’un arbre sera représenté en Python par une liste `[e, lst_sa]` où&nbsp;:

    * `e` est l’étiquette du nœud&nbsp;;
    * `lst_sa` est la liste des sous-arbres de ce nœud.

    L’arbre vide sera représenté par une liste vide. Un arbre est ainsi représenté par une liste correspondant à son nœud racine.

    On considère le script Python ci-dessous.

    ```python
    n2 = [2, []]
    n5 = [5, []]
    n8 = [8, []]
    n1 = [1, [n2, n5]]
    a = [4, [n1, n8]]
    ```

    **a.** Dessiner sur votre copie l’arbre représenté par la variable `a`.

    //// html | div.reponse
    ![](assets/23-NSIJ1AS1-2.4C.svg){ .center-img }
    ////

    **b.** Cet arbre n’est pas un arbre mobile, mais on peut le transformer en arbre mobile en ajoutant exactement deux nœuds. Dessiner l’arbre mobile ainsi obtenu et écrire des instructions à ajouter au script précédent pour que la variable `a` représente cet arbre mobile.

    //// html | div.reponse
    Sous le nœud 1, les sous-arbres pèsent 2 et 5&nbsp;: on ajoute un fils 3 au nœud 2 (poids $2+3=5$). Le sous-arbre de racine 1 pèse alors $1+5+5=11$&nbsp;; on ajoute un fils 3 au nœud 8 pour qu’il pèse aussi 11.

    ![](assets/23-NSIJ1AS1-2.5C.svg){ .center-img }

    ```python
    n3a = [3, []]
    n3b = [3, []]
    n2[1].append(n3a)
    n8[1].append(n3b)
    ```

    Les listes `n2` et `n8` sont modifiées en place&nbsp;: `a`, qui les contient, représente bien le nouvel arbre.
    ////

1. Le poids d’un arbre peut se calculer de la manière suivante&nbsp;: on parcourt les nœuds de l’arbre en largeur à l’aide d’une file en maintenant à jour une variable `p` égale à la somme des étiquettes des nœuds parcourus.

    On utilisera l’interface des files suivante&nbsp;:

    /// html | div.center-table
    | Fonction        | Description                                       |
    |:---------------:|:-------------------------------------------------:|
    | `creer_file()`  | Renvoie une file vide                             |
    | `est_vide(f)`   | Renvoie `True` si la file `f` est vide, `False` sinon |
    | `enfiler(f, e)` | Ajoute l’élément `e` dans la file `f`             |
    | `defiler(f)`    | Supprime et renvoie l’élément en tête de la file `f` |
    ///

    La fonction `poids(arbre)` a pour paramètre un arbre `arbre` et renvoie son poids. Recopier et compléter les lignes 7, 8 et 11 du code ci-dessous.

    ```python linenums="1"
    def poids(arbre):
        if arbre == [] :
            return 0
        p = 0
        file = creer_file()
        enfiler(file, arbre)
        while ... :
            arbre = ...
            for sous_arbre in arbre[1] :
                enfiler(file, sous_arbre)
            p = ...
        return p
    ```

    //// html | div.reponse
    ```python linenums="7"
        while not est_vide(file) :
            arbre = defiler(file)
            for sous_arbre in arbre[1] :
                enfiler(file, sous_arbre)
            p = p + arbre[0]
    ```
    ////

1. Pour déterminer récursivement si un arbre est un arbre mobile, on doit&nbsp;:

    * vérifier que tous ses sous-arbres ont le même poids&nbsp;;
    * vérifier récursivement que tous ses sous-arbres sont des arbres mobiles.

    Écrire une fonction récursive `est_mobile(arbre)` qui a pour paramètre un arbre `arbre` et renvoie `True` si cet arbre est un arbre mobile, et `False` sinon. Pour cela, on pourra utiliser la fonction `poids`. On rappelle que l’arbre vide est un arbre mobile.

    //// html | div.reponse
    ```python linenums="1"
    def est_mobile(arbre):
        if arbre == []:
            return True
        sous_arbres = arbre[1]
        for sa in sous_arbres:
            if poids(sa) != poids(sous_arbres[0]):
                return False
            if not est_mobile(sa):
                return False
        return True
    ```

    Une feuille (liste de sous-arbres vide) est mobile&nbsp;: la boucle ne s’exécute pas.
    ////

</div>


## Exercice 3 – Redimensionnement d’image

En informatique, chaque pixel d’une image numérique est affiché sur un écran standard par synthèse additive du rouge, du vert et du bleu&nbsp;: c’est le système colorimétrique RVB. Chacune des trois composantes RVB d’un pixel est stockée sur un octet.

Pour représenter une image, un fichier au format *Windows bitmap* (BMP) contient un entête, suivi des valeurs des composantes RVB de chacun des pixels, écrites les unes à la suite des autres.

<div class="sl-steps" markdown>

1. On considère une image de hauteur 1000 pixels et de largeur 1500 pixels. Combien de mégaoctets faut-il pour représenter l’ensemble des pixels de cette image en omettant l’entête&nbsp;?

    //// html | div.reponse
    L’image compte $1000\times1500 = 1\,500\,000$ pixels de 3 octets chacun&nbsp;: $4\,500\,000$ octets, soit **4,5 Mo**.
    ////

1. En Python, les images sont généralement représentées à l’aide de tableaux de tableaux.

    * les composantes RVB d’un pixel sont stockées dans un `tuple` de trois entiers compris entre 0 et 255&nbsp;;
    * pour chaque ligne de l’image, les composantes RVB des pixels sont stockées dans un tableau&nbsp;;
    * l’image est alors représentée par un tableau `img` contenant tous les tableaux précédents&nbsp;; par convention, l’image vide est représentée par le tableau contenant un tableau vide `[[]]`.

    Ainsi, si l’image `img` a une hauteur de 1000 pixels et largeur de 1500 pixels,

    ```pycon
    >>> len(img)
    1000
    >>> len(img[0])
    1500
    ```

    La position de chaque pixel dans une image `img` est repérée par un couple d’entiers `(i, j)` qui sont respectivement les indices de ligne et de colonne du pixel dans `img`.

    Encadrer `i` et `j` lorsque l’image `img` a pour hauteur `n` et largeur `m`.

    //// html | div.reponse
    $0 \leqslant i \leqslant n-1$ et $0 \leqslant j \leqslant m-1$.
    ////

</div>

Lorsque `i` et `j` vérifient ces encadrements, on dira qu’ils sont **compatibles** avec la taille de l’image.

On s’intéresse dans la suite de cet exercice à l’algorithme de recadrage intelligent (*seam carving*), qui permet de réduire la largeur d’une image tout en conservant ses principales caractéristiques graphiques.

!!! note "Illustrations du sujet (photographies non reproduites ici)"
    Le sujet montre la photographie d’un château dont on souhaite réduire la largeur, puis trois versions réduites&nbsp;:

    * **Découpe de l’image**&nbsp;: une partie du château n’est plus visible&nbsp;;
    * **Redimensionnement**&nbsp;: le château est déformé&nbsp;;
    * ***Seam carving***&nbsp;: les aspects des principaux éléments graphiques sont conservés.

    Source des illustrations&nbsp;: [https://en.wikipedia.org/wiki/Seam_carving](https://en.wikipedia.org/wiki/Seam_carving)

L’algorithme de recadrage intelligent s’appuie sur la suppression de pixels «&nbsp;bien choisis&nbsp;» dans l’image. Pour déterminer ces pixels, il recherche ce que l’on appellera la «&nbsp;couture de moindre énergie&nbsp;».

Une couture est une suite de pixels adjacents allant du haut au bas de l’image. On associe à chaque pixel de l’image un nombre positif appelé énergie du pixel. L’énergie d’une couture est alors la somme des énergies des pixels qui la composent.

(Le sujet montre ensuite la photographie avec une couture verticale tracée et un agrandissement de cette couture&nbsp;: une ligne brisée de pixels qui descend du haut au bas de l’image.)

L’algorithme de recadrage intelligent d’une image de dimensions `n × m` (hauteur `n`, largeur `m`) détermine alors la couture de plus basse énergie et supprime de l’image tous les pixels présents dans la couture. L’image résultante est de dimensions `n × (m - 1)` (hauteur `n`, largeur `m - 1`). On recommence le procédé jusqu’à obtenir la largeur souhaitée.

<div class="sl-steps" start="3" markdown>

1. On suppose que l’on dispose d’une fonction `energie(img, i, j)`, qui prend en paramètres une image `img`, un indice de ligne `i`, un indice de colonne `j` et renvoie l’énergie du pixel à la position `(i, j)` de l’image.

    On décide de calculer au préalable les énergies des différents pixels de l’image. La fonction `calcule_tab_energie` prend comme paramètre une image `img` et renvoie le tableau de tableaux des énergies correspondantes. Ainsi `tab_energie[i][j]` contiendra à la fin de l’exécution l’énergie du pixel à la position `(i, j)`.

    ```python
    def calcule_tab_energie(img):
        n = len(img)
        m = len(img[0])
        tab_energie = []
        for i in range(n):
            ligne = []
            for j in range(m):
                e = energie(img, i, j)
                ligne.append(e)
            tab_energie.append(ligne)
        return tab_energie
    ```

    **a.** Quel est le type de la variable `tab_energie` renvoyée par la fonction `calcule_tab_energie(img)`&nbsp;?

    //// html | div.reponse
    C’est un tableau de tableaux (type `list` de `list`) de nombres&nbsp;: une liste de `n` lignes, chacune contenant `m` énergies.
    ////

    **b.** Exprimer en fonction de `n` et de `m` le nombre d’appels à la fonction `energie`.

    //// html | div.reponse
    Un appel par pixel&nbsp;: $n \times m$ appels.
    ////

1. On représente en Python une couture à l’aide d’un tableau de couples d’indices `(i, j)` compatibles avec la taille de l’image. Chaque couple `(i, j)` repère la position dans l’image d’un pixel de la couture.

    On rappelle que l’énergie d’une couture est la somme des énergies des pixels qui la composent.

    Écrire une fonction `calcule_energie(couture, tab_energie)`, qui prend en paramètres un tableau `couture` représentant une couture ainsi que le tableau des énergies `tab_energie` renvoyé par la fonction `calcule_tab_energie`. Cette fonction doit renvoyer l’énergie de la couture passée en argument.

    //// html | div.reponse
    ```python linenums="1"
    def calcule_energie(couture, tab_energie):
        total = 0
        for (i, j) in couture:
            total = total + tab_energie[i][j]
        return total
    ```
    ////

1. Écrire la fonction `indices_proches(m, i, j)`, qui prend en paramètres `m` le nombre de colonnes de l’image, `i` un indice de ligne, `j` un indice de colonne, et renvoie parmi les positions des pixels `(i, j-1)`, `(i, j)` et `(i, j+1)` celles qui sont compatibles avec les dimensions de l’image.

    On ne tiendra pas compte de l’ordre des éléments de la liste renvoyée.

    Par exemple, on a repéré dans l’image de dimension 3×9 ci-dessous trois pixels `x`, `y`, `z`.

    ![](assets/23-NSIJ1AS1-3.1.svg){ .center-img }

    ```pycon
    >>> indices_proches(9, 1, 0) # pixels voisins de x
    [(1,0), (1,1)]
    >>> indices_proches(9, 0, 4) # pixels voisins de y
    [(0,3), (0,4), (0,5)]
    >>> indices_proches(9, 2, 8) # pixels voisins de z
    [(2,7), (2,8)]
    ```

    //// html | div.reponse
    ```python linenums="1"
    def indices_proches(m, i, j):
        resultat = []
        for k in [j - 1, j, j + 1]:
            if 0 <= k and k < m:
                resultat.append((i, k))
        return resultat
    ```
    ////

1. On appellera couture d’indice `j` une couture dont la position du premier pixel est `(0, j)`. Afin de déterminer une couture de basse énergie parmi toutes les coutures d’indice `j`, on met en œuvre une stratégie de type glouton.

    Pour cela, on construit la couture du haut vers le bas en sélectionnant à chaque étape le pixel d’énergie minimale parmi ceux situés immédiatement en bas à gauche, immédiatement en bas ou immédiatement en bas à droite lorsque cela est possible.

    Par exemple, on donne ci-dessous un tableau `tab_energie` d’une image de dimension 4 × 3. Les pixels de la couture d’indice `j = 1` y ont été grisés.

    ![](assets/23-NSIJ1AS1-3.2.svg){ .center-img }

    * Le premier pixel de la couture a pour position `(0, 1)`
    * Le 2^e^ pixel sera choisi parmi `[(1,0), (1,1), (1,2)]`
    * Le 3^e^ pixel sera choisi parmi `[(2,0), (2,1)]`
    * Le 4^e^ pixel sera choisi parmi `[(3,0), (3,1), (3,2)]`

    La couture d’indice 1 est donc&nbsp;: `[(0,1), (1, 0), (2, 1), (3, 2)]`

    La fonction `calcule_couture(j, tab_energie)`, ci-dessous a pour paramètres un entier `j` et le tableau des énergies `tab_energie`. Cette fonction doit renvoyer une liste de tuples représentant la couture d’indice `j` construite selon le procédé décrit précédemment.

    On pourra utiliser la fonction `indices_proches`, ainsi que la fonction `min_energie(tab_energie, indices_pixels)`, qui prend en paramètres le tableau d’énergie `tab_energie` et la liste de positions de pixels `indices_pixels`. La fonction `min_energie` renvoie le tuple `(i,j)` de la position du pixel de moindre énergie.

    Recopier et compléter le code de la fonction `calcule_couture` ci-dessous&nbsp;:

    ```python
    def calcule_couture(j, tab_energie) :
        n = len(tab_energie)     # hauteur de l'image
        m = len(tab_energie[0])  # largeur de l'image
        couture = []
        couture.append((0, j))   # premier pixel de la couture
        for i in range(1, n):    # i est l'indice de la ligne du
                                 # prochain pixel dans la couture
            ...                  # plusieurs lignes possibles

        return couture
    ```

    //// html | div.reponse
    Le prochain pixel est cherché sur la ligne `i`, autour de la colonne du dernier pixel ajouté&nbsp;:

    ```python
    def calcule_couture(j, tab_energie) :
        n = len(tab_energie)     # hauteur de l'image
        m = len(tab_energie[0])  # largeur de l'image
        couture = []
        couture.append((0, j))   # premier pixel de la couture
        for i in range(1, n):    # i est l'indice de la ligne du
                                 # prochain pixel dans la couture
            j_prec = couture[-1][1]
            candidats = indices_proches(m, i, j_prec)
            couture.append(min_energie(tab_energie, candidats))
        return couture
    ```
    ////

1. Le paramètre `j` de la fonction précédente peut prendre toutes les valeurs entières comprises entre `0` (inclus) et `m = len(tab_energie[0])` (exclu).

    Écrire une fonction `meilleure_couture(tab_energie)`, qui renvoie une couture d’énergie minimale parmi celles obtenues à l’aide de la fonction `calcule_couture`. L’algorithme consistera à parcourir tous les indices `j` et ne garde qu’une couture d’indice `j` qui soit d’énergie minimale. Pour cela, on pourra utiliser les fonctions `calcule_couture` et `calcule_energie` définies auparavant.

    //// html | div.reponse
    ```python linenums="1"
    def meilleure_couture(tab_energie):
        m = len(tab_energie[0])
        meilleure = calcule_couture(0, tab_energie)
        e_min = calcule_energie(meilleure, tab_energie)
        for j in range(1, m):
            couture = calcule_couture(j, tab_energie)
            e = calcule_energie(couture, tab_energie)
            if e < e_min:
                meilleure = couture
                e_min = e
        return meilleure
    ```
    ////

</div>
