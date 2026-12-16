---
hide:
  - navigation
---

[:lucide-arrow-left: Retour aux sujets](../index.md#sujets-2026){ .retour }

# Sujet 2026 Asie Jour 1

/// html | div.pdf-links
[:lucide-file-down: Sujet complet](../pdfs/26-NSIJ1JA1.pdf){ download="26-NSIJ1JA1.pdf" }
[:lucide-file-down: Exercice 1](../pdfs/26-NSIJ1JA1-1.pdf){ download="26-NSIJ1JA1-1.pdf" }
[:lucide-file-down: Exercice 2](../pdfs/26-NSIJ1JA1-2.pdf){ download="26-NSIJ1JA1-2.pdf" }
[:lucide-file-down: Exercice 3](../pdfs/26-NSIJ1JA1-3.pdf){ download="26-NSIJ1JA1-3.pdf" }
///


## Exercice 1 – Compagnie de danse

*Cet exercice porte sur les bases de données, la programmation de base en Python et l’algorithmique.*

La compagnie de danse *L’air de l’art* fait des présentations de spectacle. Les danseurs et danseuses d’un spectacle se déplacent donc dans une camionnette avec le matériel nécessaire.

Pour gérer la logistique, Jessica, la secrétaire de la compagnie, a mis en place une base de données.

### Partie A

La base de données permet à Jessica de relier les danseurs aux différentes chorégraphies et représentations. Pour simplifier, seules les villes seront mentionnées dans les adresses.

La base de données se schématise comme suit&nbsp;:

![](assets/26-NSIJ1JA1-1.1.svg){ .center-img }
/// caption
Figure 1. Schéma relationnel de la base.
///

* La table `#!sql personne` est composée d’un identifiant `id`, d’un `nom`, d’une `adresse` et du code postal associé `codep`.
* La table `#!sql spectacle` est composée d’un identifiant `id`, d’un `jour` de représentation (au format `AAAA-MM-JJ`), d’une adresse du `lieu`, de son code postal associé `codep` et du titre de spectacle `titre`.
* La table `#!sql choregraphie` est composée d’un `nomchore` unique, d’une `annee` de création et de l’identifiant de son `choregraphe`.
* La table `#!sql participe` associe une personne qui danse `idpersonne`, un spectacle `idspectacle` et une chorégraphie `idchoregraphie`. La clef primaire est le triplet `idpersonne`, `idspectacle` et `idchoregraphie`.
* Les clefs primaires sont soulignées et les clefs étrangères sont précédées du symbole «&nbsp;#&nbsp;».

On pourra utiliser les mots clefs du langage SQL suivants&nbsp;: `#!sql SELECT`, `#!sql DISTINCT`, `#!sql FROM`, `#!sql WHERE`, `#!sql JOIN … ON`, `#!sql UPDATE … SET`, `#!sql DELETE`, `#!sql INSERT INTO … VALUES`.

La fonction d’agrégation `#!sql COUNT()` permet de compter le nombre d’enregistrements dans une table. Par exemple, la requête SQL ci-dessous permet de connaître le nombre de lignes dans la table `ma_table`&nbsp;:

```sql
SELECT COUNT(*) FROM ma_table;
```

Un code postal est composé de cinq chiffres.

<div class="sl-steps" markdown>

1. Écrire une requête qui ajoute la chorégraphie «&nbsp;Tout autour&nbsp;» de Rachid Ouramdane (id n°&nbsp;9) datant de 2015 à la table `#!sql choregraphie`.

    //// html | div.reponse
    ```sql
    INSERT INTO choregraphie
    VALUES ('Tout autour', 2015, 9);
    ```
    ////

2. Écrire une requête qui affiche le nombre de chorégraphies de 1983.

    //// html | div.reponse
    ```sql
    SELECT COUNT(*)
    FROM choregraphie
    WHERE annee = 1983;
    ```
    ////

3. Décrire par une phrase le résultat obtenu lors de l’exécution de la requête ci-dessous&nbsp;:

    ```sql
    SELECT choregraphie.nomchore, personne.nom
    FROM choregraphie
    JOIN personne
    ON choregraphie.choregraphe = personne.id;
    ```

    //// html | div.reponse
    Elle affiche, pour chaque chorégraphie, son nom et le **nom de son chorégraphe**.
    ////

4. Écrire une requête qui affiche le nom des danseurs ayant dansé dans le spectacle ayant pour titre «&nbsp;Tout autour&nbsp;».

    //// html | div.reponse
    ```sql
    SELECT DISTINCT personne.nom
    FROM personne
    JOIN participe ON participe.idpersonne = personne.id
    JOIN spectacle ON spectacle.id = participe.idspectacle
    WHERE spectacle.titre = 'Tout autour';
    ```

    `#!sql DISTINCT` évite de répéter un danseur qui a dansé plusieurs chorégraphies ou plusieurs représentations de ce spectacle.
    ////

5. Préciser les précautions à prendre pour supprimer un spectacle de la table `#!sql spectacle`. On ne demande pas d’écrire la requête.

    //// html | div.reponse
    L’identifiant du spectacle est référencé par la clé étrangère `idspectacle` de la table `#!sql participe`. Il faut **d’abord supprimer les lignes de `participe` qui concernent ce spectacle**, sinon la suppression violerait la contrainte d’intégrité référentielle (et serait refusée par le SGBD).
    ////

</div>

### Partie B

Jessica a en charge d’amener les costumes et accessoires pour les représentations. Afin de minimiser les allers-retours, elle essaie d’optimiser le chargement de son véhicule à l’aide d’un programme.

Pour chaque représentation, elle a récupéré les informations utiles sous forme d’un dictionnaire de dictionnaires. Les sous-dictionnaires contiennent le nombre d’éléments nécessaires, le volume unitaire ainsi que le poids unitaire. Par exemple&nbsp;:

```python
dmateriel = {
    'costume_A': {'nb': 3, 'volume':2, 'poids':1},
    'costume_B': {'nb': 1, 'volume':6, 'poids':2},
    'chaise_bois': {'nb': 40, 'volume':50, 'poids':4},
    'chapeau_A': {'nb': 2, 'volume':3, 'poids':1},
    'chapeau_B': {'nb': 4, 'volume':7, 'poids':1},
}
```

<div class="sl-steps" start="6" markdown>

6. Recopier et compléter la ligne 3 du code ci-dessous afin que `n` soit égal au nombre total d’éléments nécessaires dans le dictionnaire `dmateriel`. Avec l’exemple précédent, à la fin de l’exécution du script, `n` doit valoir $3 + 1 + 40 + 2 + 4 = 50$.

    ```python linenums="1"
    n = 0
    for clef in dmateriel:
        n += dmateriel[...][...]
    ```

    //// html | div.reponse
    ```python linenums="3"
        n += dmateriel[clef]['nb']
    ```
    ////

</div>

Afin d’obtenir deux tableaux (de type `list`), l’un avec les clefs, l’autre avec les volumes associés, Jessica a écrit la fonction suivante&nbsp;:

```python linenums="1"
def tab_clefs_tab_volumes(dmatos):
    tab_clefs = []
    tab_volumes = []
    for clef, dico in dmatos.items():
        tab_clefs.append(...)
        tab_volumes.append(...)
    return tab_clefs, tab_volumes
```

L’appel `tab_clefs_tab_volumes(dmateriel)` devra renvoyer le tuple&nbsp;:

```python
(['costume_A', 'costume_B', 'chaise_bois', 'chapeau_A', 'chapeau_B'], [2, 6, 50, 3, 7])
```

<div class="sl-steps" start="7" markdown>

7. Recopier et compléter les lignes 5 et 6 pour rendre effective cette fonction.

    //// html | div.reponse
    ```python linenums="5"
            tab_clefs.append(clef)
            tab_volumes.append(dico['volume'])
    ```

    `dmatos.items()` fournit les couples (clef, valeur)&nbsp;: `dico` est le sous-dictionnaire associé à `clef`.
    ////

</div>

Pour optimiser le volume chargé dans son véhicule, Jessica se dit qu’une bonne stratégie serait de remplir son véhicule du matériel le plus volumineux en premier puis de finir de le remplir par du petit matériel.

<div class="sl-steps" start="8" markdown>

8. Préciser à quel type d’algorithme vu en cours cette stratégie fait référence.

    //// html | div.reponse
    C’est un **algorithme glouton**&nbsp;: à chaque étape, on fait le choix qui semble le meilleur sur le moment (l’objet le plus volumineux qui rentre encore), sans jamais revenir en arrière. Il ne donne pas forcément le chargement optimal.
    ////

</div>

Pour le moment, on suppose que la fonction `clefs_triees_selon_volume` prend en paramètre un dictionnaire `dmatos` contenant le matériel et renvoie la liste des clefs de `dmatos` triée dans l’ordre croissant des volumes unitaires associés à chacune des clefs. Ainsi on a&nbsp;:

```pycon
>>> clefs_triees_selon_volume(dmateriel)
['costume_A', 'chapeau_A', 'costume_B', 'chapeau_B', 'chaise_bois']
```

<div class="sl-steps" start="9" markdown>

9. Citer un algorithme de tri vu en cours et donner un ordre de grandeur de son coût en temps d’exécution en fonction de la taille $n$ de la liste à trier.

    //// html | div.reponse
    Le **tri par insertion** (ou le tri par sélection) a un coût quadratique, en $O(n^2)$ dans le pire des cas. Le **tri fusion** est plus efficace, en $O(n \log n)$.
    ////

</div>

Jessica a commencé à coder une fonction `remplissage`, qui prend en paramètres un dictionnaire `dmatos` contenant le matériel, un entier `vmax`, qui renvoie la liste des éléments à charger dans une voiture sans dépasser le volume maximal `vmax` et qui modifie `dmatos` en mettant à jour le nombre d’éléments restants.

Par exemple&nbsp;:

```pycon
>>> remplissage(dmateriel, 160)
['chaise_bois', 'chaise_bois', 'chaise_bois', 'chapeau_B', 'chapeau_A']
>>> print(dmateriel)
{
    'costume_A': {'nb': 3, 'volume':2, 'poids':1},
    'costume_B': {'nb': 1, 'volume':6, 'poids':2},
    'chaise_bois': {'nb': 37, 'volume':50, 'poids':4},
    'chapeau_A': {'nb': 1, 'volume':3, 'poids':1},
    'chapeau_B': {'nb': 3, 'volume':7, 'poids':1},
}
```

<div class="sl-steps" start="10" markdown>

10. Recopier et compléter les lignes 6 et de 11 à 15 de la fonction `remplissage` ci-dessous&nbsp;:

    ```python linenums="1"
    def remplissage(dmatos, vmax):
        vol = 0
        clefs_triees = clefs_triees_selon_volume(dmatos)
        i = len(clefs_triees)-1
        elements = []
        while i >= ... and vol < ...:
            clef = clefs_triees[i]
            if dmatos[clef]['nb'] == 0:
                i -= 1
            elif vol + dmatos[clef]['volume'] <= vmax:
                vol += ...
                elements.append(...)
                dmatos[clef]['nb'] -= 1
            else:
                ...
        return elements
    ```

    //// html | div.reponse
    ```python linenums="1"
    def remplissage(dmatos, vmax):
        vol = 0
        clefs_triees = clefs_triees_selon_volume(dmatos)
        i = len(clefs_triees)-1
        elements = []
        while i >= 0 and vol < vmax:
            clef = clefs_triees[i]
            if dmatos[clef]['nb'] == 0:
                i -= 1
            elif vol + dmatos[clef]['volume'] <= vmax:
                vol += dmatos[clef]['volume']
                elements.append(clef)
                dmatos[clef]['nb'] -= 1
            else:
                i -= 1
        return elements
    ```

    On parcourt les clefs de la plus volumineuse (indice `len - 1`) à la moins volumineuse. Si l’élément ne rentre plus, on passe à l’élément suivant, plus petit (ligne 15). Sur l’exemple&nbsp;: 3 chaises (150), une 4^e^ dépasserait&nbsp;; un chapeau B (157)&nbsp;; ni un second chapeau B ni le costume B ne rentrent&nbsp;; un chapeau A (160) et le véhicule est plein.
    ////

</div>

On remarquera que la fonction `remplissage` renvoie une liste vide s’il n’y a plus de matériel à charger dans `dmatos` (les valeurs associées à `'nb'` sont toutes égales à 0).

<div class="sl-steps" start="11" markdown>

11. Écrire une fonction `nb_voitures` qui prend en paramètres un dictionnaire `dmatos` contenant le matériel, un entier `vmax` et renvoie le nombre de voitures nécessaires pour charger l’ensemble du matériel (on supposera que toutes les voitures ont la même capacité `vmax`). On pourra faire appel à la fonction `remplissage`, même si le code n’a pas été complété.

    //// html | div.reponse
    ```python
    def nb_voitures(dmatos, vmax):
        n = 0
        chargement = remplissage(dmatos, vmax)
        while chargement != []:
            n += 1
            chargement = remplissage(dmatos, vmax)
        return n
    ```

    Chaque appel à `remplissage` charge une voiture et retire son contenu de `dmatos`&nbsp;; on s’arrête quand plus rien n’est à charger.
    ////

</div>

## Exercice 2 – Perceptron anti-spam

*Cet exercice porte sur les thèmes langages, programmation et algorithmique.*

Dans le cadre d’un concours national intitulé «&nbsp;Jeunes Talents IA 2025&nbsp;», une équipe constituée d’élèves de terminale NSI est sélectionnée pour développer un système d’intelligence artificielle capable de détecter si un email est un spam ou non pour la messagerie d’un établissement scolaire. Après réflexion, l’équipe décide d’utiliser un perceptron pour classer les messages comme spam ou non spam.

Le perceptron est un neurone artificiel qui imite très simplement le fonctionnement d’un neurone biologique. L’équipe choisit d’entraîner le perceptron à l’aide d’un algorithme d’apprentissage supervisé&nbsp;: on présente au perceptron des exemples, avec les bonnes réponses, afin qu’il ajuste automatiquement ses poids dans le but d’améliorer ses prédictions.

Le fonctionnement d’un perceptron est décrit ci-après&nbsp;:

![](assets/26-NSIJ1JA1-2.1.svg){ .center-img }

Le perceptron dispose d’un tuple de $n$ poids $p = (p_1, p_2, p_3, \dots, p_n)$ et d’un biais $b$. Il reçoit en entrée un tuple de $n$ valeurs numériques d’entrée $x = (x_1, x_2, x_3, \dots, x_n)$.

Il calcule la somme pondérée avec biais des valeurs d’entrées&nbsp;:

$$somme = x_1 \times p_1 + x_2 \times p_2 + \dots + x_n \times p_n + b$$

Puis il applique une fonction d’activation. Dans cet exercice la fonction d’activation est la fonction seuil qui renvoie 1 si la somme pondérée avec biais est supérieure ou égale à 0, et 0 sinon.

Le schéma ci-dessus illustre le cas $n = 2$.

Pour commencer, l’équipe considère un perceptron à deux entrées ayant pour caractéristiques les poids $p_1 = 0{,}7$ et $p_2 = -0{,}2$, et un biais $b = 0{,}1$.

<div class="sl-steps" markdown>

1. Calculer la valeur $somme$ de la somme pondérée avec biais du perceptron lorsque les valeurs d’entrée sont $x_1 = 1$ et $x_2 = 3$ et en déduire la valeur de sortie $sortie$ du perceptron si la fonction d’activation est la fonction seuil (sortie à 1 si somme supérieure ou égale à 0, sinon 0).

    //// html | div.reponse
    $$somme = 1 \times 0{,}7 + 3 \times (-0{,}2) + 0{,}1 = 0{,}7 - 0{,}6 + 0{,}1 = 0{,}2$$

    Comme $0{,}2 \geqslant 0$, la sortie vaut **1**.
    ////

</div>

Voici le début d’une classe `DetecteurSpam` basée sur un perceptron&nbsp;:

```python linenums="1"
class DetecteurSpam:
    def __init__(self, nb_entrees):
        self.biais = 0.0
        self.poids = [0.0 for i in range(nb_entrees)]

    def get_biais(self):
        return self.biais

    def set_biais(self, nouveau_biais):
        self.biais = nouveau_biais

    def get_poids(self):
        return self.poids

    def set_poids(self, nouveaux_poids):
        assert len(nouveaux_poids) == len(self.poids)
        self.poids = nouveaux_poids
```

<div class="sl-steps" start="2" markdown>

2. Donner le nom d’une méthode et le nom d’un attribut de cette classe.

    //// html | div.reponse
    Méthode&nbsp;: `get_biais` (ou `set_biais`, `get_poids`, `set_poids`, `__init__`). Attribut&nbsp;: `biais` (ou `poids`).
    ////

3. Donner une suite d’instructions Python permettant de créer un objet `detecteur` (instance de la classe `DetecteurSpam`) correspondant à un détecteur à deux entrées, puis de remplacer ses poids et son biais par les valeurs `p1 = 0.7`, `p2 = -0.2` et `b = 0.1` en utilisant les méthodes de la classe.

    //// html | div.reponse
    ```python
    detecteur = DetecteurSpam(2)
    detecteur.set_poids([0.7, -0.2])
    detecteur.set_biais(0.1)
    ```
    ////

4. Expliquer le rôle de la ligne 16 du code (`#!py assert len(nouveaux_poids) == len(self.poids)`).

    //// html | div.reponse
    Elle vérifie que la nouvelle liste de poids contient **autant de poids que le détecteur a d’entrées**. Sinon, le programme s’arrête avec une `AssertionError`, au lieu de produire plus tard des calculs faux ou une erreur d’indice.
    ////

5. Écrire la méthode `fonction_activation` qui prend en paramètre `valeur`, un nombre, et qui renvoie 1 si `valeur` est supérieur ou égal à 0, et 0 sinon.

    //// html | div.reponse
    ```python
    def fonction_activation(self, valeur):
        if valeur >= 0:
            return 1
        else:
            return 0
    ```
    ////

</div>

La méthode `prediction` ci-après&nbsp;:

* prend en paramètre une liste `entrees` de nombres&nbsp;;
* calcule la somme pondérée avec biais des valeurs de la liste `entrees`&nbsp;;
* applique la fonction d’activation&nbsp;;
* renvoie la valeur de sortie de la fonction d’activation.

```python linenums="1"
def prediction(self, entrees):
    somme = 0
    for i in range(len(entrees)):
        somme += ...
    somme += ...
    sortie = self.fonction_activation(...)
    return ...
```

On considère que le nombre d’éléments de la liste `entrees` est identique au nombre d’entrées (ou paramètres) du détecteur. Exemple d’utilisation&nbsp;:

```pycon
>>> # exemple avec un détecteur à trois entrées
>>> detecteur.get_biais()
0.2
>>> detecteur.get_poids()
[0.5, -0.1, 0.2]
>>> detecteur.prediction([0.1, 0.3, 0.2])
1
```

<div class="sl-steps" start="6" markdown>

6. Recopier et compléter la méthode `prediction`.

    //// html | div.reponse
    ```python linenums="1"
    def prediction(self, entrees):
        somme = 0
        for i in range(len(entrees)):
            somme += entrees[i] * self.poids[i]
        somme += self.biais
        sortie = self.fonction_activation(somme)
        return sortie
    ```

    Sur l’exemple&nbsp;: $0{,}05 - 0{,}03 + 0{,}04 + 0{,}2 = 0{,}26 \geqslant 0$, d’où la sortie 1.
    ////

7. Donner le coût d’exécution temporel de la méthode `prediction` en fonction de la taille $n$ des entrées.

    //// html | div.reponse
    La boucle fait $n$ tours, chacun en temps constant&nbsp;: le coût est **linéaire**, en $O(n)$.
    ////

</div>

La méthode `entrainement` ci-après permet d’ajuster les poids et le biais du perceptron selon un algorithme d’apprentissage supervisé. Cette méthode prend en paramètres une liste `echantillon` d’entraînement constituée de listes de nombres, une liste `cibles` de bonnes réponses attendues, un taux d’apprentissage `taux` et renvoie le nombre d’erreurs obtenues à la fin de l’entraînement.

```python linenums="1"
def entrainement(self, echantillon, cibles, taux=0.1):
    nb_erreurs = 0
    for i in range(len(echantillon)):
        entrees = echantillon[i]
        cible = ...
        # calcul de la prédiction
        predict = ...
        if ...:
            # prédiction incorrecte
            nb_erreurs += 1
            erreur = cible - predict
            for j in range(len(self.poids)):
                self.poids[j] += ... * ... * entrees[j]
            self.biais += taux * erreur
    return nb_erreurs
```

Pour l’ajustement des poids et du biais, on applique la méthode `prediction` pour chaque élément de la liste `echantillon`&nbsp;:

* si la prédiction est correcte, on ne change rien&nbsp;;
* si la prédiction est incorrecte&nbsp;:
    * on calcule l’erreur `erreur = cible - prediction`&nbsp;;
    * on ajuste les poids selon la règle&nbsp;: `nouveau_poids = ancien_poids + taux * erreur * entree`&nbsp;;
    * puis on ajuste le biais selon la règle&nbsp;: `nouveau_biais = ancien_biais + taux * erreur`.

Lorsque tous les éléments de la liste `echantillon` ont été traités, on dit que l’on a réalisé une époque d’entraînement.

Un des membres de l’équipe propose les listes `echantillon` et `cibles` suivantes pour tester la méthode `entrainement`.

```python linenums="1"
echantillon = [[0.5, 0.3], [0.2, 0.1], [0.4, 0.8], [0.7, 0.9]]
cibles = [0, 1, 1, 1]
```

<div class="sl-steps" start="8" markdown>

8. Donner les valeurs de `echantillon[1]` et `echantillon[2][1]`.

    //// html | div.reponse
    `echantillon[1]` vaut `#!py [0.2, 0.1]` et `echantillon[2][1]` vaut `#!py 0.8`.
    ////

9. Recopier et compléter les lignes 5, 7, 8 et 13 du code de la méthode `entrainement`.

    //// html | div.reponse
    ```python linenums="5"
            cible = cibles[i]
            # calcul de la prédiction
            predict = self.prediction(entrees)
            if predict != cible:
    ```

    ```python linenums="13"
                    self.poids[j] += taux * erreur * entrees[j]
    ```
    ////

</div>

L’équipe veut maintenant créer un détecteur de spam à 2 caractéristiques d’entrée et l’entraîner sur les données du tableau ci-dessous pour apprendre à détecter les emails avec «&nbsp;URGENT&nbsp;» ET «&nbsp;GRATUIT&nbsp;».

<div class="center-table" markdown>
| Contient «&nbsp;URGENT&nbsp;»&nbsp;? | Contient «&nbsp;GRATUIT&nbsp;»&nbsp;? | Est un SPAM&nbsp;? |
|:---:|:---:|:---:|
| 0 (non) | 0 (non) | 0 (non) |
| 0 (non) | 1 (oui) | 0 (non) |
| 1 (oui) | 0 (non) | 0 (non) |
| 1 (oui) | 1 (oui) | 1 (oui) |
</div>

<div class="sl-steps" start="10" markdown>

10. Écrire un programme permettant de créer et d’entraîner le détecteur sur les listes `#!py emails = [[0, 0], [0, 1], [1, 0], [1, 1]]` et `#!py spams = [0, 0, 0, 1]` pendant au maximum 1000 époques, puis d’afficher dans la console le nombre d’époques nécessaires pour que le détecteur ne fasse plus d’erreurs (si c’est possible), et -1 sinon.

    //// html | div.reponse
    ```python
    emails = [[0, 0], [0, 1], [1, 0], [1, 1]]
    spams = [0, 0, 0, 1]
    detecteur = DetecteurSpam(2)

    epoque = 0
    resultat = -1
    while epoque < 1000 and resultat == -1:
        epoque += 1
        if detecteur.entrainement(emails, spams) == 0:
            resultat = epoque
    print(resultat)
    ```

    On s’arrête à la première époque sans erreur. Ici le ET logique est séparable par une droite, le perceptron y arrive&nbsp;: le programme affiche 4.
    ////

</div>

## Exercice 3 – Simulation du protocole RIP

*Cet exercice porte sur les protocoles de routage, la programmation orientée objet et la notion de file.*

Le but de cet exercice est de simuler la façon dont des routeurs construisent leur table de routage selon le protocole RIP.

On considère à titre d’exemple le réseau ci-dessous&nbsp;:

![](assets/26-NSIJ1JA1-3.1.svg){ .center-img }
/// caption
Figure 1. Exemple de réseau.
///

Les adresses des quatre réseaux sont notées sous la forme `IP/S` où `IP` est une adresse IP donnée par quatre octets écrits en base 10 et `S` est un entier inférieur à 32 appelé suffixe. Une adresse IP peut être écrite sur 32 bits en binaire. Le suffixe indique que les `S` premiers bits de l’adresse correspondent à la partie fixe de l’adresse et les suivants à la partie propre à la machine.

Pour que deux machines soient sur un même réseau local avec un suffixe `S`, il faut que les `S` premiers bits de leurs adresses IP soient identiques.

### Partie A

<div class="sl-steps" markdown>

1. Identifier la partie fixe des adresses IP des machines branchées dans le réseau `192.168.20.0/24`.

    //// html | div.reponse
    Les 24 premiers bits, soit les trois premiers octets&nbsp;: `192.168.20`. Les machines ont des adresses de la forme `192.168.20.x`.
    ////

2. Dans chaque réseau, il y a deux adresses réservées. Donner le nombre maximum de machines qui peuvent être branchées dans un réseau dont le suffixe est 30.

    //// html | div.reponse
    Il reste $32 - 30 = 2$ bits pour la partie machine, soit $2^2 = 4$ adresses, dont $4 - 2 = $ **2 machines**.
    ////

</div>

Le protocole RIP permet de minimiser la distance, c’est-à-dire le nombre de routeurs traversés par un paquet de données. Voici la table de routage du routeur R1 dans le réseau représenté sur la figure 1, selon le protocole RIP&nbsp;:

<div class="center-table" markdown>
| Destination | Interface | Passerelle | Distance |
|:---:|:---:|:---:|:---:|
| 192.168.20.0/24 | 192.168.20.254 | - | 0 |
| 172.24.0.0/30 | 172.24.0.1 | - | 0 |
| 172.24.1.0/30 | 172.24.0.1 | 172.24.0.2 | 1 |
| 192.168.40.0/24 | 172.24.0.1 | 172.24.0.2 | 2 |
</div>
/// caption
Table de routage de R1
///

<div class="sl-steps" start="3" markdown>

3. Donner la table de routage du routeur R2 pour le réseau représenté sur la figure 1, selon le protocole RIP.

    //// html | div.reponse
    /// html | div.center-table
    | Destination | Interface | Passerelle | Distance |
    |:---:|:---:|:---:|:---:|
    | 172.24.0.0/30 | 172.24.0.2 | - | 0 |
    | 172.24.1.0/30 | 172.24.1.2 | - | 0 |
    | 192.168.20.0/24 | 172.24.0.2 | 172.24.0.1 | 1 |
    | 192.168.40.0/24 | 172.24.1.2 | 172.24.1.1 | 1 |
    ///
    ////

</div>

Dans les parties B et C, les adresses sont représentées en Python par des tuples de 4 entiers. Par exemple, l’adresse `192.168.40.1` est représentée par `#!py (192, 168, 40, 1)`.

### Partie B

Afin de comparer les adresses IP pour savoir si elles appartiennent à un même réseau, on calcule le masque de réseau à partir du suffixe. Les premiers bits, correspondant à la partie fixe, sont mis à 1 et les autres sont mis à 0.

<div class="sl-steps" start="4" markdown>

4. Donner le tuple d’entiers correspondant à un masque pour un réseau dont le suffixe est 30.

    //// html | div.reponse
    30 bits à 1 puis 2 bits à 0&nbsp;: les trois premiers octets valent 255 et le dernier $(1111\,1100)_2 = 252$&nbsp;: `#!py (255, 255, 255, 252)`.
    ////

</div>

Pour isoler la partie fixe d’une adresse IP, on utilise le ET bit à bit. Cela consiste à appliquer l’opération booléenne ET à tous les bits se trouvant à la même position dans les deux nombres écrits en binaire.

```text
   01110110       (118)
ET 11010010       (210)
-----------
   01010010        (82)
```

En Python, il est possible de faire cette opération en utilisant l’opérateur `&` directement entre deux nombres écrits en base 10&nbsp;:

```pycon
>>> 118 & 210
82
```

<div class="sl-steps" start="5" markdown>

5. Expliquer pourquoi `255 & A` est égal à `A`, si `A` est un entier compris entre 0 et 255.

    //// html | div.reponse
    $255 = (1111\,1111)_2$ et A s’écrit sur 8 bits. Pour chaque bit, $1 \text{ ET } x = x$&nbsp;: chaque bit de A est conservé, donc le résultat est A.
    ////

6. Déterminer, en justifiant la réponse, si `#!py (172, 20, 189, 8)` et `#!py (172, 20, 191, 203)` sont dans un même réseau dont le masque est `#!py (255, 255, 252, 0)`.

    //// html | div.reponse
    Les deux premiers octets sont identiques et conservés (ET avec 255). Le dernier octet donne 0 dans les deux cas (ET avec 0). Pour le troisième octet, $252 = (1111\,1100)_2$&nbsp;:

    * $189 = (1011\,1101)_2$, et $189 \,\&\, 252 = (1011\,1100)_2 = 188$&nbsp;;
    * $191 = (1011\,1111)_2$, et $191 \,\&\, 252 = (1011\,1100)_2 = 188$.

    Les parties fixes sont égales (`172.20.188.0`)&nbsp;: les deux adresses sont **dans le même réseau**.
    ////

</div>

La fonction `meme_reseau` prend en paramètres trois tuples de quatre entiers `adresse1`, `adresse2` et `masque`, et renvoie un booléen indiquant si `adresse1` et `adresse2` sont dans le même réseau en utilisant le masque de réseau `masque`.

```python linenums="1"
def meme_reseau(adresse1, adresse2, masque):
    for i in range(4):
        octet1 = adresse1[...] & masque[...]
        octet2 = ...
        if ...:
            return ...
    return ...
```

<div class="sl-steps" start="7" markdown>

7. Recopier et compléter le code de la fonction `meme_reseau`.

    //// html | div.reponse
    ```python linenums="1"
    def meme_reseau(adresse1, adresse2, masque):
        for i in range(4):
            octet1 = adresse1[i] & masque[i]
            octet2 = adresse2[i] & masque[i]
            if octet1 != octet2:
                return False
        return True
    ```
    ////

</div>

### Partie C

Nous allons maintenant définir les classes permettant de simuler un réseau de réseaux locaux.

On dispose d’une classe `File` qui permet d’instancier une file. Cette classe dispose, en plus du constructeur qui renvoie une file vide, des méthodes `enfiler`, `defiler` et `est_vide`&nbsp;: pour une file `file1`,

* `file1.enfiler(e)` ajoute l’élément `e` à la fin de la file `file1` et ne renvoie rien&nbsp;;
* `file1.defiler()` enlève le premier élément de la file et le renvoie&nbsp;;
* `file1.est_vide()` renvoie `#!py True` si la file `file1` est vide et `#!py False` sinon.

Chaque réseau local est modélisé à l’aide de la classe `Reseau` dont voici le constructeur&nbsp;:

```python linenums="1"
class Reseau:
    def __init__(self, adresse, masque):
        self.adresse = adresse
        self.masque = masque
        self.machines = {}
        self.file = File()
```

Dans cette modélisation, c’est le réseau qui s’occupe de l’acheminement des paquets. Lorsqu’une machine envoie un paquet, il est ajouté à la file du réseau. Pour simplifier, tout paquet envoyé sur un réseau local sera distribué à toutes les machines de ce réseau, à l’exception de celle qui a émis le paquet. Un paquet est un couple de la forme `(orig, donnees)` où `orig` est l’adresse IP de la machine envoyant le paquet et `donnees` correspond aux données envoyées.

Cette classe possède également une méthode `connexion`, non présentée ici, qui prend en paramètre une file et qui permet d’attribuer une nouvelle adresse à une machine, en associant cette adresse à la file dans le dictionnaire `machines` du réseau concerné puis de renvoyer l’adresse. La méthode `diffuser` de la classe `Reseau` permet de traiter les paquets contenus dans sa file et de les déposer dans les files des machines destinataires.

```python linenums="1"
def diffuser(self):
    while not ...:
        paquet = ...
        orig, donnees = paquet
        for m in self.machines:
            if ...:
                self.machines[m].enfiler(...)
```

<div class="sl-steps" start="8" markdown>

8. Recopier et compléter le code de la méthode `diffuser`.

    //// html | div.reponse
    ```python linenums="1"
    def diffuser(self):
        while not self.file.est_vide():
            paquet = self.file.defiler()
            orig, donnees = paquet
            for m in self.machines:
                if m != orig:
                    self.machines[m].enfiler(paquet)
    ```

    Les clés du dictionnaire `machines` sont les adresses des machines&nbsp;; on n’envoie pas le paquet à la machine qui l’a émis.
    ////

</div>

La classe `Routeur` permet de définir les routeurs. Ils possèdent une interface pour chaque réseau auquel ils sont connectés. On utilise pour cela la classe `Interface`. Chaque interface d’un routeur est identifiée par son indice dans le tableau `interfaces`. On donne ci-dessous une partie du code de ces deux classes&nbsp;:

```python linenums="1"
class Interface:
    def __init__(self, reseau):
        self.sortie = reseau.file
        self.file = File()
        self.adresse = reseau.connexion(self.file)
        self.masque = reseau.masque

class Routeur:
    def __init__(self, nom):
        self.nom = nom
        self.interfaces = []
        self.table = {}

    def branchement(self, reseau):
        k = len(self.interfaces)
        self.table[reseau.adresse] = (k, None, 0)
        self.interfaces.append(Interface(reseau))
```

Les routeurs communiquent entre eux en envoyant des vecteurs de distance qui sont des couples (réseau, distance). Par exemple, le routeur R1 du réseau représenté sur la figure 1 envoie à ses voisins les vecteurs `((192, 168, 20, 0), 0)`, `((172, 24, 0, 0), 0)`, `((172, 24, 1, 0), 1)` et `((192, 168, 40, 0), 2)`.

La construction des tables de routage, selon RIP, repose sur l’algorithme de Bellman-Ford&nbsp;:

* initialement, la table de chaque routeur ne contient que les réseaux locaux auxquels il est connecté, qui sont à la distance 0&nbsp;;
* lorsque les vecteurs d’un voisin sont reçus&nbsp;:
    * si la table du voisin contient une route vers un nouveau réseau local, ce réseau est ajouté à la table&nbsp;;
    * si elle contient une route vers un réseau déjà connu et que cette nouvelle route est plus courte, la table est mise à jour&nbsp;;
    * si elle contient une route vers un réseau qui n’améliore pas le chemin actuel, la table n’est pas modifiée.

Les tables de routage seront représentées sous la forme de dictionnaires associant à chaque adresse réseau un triplet `(i_interf, passerelle, distance)`, où `i_interf` est l’indice de l’interface dans le tableau `interfaces` du routeur. Lorsque le routeur est directement connecté au réseau local, on met `#!py None` à la place de la passerelle.

La méthode `m_a_j` de la classe `Routeur` prend trois paramètres, en plus de `self`&nbsp;:

* `passerelle` qui est l’adresse de l’interface du routeur qui envoie ses vecteurs&nbsp;;
* `i_interf` qui est l’indice dans `self.interfaces` de l’interface concernée du routeur dont on fait la mise à jour&nbsp;;
* `vecteurs` qui est le tableau des vecteurs de distance reçus.

Cette méthode met à jour la table de routage selon l’algorithme de Bellman-Ford. Si la table a été modifiée suite à cette mise à jour, le routeur utilise la méthode `envoyer_vecteurs` qui prend en paramètre, en plus de `self`, un entier `i_interf` qui correspond à l’interface par laquelle il a reçu les informations et qui envoie les vecteurs sur toutes les autres interfaces. Cette méthode sera étudiée par la suite.

Prenons l’exemple d’une instance de la classe `Routeur`, qui serait contenue dans une variable `routeur_m`&nbsp;:

```pycon
>>> routeur_m.table
{(172, 64, 0, 0): (1, None, 0),
 (172, 60, 0, 0): (0, (172, 58, 0, 2), 1),
 (192, 168, 47, 0): (0, (172, 58, 0, 2), 2),
 (172, 62, 0, 0): (0, (172, 58, 0, 2), 2)}
```

On considère également le tableau de vecteurs suivant&nbsp;:

```python
vecteurs = [((192, 168, 72, 0), 0), ((172, 62, 0, 0), 0),
            ((172, 64, 0, 0), 0), ((172, 60, 0, 0), 1),
            ((192, 168, 47, 0), 1)]
```

<div class="sl-steps" start="9" markdown>

9. Déterminer la valeur de `routeur_m.table` après l’appel `routeur_m.m_a_j((172, 64, 0, 2), 1, vecteurs)`.

    //// html | div.reponse
    Chaque vecteur reçu donne une route de distance `d + 1` par l’interface 1 et la passerelle `(172, 64, 0, 2)`&nbsp;:

    * `(192, 168, 72, 0)` est un nouveau réseau&nbsp;: on l’ajoute à distance 1&nbsp;;
    * `(172, 62, 0, 0)`&nbsp;: 1 < 2, la route est améliorée&nbsp;;
    * `(172, 64, 0, 0)`&nbsp;: 1 n’est pas meilleur que 0&nbsp;;
    * `(172, 60, 0, 0)`&nbsp;: 2 n’est pas meilleur que 1&nbsp;;
    * `(192, 168, 47, 0)`&nbsp;: 2 n’est pas meilleur que 2.

    ```python
    {(172, 64, 0, 0): (1, None, 0),
     (172, 60, 0, 0): (0, (172, 58, 0, 2), 1),
     (192, 168, 47, 0): (0, (172, 58, 0, 2), 2),
     (172, 62, 0, 0): (1, (172, 64, 0, 2), 1),
     (192, 168, 72, 0): (1, (172, 64, 0, 2), 1)}
    ```
    ////

10. Recopier et compléter les lignes 4 et 6 du code ci-après de la méthode `m_a_j`.

    ```python linenums="1"
    def m_a_j(self, passerelle, i_interf, vecteurs):
        a_ete_modif = False
        for adresse, d in vecteurs:
            if ... or ...:
                self.table[adresse] = (i_interf, passerelle, d+1)
                a_ete_modif = ...
        if a_ete_modif:
            self.envoyer_vecteurs(i_interf)
    ```

    //// html | div.reponse
    ```python linenums="4"
                if adresse not in self.table or d + 1 < self.table[adresse][2]:
    ```

    ```python linenums="6"
                    a_ete_modif = True
    ```

    Grâce à l’évaluation paresseuse du `#!py or`, `self.table[adresse]` n’est lu que si l’adresse est déjà dans la table.
    ////

</div>

La méthode `vecteurs` de la classe `Routeur` permet de générer, pour le routeur considéré, le tableau des vecteurs de distance à envoyer via une interface dont l’indice `i` est donné. Pour éviter de propager des erreurs ou de générer des cycles, selon le protocole RIP, les vecteurs ne contiennent pas les routes qui passent par l’interface sur laquelle ils sont envoyés.

```python linenums="1"
def vecteurs(self, i):
    res = []
    for adresse in self.table:
        i_interf, passerelle, dist = self.table[adresse]
        if ...:
            res.append(...)
    return res
```

<div class="sl-steps" start="11" markdown>

11. Recopier et compléter les lignes 5 et 6 du code de la méthode `vecteurs`.

    //// html | div.reponse
    ```python linenums="5"
            if i_interf != i:
                res.append((adresse, dist))
    ```
    ////

</div>

On rappelle que lorsque les vecteurs reçus sur une interface `i_interf` entraînent une modification de la table de routage d’un routeur, ce routeur envoie ses vecteurs sur toutes les autres interfaces. La méthode `envoyer_vecteurs` ci-après prend en paramètre, en plus de `self`, un entier `i_interf` et envoie les vecteurs sur toutes les autres interfaces.

```python linenums="1"
def envoyer_vecteurs(self, i_interf):
    for i in range(len(self.interfaces)):
        if ...:
            adresse = self.interfaces[i].adresse
            v = self.vecteurs(...)
            paquet = (adresse, v)
            ... .enfiler(paquet)
```

<div class="sl-steps" start="12" markdown>

12. Recopier et compléter les lignes 3 à 7 du code de la méthode `envoyer_vecteurs`.

    //// html | div.reponse
    ```python linenums="3"
            if i != i_interf:
                adresse = self.interfaces[i].adresse
                v = self.vecteurs(i)
                paquet = (adresse, v)
                self.interfaces[i].sortie.enfiler(paquet)
    ```

    L’attribut `sortie` d’une interface est la file du réseau auquel elle est branchée&nbsp;: c’est là qu’on dépose le paquet pour qu’il soit diffusé.
    ////

</div>

La méthode `traitement` de la classe `Routeur` parcourt toutes les files des interfaces et traite les paquets qu’elles contiennent.

```python linenums="1"
def traitement(self):
    for i in range(len(self.interfaces)):
        file = self.interfaces[i].file
        while not file.est_vide():
            orig, donnees = file.defiler()
            self.m_a_j(orig, i, donnees)
```

Afin de simuler la construction des tables de routage, nous allons procéder de la manière suivante, une fois les routeurs connectés aux différents réseaux&nbsp;:

* chaque routeur va envoyer ses vecteurs initiaux sur toutes ses interfaces (on utilise la valeur -1 pour le paramètre `i_interf` pour ne sauter aucune interface). Les routeurs sont tous contenus dans le tableau `routeurs`&nbsp;;
* on diffuse les paquets se trouvant dans toutes les files des réseaux (qui sont tous contenus dans le tableau `reseaux`)&nbsp;;
* on utilise la méthode `traitement` de tous les routeurs afin de mettre à jour leurs tables et éventuellement de diffuser à nouveau des vecteurs&nbsp;;
* s’il n’y a plus de paquets en attente dans les réseaux, alors on a fini.

<div class="sl-steps" start="13" markdown>

13. Recopier et compléter la suite du script ci-dessous à partir de la ligne 4 afin de construire les tables de routage des routeurs contenus dans le tableau `routeurs` suivant l’algorithme ci-dessus.

    ```python linenums="1"
    for routeur in routeurs:
        routeur.envoyer_vecteurs(-1)

    continuer = True
    while continuer:
        ...
    ```

    //// html | div.reponse
    ```python linenums="4"
    continuer = True
    while continuer:
        for reseau in reseaux:
            reseau.diffuser()
        for routeur in routeurs:
            routeur.traitement()
        continuer = False
        for reseau in reseaux:
            if not reseau.file.est_vide():
                continuer = True
    ```

    Les traitements peuvent déposer de nouveaux vecteurs dans les files des réseaux&nbsp;: on recommence tant qu’il en reste.
    ////

</div>
