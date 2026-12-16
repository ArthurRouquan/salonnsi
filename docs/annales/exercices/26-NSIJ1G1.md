---
hide:
  - navigation
---

[:lucide-arrow-left: Retour aux sujets](../index.md#sujets-2026){ .retour }

# Sujet 2026 Centres étrangers Jour 1

/// html | div.pdf-links
[:lucide-file-down: Sujet complet](../pdfs/26-NSIJ1G1.pdf){ download="26-NSIJ1G1.pdf" }
[:lucide-file-down: Exercice 1](../pdfs/26-NSIJ1G1-1.pdf){ download="26-NSIJ1G1-1.pdf" }
[:lucide-file-down: Exercice 2](../pdfs/26-NSIJ1G1-2.pdf){ download="26-NSIJ1G1-2.pdf" }
[:lucide-file-down: Exercice 3](../pdfs/26-NSIJ1G1-3.pdf){ download="26-NSIJ1G1-3.pdf" }
///


## Exercice 1 – Classement d’athlètes

*Cet exercice porte sur les algorithmes de tri, le parcours d’un arbre binaire de recherche et la programmation orientée objet.*

Un club d’athlétisme organise une compétition inter-scolaire regroupant quatre disciplines&nbsp;:

* le 100 mètres&nbsp;;
* le saut en longueur&nbsp;;
* le lancer du poids&nbsp;;
* le 1500 mètres.

Chaque athlète réalise une performance dans chacune de ces épreuves. Pour établir le classement final, un score global est calculé à partir de ses résultats selon des règles de conversion simples. L’objectif du programme est de modéliser ces athlètes et d’implémenter différentes méthodes de tri pour les classer du premier au dernier.

Le score d’un athlète est la somme des points obtenus dans chaque épreuve. Ces points s’obtiennent selon les règles suivantes&nbsp;:

* points du 100 m&nbsp;: $(20 - t) \times 10$ avec $t$ le temps en secondes&nbsp;;
* points du saut en longueur&nbsp;: $d \times 20$ avec $d$ la distance en mètres&nbsp;;
* points du lancer de poids&nbsp;: $d \times 10$ avec $d$ la distance en mètres&nbsp;;
* points du 1500 m&nbsp;: $(500 - t) \times 1$ avec $t$ le temps en secondes.

### Partie A&nbsp;: dictionnaire et tri

<div class="sl-steps" markdown>

1. L’athlète Alex a réalisé les performances suivantes&nbsp;:

    * 100 m&nbsp;: 13.0 s&nbsp;;
    * saut en longueur&nbsp;: 5.2 m&nbsp;;
    * lancer de poids&nbsp;: 9.0 m&nbsp;;
    * 1500 m&nbsp;: 310.0 s.

    Calculer le score total de l’athlète.

    //// html | div.reponse
    * 100 m&nbsp;: $(20 - 13) \times 10 = 70$&nbsp;;
    * longueur&nbsp;: $5{,}2 \times 20 = 104$&nbsp;;
    * poids&nbsp;: $9 \times 10 = 90$&nbsp;;
    * 1500 m&nbsp;: $500 - 310 = 190$.

    Le score total d’Alex est $70 + 104 + 90 + 190 = 454$.
    ////

</div>

Pour faire le calcul des points obtenus à une épreuve, on dispose de la fonction `nb_points` ci-dessous&nbsp;:

```python linenums="1"
def nb_points(epreuve, valeur):
    points = 0
    if epreuve == '100m':
        points = (20 - valeur) * 10
    elif epreuve == 'longueur':
        ...
    elif epreuve == 'poids':
        ...
    elif epreuve == '1500m':
        ...
    return ...
```

<div class="sl-steps" start="2" markdown>

2. Recopier et compléter les lignes 6, 8, 10 et 11 de la fonction `nb_points`.

    //// html | div.reponse
    ```python linenums="1"
    def nb_points(epreuve, valeur):
        points = 0
        if epreuve == '100m':
            points = (20 - valeur) * 10
        elif epreuve == 'longueur':
            points = valeur * 20
        elif epreuve == 'poids':
            points = valeur * 10
        elif epreuve == '1500m':
            points = (500 - valeur) * 1
        return points
    ```
    ////

</div>

Les performances d’un athlète sont regroupées dans un dictionnaire dont les clés sont les différentes épreuves. Chaque athlète est représenté par un dictionnaire qui stocke son nom, ses performances et son score. Tous les athlètes sont regroupés dans une liste.

On donne ci-dessous un exemple d’une liste d’athlètes avant le calcul des scores.

```python
l_athletes = [
    {'nom': 'Alex',
     'performances': {'100m': 13.0, 'longueur': 5.2, 'poids': 9.0, '1500m': 310.0},
     'score': 0
    },
    {'nom': 'Anna',
     'performances': {'100m': 12.2, 'longueur': 5.8, 'poids': 8.5, '1500m': 230.0},
     'score': 0
    },
    {'nom': 'Rayan',
     'performances': {'100m': 13.5, 'longueur': 5.0, 'poids': 9.5, '1500m': 205.0},
     'score': 0
    }
]
```

Pour faire le calcul du score obtenu par un athlète, on dispose de la fonction `score` ci-dessous&nbsp;:

```python linenums="1"
def score(athlete):
    total = 0
    performances = athlete[...]
    for epreuve in performances:
        valeur = performances[...]
        total += ...
    athlete['score'] = total
```

<div class="sl-steps" start="3" markdown>

3. Recopier et compléter les lignes 3, 5 et 6 de la fonction `score`.

    //// html | div.reponse
    ```python linenums="1"
    def score(athlete):
        total = 0
        performances = athlete['performances']
        for epreuve in performances:
            valeur = performances[epreuve]
            total += nb_points(epreuve, valeur)
        athlete['score'] = total
    ```
    ////

</div>

Pour obtenir le classement des athlètes du plus grand score au plus petit score, on réorganise la liste `l` des athlètes avec la fonction `classer(l)` qui prend en paramètre la liste `l` d’athlètes&nbsp;:

```python linenums="1"
def classer(l):
    n = len(l)
    for i in range(n):
        max_index = i
        for j in range(i + 1, n):
            if ...:
                max_index = j
        temp = l[i]
        l[i] = l[max_index]
        l[max_index] = temp
```

<div class="sl-steps" start="4" markdown>

4. Recopier et compléter la ligne 6 de la fonction `classer`.

    //// html | div.reponse
    ```python linenums="6"
                if l[j]['score'] > l[max_index]['score']:
    ```
    ////

5. Parmi les propositions suivantes, choisir celle qui correspond au type de tri effectué par la fonction `classer`&nbsp;: tri par insertion, tri par sélection, tri à bulles, tri fusion.

    //// html | div.reponse
    C’est un **tri par sélection**&nbsp;: à chaque tour, on sélectionne le plus grand score parmi les éléments restants et on l’échange avec l’élément d’indice `i`.
    ////

6. Donner le coût de la fonction `classer`, c’est-à-dire le nombre de comparaisons d’éléments de la liste, en fonction de la taille de la liste.

    //// html | div.reponse
    Pour `i` fixé, la boucle interne fait $n - 1 - i$ comparaisons. Au total&nbsp;:

    $$(n - 1) + (n - 2) + \dots + 1 + 0 = \frac{n(n-1)}{2}$$

    Le coût est **quadratique**, en $O(n^2)$.
    ////

</div>

### Partie B&nbsp;: arbre binaire de recherche

Une nouvelle approche est adoptée, fondée sur la programmation orientée objet et la mise en œuvre d’un arbre binaire de recherche, afin de modéliser les athlètes et de produire leur classement automatique en fonction de leur score.

```python linenums="1"
class Athlete:
    def __init__(self, nom, m100, longueur, poids, m1500):
        self.nom = nom
        self.m100 = m100
        self.longueur = longueur
        self.poids = poids
        self.m1500 = m1500
        self.score = self.calculer_score()

    def calculer_score(self):
        ...
```

<div class="sl-steps" start="7" markdown>

7. Créer l’objet `alex` qui modélise l’athlète Alex avec ses performances données à la question 1.

    //// html | div.reponse
    ```python
    alex = Athlete('Alex', 13.0, 5.2, 9.0, 310.0)
    ```
    ////

8. Écrire le code de la méthode `calculer_score()`.

    //// html | div.reponse
    ```python
    def calculer_score(self):
        return ((20 - self.m100) * 10
                + self.longueur * 20
                + self.poids * 10
                + (500 - self.m1500))
    ```
    ////

</div>

Une fois créés, les athlètes sont insérés dans un arbre binaire de recherche. Chaque athlète y constitue un nœud, positionné selon son score de manière à assurer la propriété suivante&nbsp;: pour chaque athlète, tous les athlètes de son sous-arbre gauche ont un score strictement plus petit et tous les athlètes de son sous-arbre droit un score plus grand ou égal.

<div class="sl-steps" start="9" markdown>

9. Dessiner l’arbre obtenu après l’insertion, dans l’ordre, des six athlètes suivants.

    /// html | div.center-table
    | Ordre | Nom | Score |
    |:---:|:---:|:---:|
    | 1 | Martin | 354 |
    | 2 | Lena | 351 |
    | 3 | Rayan | 350 |
    | 4 | Yanis | 355 |
    | 5 | Ninon | 351 |
    | 6 | Ana | 356 |
    ///

    //// html | div.reponse
    ![](assets/26-NSIJ1G1-1.1C.svg){ .center-img }

    Ninon (351) a le même score que Lena&nbsp;: elle va dans le sous-arbre **droit** de Lena (score plus grand ou égal).
    ////

</div>

La classe `Noeud` assure l’organisation structurée des athlètes dans un arbre binaire de recherche.

```python linenums="1"
class Noeud:
    def __init__(self, athlete):
        self.valeur = athlete
        self.gauche = None
        self.droite = None

    def inserer(self, athlete):
        if athlete.score < self.valeur.score:
            if self.gauche == ...:
                self.gauche = Noeud(athlete)
            else:
                ...
        else:
            if self.droite == ...:
                self.droite = Noeud(athlete)
            else:
                ...
```

<div class="sl-steps" start="10" markdown>

10. Recopier et compléter le code de la méthode `inserer`.

    //// html | div.reponse
    ```python linenums="7"
        def inserer(self, athlete):
            if athlete.score < self.valeur.score:
                if self.gauche == None:
                    self.gauche = Noeud(athlete)
                else:
                    self.gauche.inserer(athlete)
            else:
                if self.droite == None:
                    self.droite = Noeud(athlete)
                else:
                    self.droite.inserer(athlete)
    ```
    ////

</div>

On ajoute la méthode ci-dessous à la classe `Noeud`, qui permet de classer les athlètes de manière décroissante.

```python linenums="1"
def classer(self, classement=None):
    if classement is None:
        classement = []
    if self.droite is not None:
        self.droite.classer(classement)
    classement.append(self.valeur.nom)
    if self.gauche is not None:
        self.gauche.classer(classement)
    return classement
```

<div class="sl-steps" start="11" markdown>

11. Expliquer quel type de parcours est mis en œuvre dans la méthode `classer`, et préciser dans quel ordre sont explorés les nœuds et comment cela permet de classer les athlètes en fonction de leur score.

    //// html | div.reponse
    C’est un **parcours en profondeur infixe**, mais «&nbsp;inversé&nbsp;»&nbsp;: on explore d’abord le sous-arbre droit, puis le nœud lui-même, puis le sous-arbre gauche. Dans un ABR, le sous-arbre droit contient les scores plus grands et le sous-arbre gauche les plus petits&nbsp;: les noms sont donc ajoutés par **score décroissant**. Sur l’arbre de la question 9, on obtient `#!py ['Ana', 'Yanis', 'Martin', 'Ninon', 'Lena', 'Rayan']`.
    ////

12. Donner un avantage et un inconvénient des deux approches utilisées pour classer les athlètes&nbsp;:

    * utiliser des dictionnaires et un tri&nbsp;;
    * utiliser un arbre binaire de recherche (approche objet avec insertion dans un arbre binaire).

    //// html | div.reponse
    * **Dictionnaires et tri**&nbsp;: code simple et structure facile à manipuler&nbsp;; mais le tri par sélection est quadratique, et il faut retrier toute la liste à chaque nouvel athlète.
    * **ABR**&nbsp;: chaque insertion ne coûte que la hauteur de l’arbre (de l’ordre de $\log_2 n$ si l’arbre est équilibré) et le classement s’obtient à tout moment par un simple parcours, en $O(n)$&nbsp;; mais le code est plus complexe, et si les athlètes arrivent dans l’ordre des scores l’arbre dégénère en peigne et l’insertion devient linéaire.
    ////

</div>

## Exercice 2 – Chiffrement de Polybe

*Cet exercice porte sur la sécurisation des communications et la programmation.*

Le chiffrement de Polybe est un algorithme de chiffrement par substitution qui utilise un tableau dans lequel sont réparties les 26 lettres de l’alphabet et les 10 chiffres.

Exemple de tableau&nbsp;:

<div class="center-table" markdown>
| | 1 | 2 | 3 | 4 | 5 | 6 |
|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| **1** | Q | 7 | A | X | 2 | J |
| **2** | 9 | E | H | 0 | R | M |
| **3** | L | Z | 4 | W | D | O |
| **4** | 6 | V | N | B | 8 | K |
| **5** | P | Y | 1 | S | T | F |
| **6** | G | C | 3 | I | U | 5 |
</div>

Chaque caractère est alors associé à un couple d’entiers construit à partir de sa position dans le tableau. Dans l’exemple ci-dessus, la lettre N située ligne 4, colonne 3 est associée au couple d’entiers (4,&nbsp;3).

Avec la répartition donnée dans le tableau ci-dessus, le message NSI sera chiffré sous la forme (4,&nbsp;3) (5,&nbsp;4) (6,&nbsp;4).

<div class="sl-steps" markdown>

1. Déchiffrer le message (6,&nbsp;2) (3,&nbsp;6) (3,&nbsp;5) (2,&nbsp;2) en utilisant la grille ci-dessus.

    //// html | div.reponse
    (6,&nbsp;2) → C, (3,&nbsp;6) → O, (3,&nbsp;5) → D, (2,&nbsp;2) → E&nbsp;: le message est **CODE**.
    ////

</div>

Une façon simple de construire un tableau consiste à choisir un mot qu’on appellera clé, à écrire cette clé dans le tableau puis à compléter avec les autres lettres dans l’ordre alphabétique, et enfin avec les chiffres de 0 à 9 par ordre croissant. Dans tout l’exercice, la clé utilisée sera toujours composée de lettres différentes, sans aucune répétition.

Exemple&nbsp;: avec la clé `2048ALGORITHMES`, l’ordre d’insertion des caractères dans le tableau est `2048ALGORITHMESBCDFJKNPQUVWXYZ135679`, la grille obtenue est donc&nbsp;:

<div class="center-table" markdown>
| | 1 | 2 | 3 | 4 | 5 | 6 |
|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| **1** | 2 | 0 | 4 | 8 | A | L |
| **2** | G | O | R | I | T | H |
| **3** | M | E | S | B | C | D |
| **4** | F | J | K | N | P | Q |
| **5** | U | V | W | X | Y | Z |
| **6** | 1 | 3 | 5 | 6 | 7 | 9 |
</div>

<div class="sl-steps" start="2" markdown>

2. Chiffrer le message BAC avec la clé `SECURITY1024`.

    //// html | div.reponse
    L’ordre d’insertion est `SECURITY1024` puis les lettres restantes `ABDFGHJKLMNOPQVWXZ` puis les chiffres restants `356789`&nbsp;:

    /// html | div.center-table
    | | 1 | 2 | 3 | 4 | 5 | 6 |
    |:---:|:---:|:---:|:---:|:---:|:---:|:---:|
    | **1** | S | E | C | U | R | I |
    | **2** | T | Y | 1 | 0 | 2 | 4 |
    | **3** | A | B | D | F | G | H |
    | **4** | J | K | L | M | N | O |
    | **5** | P | Q | V | W | X | Z |
    | **6** | 3 | 5 | 6 | 7 | 8 | 9 |
    ///

    BAC est chiffré en **(3,&nbsp;2) (3,&nbsp;1) (1,&nbsp;3)**.
    ////

3. Expliquer pourquoi le chiffrement de Polybe peut être qualifié de symétrique.

    //// html | div.reponse
    La **même clé** (donc la même grille) sert à chiffrer et à déchiffrer&nbsp;: l’émetteur et le destinataire doivent partager ce secret.
    ////

</div>

Le code de la fonction `generer_ordre` est fourni ci-dessous&nbsp;:

```python linenums="1"
def generer_ordre(cle):
    ordre_insertion = cle
    alphabet = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789'
    for lettre in alphabet:
        if lettre not in ordre_insertion:
            ordre_insertion = ordre_insertion + lettre
    return ordre_insertion
```

<div class="sl-steps" start="4" markdown>

4. Quel sera le résultat de l’appel `generer_ordre('AXU7')`&nbsp;?

    //// html | div.reponse
    `#!py 'AXU7BCDEFGHIJKLMNOPQRSTVWYZ012345689'`

    On ajoute à la clé toutes les lettres sauf A, U et X, puis tous les chiffres sauf 7.
    ////

5. Coder la fonction `grille_vide(n)` qui renvoie un tableau de `n` lignes constituées chacune de `n` chaînes de caractères vides. Par exemple, l’appel `grille_vide(3)` renvoie `#!py [['', '', ''], ['', '', ''], ['', '', '']]`.

    //// html | div.reponse
    ```python
    def grille_vide(n):
        return [['' for j in range(n)] for i in range(n)]
    ```
    ////

</div>

Le code de la fonction `generer_grille` est fourni ci-dessous&nbsp;:

```python linenums="1"
def generer_grille(cle):
    ordre_insertion = generer_ordre(cle)
    grille = grille_vide(6)
    indice = 0
    for i in range(...):
        for j in range(...):
            grille[i][j] = ...
            indice = indice + 1
    return grille
```

<div class="sl-steps" start="6" markdown>

6. Recopier et compléter les lignes 5, 6 et 7 de la fonction `generer_grille` qui prend en paramètre la clé et renvoie un tableau représentant la grille.

    //// html | div.reponse
    ```python linenums="5"
        for i in range(6):
            for j in range(6):
                grille[i][j] = ordre_insertion[indice]
    ```
    ////

7. Recopier et compléter la ligne 5 de la fonction `dechiffrer` qui prend en paramètres une clé et le message chiffré sous la forme d’un tableau de tuples puis renvoie le message déchiffré sous la forme d’une chaîne de caractères. Par exemple, comme NSI se chiffre en (4,&nbsp;4) (3,&nbsp;3) (2,&nbsp;4) avec la clé `2048ALGORITHMES`, l’appel `dechiffrer('2048ALGORITHMES', [(4, 4), (3, 3), (2, 4)])` renvoie `#!py 'NSI'`.

    ```python linenums="1"
    def dechiffrer(cle, message):
        resultat = ''
        grille = generer_grille(cle)
        for t in message:
            resultat = resultat + grille[...][...]
        return resultat
    ```

    //// html | div.reponse
    Les lignes et colonnes sont numérotées à partir de 1, les indices Python à partir de 0&nbsp;:

    ```python linenums="5"
            resultat = resultat + grille[t[0] - 1][t[1] - 1]
    ```
    ////

</div>

On souhaite maintenant écrire une fonction `chiffrer`. Pour éviter d’avoir à parcourir la grille pour chaque lettre du message à chiffrer, on va construire un dictionnaire dont les clés sont les lettres de l’alphabet et les 10 chiffres et dont les valeurs sont les positions associées dans la grille sous forme de tuples.

Par exemple, le début du dictionnaire associé à la grille qui correspond à la clé `2048ALGORITHMES` est&nbsp;: `#!py {'2': (1, 1), '0': (1, 2), '4': (1, 3), '8': (1, 4), 'A': (1, 5) ... }`

<div class="sl-steps" start="8" markdown>

8. Écrire la fonction `generer_dico` prenant en paramètre la clé et renvoyant le dictionnaire associé.

    //// html | div.reponse
    ```python
    def generer_dico(cle):
        grille = generer_grille(cle)
        dico = {}
        for i in range(6):
            for j in range(6):
                dico[grille[i][j]] = (i + 1, j + 1)
        return dico
    ```
    ////

9. Écrire la fonction `chiffrer` qui prend en paramètre la clé et le message puis renvoie le message chiffré sous forme de liste de tuples.

    //// html | div.reponse
    ```python
    def chiffrer(cle, message):
        dico = generer_dico(cle)
        resultat = []
        for caractere in message:
            resultat.append(dico[caractere])
        return resultat
    ```
    ////

</div>

Alice souhaite envoyer des informations secrètes à Bob chaque jour. Pour cela, ils décident d’utiliser le chiffrement de Polybe et pour plus de sécurité, ils changeront de clé quotidiennement. Alice propose à Bob d’utiliser des méthodes de chiffrement asymétriques pour s’échanger la clé.

<div class="sl-steps" start="10" markdown>

10. Expliquer la différence entre un algorithme de chiffrement symétrique et un algorithme de chiffrement asymétrique.

    //// html | div.reponse
    * **Symétrique**&nbsp;: une seule clé secrète, partagée par les deux interlocuteurs, sert à chiffrer et à déchiffrer. Il faut donc pouvoir échanger cette clé de façon sûre.
    * **Asymétrique**&nbsp;: chacun possède une paire de clés liées. La clé **publique**, connue de tous, sert à chiffrer&nbsp;; seule la clé **privée** correspondante, gardée secrète par son propriétaire, permet de déchiffrer.

    C’est pourquoi Alice peut envoyer chaque jour la nouvelle clé de Polybe chiffrée avec la clé publique de Bob&nbsp;: seul Bob pourra la lire.
    ////

</div>

## Exercice 3 – Démineur

*Cet exercice porte sur la programmation orientée objet, la récursivité et les bases de données relationnelles.*

Le champ de mines du démineur est représenté par une grille.

Chaque case de cette grille peut cacher une mine, ou être vide.

Le déroulement du jeu&nbsp;:

* si on choisit une case libre qui a au moins une mine dans une case voisine, un chiffre apparaît. Ce chiffre indique combien de mines se trouvent dans les cases voisines. Une case a au maximum 8 cases voisines&nbsp;;
* si on choisit une case vide dont toutes les cases voisines sont vides, la case s’affiche vide. Ensuite, le jeu dévoile automatiquement toutes les cases vides voisines, et ainsi de suite, jusqu’à ce qu’il rencontre des cases avec des chiffres&nbsp;;
* la fin de la partie&nbsp;: si on choisit une mine, la partie est perdue. Si on découvre toutes les cases libres, la partie est gagnée.

![](assets/26-NSIJ1G1-3.1.svg){ .center-img }
/// caption
Figure 1. Une grille 6×7 du démineur avec les informations du jeu.
///

La figure 1 représente une grille du jeu du démineur de 6 lignes (hauteur) et de 7 colonnes (largeur), où l’on a dévoilé la position des 8 mines de la grille représentées par l’entier relatif -1 ainsi que les informations utiles au joueur qui lui seront dévoilées au fur et à mesure du jeu.

* La case de coordonnées (1,&nbsp;2) contient le chiffre 3 car elle a trois de ses cases voisines qui contiennent une mine&nbsp;: les cases (0,&nbsp;1), (2,&nbsp;2) et (1,&nbsp;3).
* La case (3,&nbsp;6) contient le chiffre 0 car aucune case qui lui est voisine ne contient de mine.

### Partie A&nbsp;: la classe `Demineur`

On propose de programmer le jeu du démineur à l’aide du langage de programmation Python. On utilise alors le paradigme de programmation orienté objet. On donne un extrait de la classe `Demineur` suivante.

```python linenums="1"
class Demineur :
    def __init__(self, hauteur, largeur, pourcentage_mines):
        '''
        Pour un pourcentage de 15,6 on donnera au paramètre
        pourcentage_mines la valeur de 0.156.
        '''
        assert ..., 'Le pourcentage de mines doit être compris entre 10% et 30%.'
        ...hauteur = hauteur
        ...largeur = largeur
        ...pourcentage_mines = pourcentage_mines
```

<div class="sl-steps" markdown>

1. Recopier et compléter la ligne 7 de l’assertion pour que le pourcentage de mines respecte la précondition recommandée.

    //// html | div.reponse
    ```python linenums="7"
            assert 0.1 <= pourcentage_mines <= 0.3, 'Le pourcentage de mines doit être compris entre 10% et 30%.'
    ```
    ////

2. Recopier et compléter les lignes 8, 9 et 10 et compléter les pointillés avec le code manquant.

    //// html | div.reponse
    ```python linenums="8"
            self.hauteur = hauteur
            self.largeur = largeur
            self.pourcentage_mines = pourcentage_mines
    ```
    ////

</div>

On donne les pourcentages suivants, conçus pour offrir un bon équilibre entre challenge et jouabilité.

* Débutant&nbsp;: grille de 8×8 avec 10 mines, ce qui représente environ 15,6&nbsp;% de mines.
* Intermédiaire&nbsp;: grille de 16×16 cases avec 40 mines, ce qui représente environ 15,6&nbsp;% de mines.
* Expert&nbsp;: grille de 30×16 cases avec 99 mines, ce qui représente environ 20,6&nbsp;% de mines.

<div class="sl-steps" start="3" markdown>

3. Créer une instance `demineur_intermediaire` de la classe `Demineur` en respectant les recommandations pour le niveau de jeu intermédiaire pour le jeu du démineur.

    //// html | div.reponse
    ```python
    demineur_intermediaire = Demineur(16, 16, 0.156)
    ```
    ////

</div>

### Partie B&nbsp;: création de la grille du démineur

La grille du jeu du démineur peut être modélisée par un objet Python de type `list`. Par exemple une grille vide d’un démineur de hauteur 3 et de largeur 5 peut être représentée par l’objet Python suivant&nbsp;:

```python
grille_vide = [[0, 0, 0, 0, 0], [0, 0, 0, 0, 0], [0, 0, 0, 0, 0]]
```

<div class="sl-steps" start="4" markdown>

4. Recopier et compléter la méthode `grille_demineur_vide` de la classe `Demineur` qui permet d’initialiser une grille vide du jeu.

    ```python
    def grille_demineur_vide(self):
        return [[0 for _ in range(...)] for _ in range(...)]
    ```

    //// html | div.reponse
    La grille est une liste de `hauteur` lignes, chacune de `largeur` cases&nbsp;:

    ```python
    def grille_demineur_vide(self):
        return [[0 for _ in range(self.largeur)] for _ in range(self.hauteur)]
    ```
    ////

</div>

On ajoute dans le constructeur de la classe `Demineur` l’attribut `grille_demineur` qui va permettre d’initialiser une grille vide.

```python
self.grille_demineur = self.grille_demineur_vide()
```

Les mines doivent être placées de façon aléatoire dans la grille et seront représentées par l’entier relatif -1.

On donne alors une méthode `placer_mines`, incomplète, de la classe `Demineur`.

```python linenums="1"
def placer_mines(self):
    '''
    Cette fonction doit placer de façon aléatoire les mines dans la
    grille.
    Une mine sera représentée par le nombre -1.
    La méthode permet de mettre à jour l'attribut grille_demineur
    '''
    compteur_mines = 0 # Nombre de mines placées dans la grille.
    # nombre_bombes contient le nombre de mines à placer dans la grille.
    nombre_bombes = self.largeur*self.hauteur \
                    *self.pourcentage_mines
    while compteur_mines < nombre_bombes:
        ligne = randint(0, self.hauteur - 1)
        colonne = randint(0, ...)
        if self.grille_demineur[...][...] == 0:
            self.grille_demineur[...][...] = -1
            compteur_mines = ...
```

La documentation Python donne les informations suivantes&nbsp;:

```pycon
>>> from random import randint
>>> help(randint)
Help on method randint in module random:
randint(a, b) method of random.Random instance
    Return random integer in range [a, b], including both end points.
```

<div class="sl-steps" start="5" markdown>

5. Recopier et compléter les lignes 14, 15, 16 et 17 de la méthode `placer_mines` de la classe `Demineur`.

    //// html | div.reponse
    ```python linenums="14"
            colonne = randint(0, self.largeur - 1)
            if self.grille_demineur[ligne][colonne] == 0:
                self.grille_demineur[ligne][colonne] = -1
                compteur_mines = compteur_mines + 1
    ```

    Le test de la ligne 15 évite de placer deux mines sur la même case&nbsp;: dans ce cas on recommence le tirage sans incrémenter le compteur.
    ////

</div>

On dispose des deux méthodes suivantes.

```python
def voisines(self, coordonnees_case):
    '''
    La méthode voisines renvoie les coordonnées des cases voisines de la case de la grille
    dont les coordonnées sont données par le tuple coordonnees_case passé en paramètre.
    Cette méthode renvoie une liste de tuple.

    >>> demineur_1 = Demineur(3, 5,0.20)
    >>> demineur_1.voisines((0, 0))
    [(1, 1), (1, 0), (0, 1)]
    >>> demineur_1.voisines((1, 2))
    [(0, 1), (0, 3), (0, 2), (2, 1), (2, 3), (2, 2), (1, 1), (1, 3)]
    '''

def nombre_voisines_avec_mines(self, coordonnees_case):
    '''
    La méthode nombre_voisine_avec_mines renvoie le nombre de cases voisines contenant une mine
    à la case dont les coordonnées sont passés en paramètre(coordonnees_case) à la fonction.
    '''
```

<div class="sl-steps" start="6" markdown>

6. Écrire le code Python de la méthode `nombre_voisines_avec_mines`. On ne demande pas d’écrire le code de la méthode `voisines`.

    //// html | div.reponse
    ```python
    def nombre_voisines_avec_mines(self, coordonnees_case):
        nb = 0
        for (i, j) in self.voisines(coordonnees_case):
            if self.grille_demineur[i][j] == -1:
                nb = nb + 1
        return nb
    ```
    ////

7. Écrire une méthode `generer_demineur` qui permet de mettre à jour l’attribut `grille_demineur` pour que chaque cellule ne contenant pas de mine contienne le nombre de mines qui lui sont voisines.

    Par exemple&nbsp;:

    ```pycon
    >>> demineur_nsi = Demineur(6, 6, 0.278)
    >>> demineur_nsi.generer_demineur()
    >>> demineur_nsi.grille_demineur
    [[2, -1, 2, 1, 2, 1], [2, -1, 4, -1, 2, -1], [2, 3, -1, 2, 2, 1], [2, -1, 2, 2, 1, 1], [-1, 3, 2, 2, -1, 2], [1, 2, -1, 2, 2, -1]]
    ```

    ![](assets/26-NSIJ1G1-3.2.svg){ .center-img }
    /// caption
    Figure 2. Représentation de la grille 6×6 du démineur de l’exemple précédent.
    ///

    //// html | div.reponse
    D’après l’exemple, la méthode commence par placer les mines, puis calcule les nombres&nbsp;:

    ```python
    def generer_demineur(self):
        self.placer_mines()
        for i in range(self.hauteur):
            for j in range(self.largeur):
                if self.grille_demineur[i][j] != -1:
                    self.grille_demineur[i][j] = self.nombre_voisines_avec_mines((i, j))
    ```

    Il faut que toutes les mines soient placées avant de compter les voisines, sinon le compte serait faux.
    ////

</div>

### Partie C&nbsp;: l’interface utilisateur du jeu du démineur

Les parties précédentes ont permis la création d’une grille du démineur. L’utilisateur se verra afficher une grille où les informations de la grille ne seront pas apparentes. Le joueur fait le choix d’une case et en fonction de ce choix des cases seront découvertes.

* Si la case contient une mine toutes les cases sont alors dévoilées.
* Dans le cas contraire une ou plusieurs cases seront dévoilées.

![](assets/26-NSIJ1G1-3.3.svg){ .center-img }
/// caption
Figure 3. Gérer le visuel du joueur.
///

Sur la figure 3 on peut lire&nbsp;:

* sur la grille de gauche, les informations du démineur&nbsp;;
* sur la grille au centre, le visuel présenté au joueur, aucune information n’est visible au départ du jeu&nbsp;;
* sur la grille de droite, les informations révélées quand le joueur a choisi la case de coordonnées (0,&nbsp;3).

On propose de modéliser la visibilité des cellules pour l’utilisateur de la façon suivante.

![](assets/26-NSIJ1G1-3.4.svg){ .center-img }
/// caption
Figure 4. Évolution de la grille de visibilité.
///

Une grille est utilisée pour connaître l’état de visibilité de l’information des cases.

* `#!py False`&nbsp;: l’information de la case n’est pas visible par l’utilisateur.
* `#!py True`&nbsp;: l’information de la case est visible à l’utilisateur.

Si on considère la figure 4, le constructeur de la classe `Demineur` initialisera l’attribut `grille_visibilite` avec `#!py [[False for _ in range(6)] for _ in range(6)]`.

<div class="sl-steps" start="8" markdown>

8. Écrire une méthode `visibilite` de la classe `Demineur` qui permettrait de mettre à jour l’attribut `grille_visibilite` en fonction du choix de l’utilisateur d’une case du démineur. On pourra utiliser la récursivité.

    //// html | div.reponse
    ```python
    def visibilite(self, coordonnees_case):
        i, j = coordonnees_case
        if self.grille_visibilite[i][j]:
            return  # case déjà dévoilée : rien à faire
        if self.grille_demineur[i][j] == -1:
            # mine : la partie est perdue, on dévoile tout
            self.grille_visibilite = [[True for _ in range(self.largeur)]
                                      for _ in range(self.hauteur)]
            return
        self.grille_visibilite[i][j] = True
        if self.grille_demineur[i][j] == 0:
            # case vide : on dévoile récursivement ses voisines
            for case in self.voisines(coordonnees_case):
                self.visibilite(case)
    ```

    La récursivité s’arrête sur les cases portant un chiffre (on les dévoile sans continuer) et sur les cases déjà visibles, ce qui évite de tourner en rond entre deux cases vides voisines. Une case vide n’a aucune mine autour d’elle&nbsp;: les appels récursifs ne tombent donc jamais sur une mine.
    ////

</div>

### Partie D&nbsp;: jouer en ligne au démineur

Dans cette partie, on pourra utiliser les clauses du langage SQL pour&nbsp;:

* construire des requêtes d’interrogation à l’aide de `#!sql SELECT`, `#!sql FROM`, `#!sql WHERE` (avec les opérateurs logiques `#!sql AND`, `#!sql OR`) et `#!sql JOIN ... ON`&nbsp;;
* construire des requêtes d’insertion et de mise à jour à l’aide de `#!sql UPDATE`, `#!sql INSERT` et `#!sql DELETE`&nbsp;;
* affiner les recherches à l’aide de `#!sql DISTINCT` et `#!sql ORDER BY`.

On donne la possibilité aux joueurs d’enregistrer les scores en ligne pour le jeu du démineur.

On dispose d’une base de données relationnelle avec les tables suivantes.

* `#!sql Joueur`&nbsp;: enregistrement du pseudo et du mot de passe de connexion du joueur.

<div class="center-table" markdown>
| id_joueur | pseudo | mot_de_passe |
|:---:|:---:|:---:|
| 1 | Grimdal | EgxGB6a3bRinllon |
| 2 | Raptor | J17NtfMS3Dudjjln |
| 3 | PetiteFée | UuukBSvj01VrGoGD |
| 4 | Kirna | 7NcDFPNl0Xy1MEPb |
</div>
/// caption
Table `Joueur`
///

* `#!sql Meilleur_score`&nbsp;: enregistrement du meilleur score d’un joueur pour chaque niveau joué.

<div class="center-table" markdown>
| joueur | niveau | score | temps |
|:---:|:---:|:---:|:---:|
| 1 | facile | 1200 | 72 |
| 2 | expert | 1196 | 366 |
| 3 | intermédiaire | 997 | 230 |
| 2 | intermédiaire | 997 | 200 |
| 4 | expert | 1097 | 400 |
</div>
/// caption
Table `Meilleur_score`
///

* `#!sql Demineur`&nbsp;: enregistrement des caractéristiques de chaque niveau du démineur.

<div class="center-table" markdown>
| niveau | dimension | pourcentage_mines |
|:---:|:---:|:---:|
| facile | 8x8 | 15.6 |
| intermédiaire | 16x16 | 15.6 |
| expert | 30x16 | 20.6 |
</div>
/// caption
Table `Demineur`
///

<div class="sl-steps" start="9" markdown>

9. Donner les clés étrangères de la table `#!sql Meilleur_score` en précisant pour chacune d’elles à quelle clé primaire elle fait référence.

    //// html | div.reponse
    * `joueur` référence la clé primaire `id_joueur` de la table `#!sql Joueur`&nbsp;;
    * `niveau` référence la clé primaire `niveau` de la table `#!sql Demineur`.
    ////

</div>

Une requête envoyée à la base de données a renvoyé la réponse suivante.

<div class="center-table" markdown>
| niveau | score |
|:---:|:---:|
| expert | 1196 |
| intermédiaire | 997 |
</div>

<div class="sl-steps" start="10" markdown>

10. Donner une requête qui permet d’obtenir les informations du tableau précédent.

    //// html | div.reponse
    Ce sont les meilleurs scores du joueur 2 (Raptor)&nbsp;:

    ```sql
    SELECT niveau, score
    FROM Meilleur_score
    WHERE joueur = 2;
    ```
    ////

</div>

Kirna change son mot de passe par `cGhhxDE4` en place de `7NcDFPNl0Xy1MEPb`.

<div class="sl-steps" start="11" markdown>

11. Écrire la requête qui permet de mettre à jour la table `#!sql Joueur`.

    //// html | div.reponse
    ```sql
    UPDATE Joueur
    SET mot_de_passe = 'cGhhxDE4'
    WHERE pseudo = 'Kirna';
    ```
    ////

</div>

On donne la requête suivante.

```sql
SELECT pseudo FROM Joueur
JOIN Meilleur_score
ON Joueur.id_joueur = Meilleur_score.joueur
WHERE niveau = 'expert' AND score > 1000 AND temps < 400;
```

<div class="sl-steps" start="12" markdown>

12. Donner le résultat de cette requête.

    //// html | div.reponse
    Deux lignes concernent le niveau expert&nbsp;: le joueur 2 (1196 points en 366 s) et le joueur 4 (1097 points en 400 s). Le second est exclu car son temps n’est pas strictement inférieur à 400. Le résultat est&nbsp;:

    /// html | div.center-table
    | pseudo |
    |:---:|
    | Raptor |
    ///
    ////

</div>

Une erreur a été faite à la création de la table `#!sql Demineur`. Le niveau facile doit être désigné par le mot débutant.

<div class="sl-steps" start="13" markdown>

13. Écrire les requêtes qui permettent de corriger la base de données.

    //// html | div.reponse
    `niveau` est la clé primaire de `#!sql Demineur` et elle est référencée par `#!sql Meilleur_score`&nbsp;: on ne peut pas la modifier directement sans rompre l’intégrité référentielle. On crée d’abord le nouveau niveau, on y rattache les scores, puis on supprime l’ancien&nbsp;:

    ```sql
    INSERT INTO Demineur VALUES ('débutant', '8x8', 15.6);

    UPDATE Meilleur_score
    SET niveau = 'débutant'
    WHERE niveau = 'facile';

    DELETE FROM Demineur
    WHERE niveau = 'facile';
    ```
    ////

</div>
