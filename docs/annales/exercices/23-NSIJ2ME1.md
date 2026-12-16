---
hide:
  - navigation
---

[:lucide-arrow-left: Retour aux sujets](../index.md#sujets-2023){ .retour }

# Sujet 2023 Métropole Jour 2

/// html | div.pdf-links
[:lucide-file-down: Sujet complet](../pdfs/23-NSIJ2ME1.pdf){ download="23-NSIJ2ME1.pdf" }
[:lucide-file-down: Exercice 1](../pdfs/23-NSIJ2ME1-1.pdf){ download="23-NSIJ2ME1-1.pdf" }
[:lucide-file-down: Exercice 2](../pdfs/23-NSIJ2ME1-2.pdf){ download="23-NSIJ2ME1-2.pdf" }
[:lucide-file-down: Exercice 3](../pdfs/23-NSIJ2ME1-3.pdf){ download="23-NSIJ2ME1-3.pdf" }
///


## Exercice 1 – Réseau ARPANET

*Cet exercice porte sur les protocoles réseau.*

ARPANET, partie ouest représentée sur la figure 1, est le premier réseau à transfert de paquets de données conçu aux États-Unis. En 1971, ce réseau contenait 23 nœuds dont 8 dans la partie ouest&nbsp;:

![](assets/23-NSIJ2ME1-1.1.svg){ .center-img }
/// caption
Figure 1. ARPANET en 1971, partie ouest.
///

* **SRI**&nbsp;: Stanford Research Institute
* **AMES**&nbsp;: Ames Research (NASA)
* **UCSB**&nbsp;: Université de Santa Barbara
* **UCLA**&nbsp;: Université de Los Angeles
* **STANFORD**&nbsp;: Université, Silicon Valley
* **RAND**&nbsp;: Research And Development
* **SDC**&nbsp;: System Development Corporation (Santa Monica)
* **UTAH**&nbsp;: Université de Salt Lake City

On schématise ce réseau par un ensemble de routeurs (appelés A, B, C, D, E, F, G et H) chacun associé directement à un réseau du même nom&nbsp;:

![](assets/23-NSIJ2ME1-1.2.svg){ .center-img }
/// caption
Figure 2. Schématisation du réseau.
///

On s’intéresse au protocole RIP, qui minimise le nombre de sauts entre routeurs. Si on l’applique au nœud A de la figure 2, on obtient la table de coûts suivante&nbsp;:

<div class="center-table" markdown>

| Destination | Coût |
|:-----------:|:----:|
| B           | 1    |
| C           | 2    |
| D           | 1    |
| E           | 2    |
| F           | 1    |
| G           | 1    |
| H           | 2    |

</div>

/// caption
Nœud A
///

<div class="sl-steps" markdown>

1. Écrire la table des coûts des nœuds B et F.

    //// html | div.reponse
    On compte le nombre minimal de liaisons à parcourir&nbsp;:

    /// html | div.center-table
    | Destination | Coût depuis B | Coût depuis F |
    |:-----------:|:-------------:|:-------------:|
    | A           | 1             | 1             |
    | B           | –             | 2             |
    | C           | 3             | 3             |
    | D           | 2             | 2             |
    | E           | 2             | 1             |
    | F           | 2             | –             |
    | G           | 1             | 2             |
    | H           | 2             | 3             |
    ///

    Par exemple, de B&nbsp;: C est atteint par B–A–D–C (3), H par B–G–H (2)&nbsp;; de F&nbsp;: H est atteint par F–E–G–H (3).
    ////

1. En appliquant le protocole RIP, donner tous les chemins possibles d’un paquet de données partant du nœud F à destination du nœud H.

    //// html | div.reponse
    Les chemins de 3 sauts (le minimum) sont&nbsp;:

    * F → E → G → H&nbsp;;
    * F → A → G → H.

    (F → A → D → C → H fait 4 sauts et n’est pas retenu par RIP.)
    ////

1. L’armée ajoute le nœud Z correspondant sur le réseau. Sa table de coûts est la suivante&nbsp;:

    /// html | div.center-table
    | Destination | Coût |
    |:-----------:|:----:|
    | A           | 3    |
    | B           | 3    |
    | C           | 1    |
    | D           | 2    |
    | E           | 3    |
    | F           | 4    |
    | G           | 2    |
    | H           | 1    |
    ///

    /// caption
    Nœud Z
    ///

    Tracer le réseau en ajoutant ce nœud Z pour qu’il respecte cette table de routage.

    //// html | div.reponse
    Z est à 1 saut de C et de H&nbsp;: il est relié directement à C et à H, et à eux seuls. On vérifie les autres coûts&nbsp;: D par Z–C–D (2), G par Z–H–G (2), A par Z–C–D–A (3), B et E par Z–H–G–B et Z–H–G–E (3), F par Z–H–G–E–F (4).

    ![](assets/23-NSIJ2ME1-1.2C.svg){ .center-img }
    ////

1. On utilise maintenant le protocole OSPF qui minimise la somme des coûts de la transmission entre deux nœuds.

    Le réseau avec les coûts est illustré par la figure 3&nbsp;:

    ![](assets/23-NSIJ2ME1-1.3.svg){ .center-img }
    /// caption
    Figure 3. Réseau avec coûts.
    ///

    Avec le protocole OSPF, donner en justifiant le chemin pris par un paquet d’origine B à destination du nœud H.

    //// html | div.reponse
    Comparons les routes de B vers H&nbsp;:

    * B–G–H&nbsp;: $1+100=101$&nbsp;;
    * B–A–D–C–H&nbsp;: $10+10+10+10=40$&nbsp;;
    * B–G–A–D–C–H&nbsp;: $1+10+10+10+10=41$&nbsp;;
    * B–G–E–F–A–D–C–H&nbsp;: $1+1+1+1+10+10+10=34$.

    Pour atteindre A depuis B, le détour B–G–E–F–A (coût 4) est moins cher que la liaison directe B–A (coût 10). Le paquet suit donc le chemin **B → G → E → F → A → D → C → H**, de coût 34.
    ////

</div>


## Exercice 2 – Voyages dans l’espace

*Cet exercice porte sur les bases de données et le langage SQL.*

On considère une gestion simplifiée des voyages dans l’espace. La base de données utilisée est constituée de quatre relations nommées `Astronaute`, `Fusee`, `Equipe` et `Vol`. Voici le contenu des tables `Astronaute`, `Fusee`, `Equipe` et `Vol`.

Les clés primaires sont soulignées et les clefs étrangères sont précédées d’un #&nbsp;:

<div class="center-table" markdown>

| <u>id_astronaute</u> | nom        | prenom    | nationalite  | nb_vols |
|:--------------------:|:----------:|:---------:|:------------:|:-------:|
| 1                    | 'PESQUET'  | 'Thomas'  | 'français'   | 2       |
| 2                    | 'AMSTRONG' | 'Neil'    | 'américain'  | 8       |
| 3                    | 'MAURER'   | 'Mathias' | 'allemand'   | 1       |
| 4                    | 'MCARTHUR' | 'Megan'   | 'américain'  | 5       |

</div>

/// caption
Astronaute
///

<div class="center-table" markdown>

| <u>id_fusee</u> | modele     | constructeur     | nb_places |
|:---------------:|:----------:|:----------------:|:---------:|
| 1               | 'Falcon 9' | 'SpaceX'         | 6         |
| 2               | 'Starship' | 'SpaceX'         | 100       |
| 3               | 'Soyouz'   | 'TsSKB Progress' | 2         |
| 4               | 'SLS'      | 'Boeing'         | 6         |

</div>

/// caption
Fusee
///

<div class="center-table" markdown>

| <u>id_vol</u> | <u>#id_astronaute</u> |
|:-------------:|:---------------------:|
| 1             | 1                     |
| 1             | 2                     |
| 1             | 3                     |
| 2             | 1                     |
| 2             | 3                     |
| 3             | 1                     |
| 3             | 2                     |
| 3             | 4                     |
| 4             | 2                     |
| 4             | 4                     |

</div>

/// caption
Equipe
///

<div class="center-table" markdown>

| <u>id_vol</u> | #id_fusee | Date         |
|:-------------:|:---------:|:------------:|
| 1             | 1         | '12/09/2022' |
| 2             | 4         | '25/10/2022' |
| 3             | 3         | '18/11/2022' |
| 4             | 2         | '23/12/2022' |

</div>

/// caption
Vol
///

On pourra utiliser les mots clés suivants&nbsp;: `COUNT`, `FROM`, `INSERT`, `INTO`, `JOIN`, `ON`, `ORDER BY`, `SELECT`, `VALUES`, `WHERE`.

* Le mot clé `COUNT` permet de récupérer le nombre d’enregistrements issu de la requête. Par exemple, la requête suivante renvoie la valeur 4.

    ```sql
    SELECT COUNT (*) FROM Astronaute;
    ```

* Le mot clé `ORDER BY` permet de trier les éléments par ordre alphabétique. Par exemple, la requête suivante&nbsp;:

    ```sql
    SELECT modele FROM Fusee ORDER BY modele;
    ```

    renvoie la table

    /// html | div.center-table
    | modele     |
    |:----------:|
    | 'Falcon 9' |
    | 'SLS'      |
    | 'Soyouz'   |
    | 'Starship' |
    ///

<div class="sl-steps" markdown>

1. On s’intéresse ici à la notion de clés primaire et étrangère.

    **a.** Donner la définition d’une clé primaire.

    //// html | div.reponse
    Une clé primaire est un attribut (ou un ensemble d’attributs) qui identifie de manière unique chaque enregistrement d’une relation&nbsp;: deux enregistrements ne peuvent pas avoir la même valeur de clé primaire.
    ////

    **b.** Dans la table `Astronaute`, la clé primaire est `id_astronaute`. Expliquer pourquoi cette requête SQL renvoie une erreur&nbsp;:

    ```sql
    INSERT INTO Astronaute
    VALUES (3, 'HAIGNERE', 'Claudie', 'français', 3);
    ```

    //// html | div.reponse
    La valeur 3 de `id_astronaute` est déjà utilisée (par Mathias MAURER). L’insertion violerait la contrainte d’unicité de la clé primaire&nbsp;: le SGBD la refuse.
    ////

    **c.** Le schéma relationnel de la table `Astronaute` est&nbsp;:

    `Astronaute` (<u>`id_astronaute`</u>&nbsp;: `INT`, `nom`&nbsp;: `TEXT`, `prenom`&nbsp;: `TEXT`, `nationalite`&nbsp;: `TEXT`, `nb_vols`&nbsp;: `INT`)

    Écrire le schéma relationnel de la table `Fusee` en précisant le domaine de chaque attribut.

    //// html | div.reponse
    `Fusee` (<u>`id_fusee`</u>&nbsp;: `INT`, `modele`&nbsp;: `TEXT`, `constructeur`&nbsp;: `TEXT`, `nb_places`&nbsp;: `INT`)
    ////

1. On s’intéresse ici à la récupération d’informations issues de la base de données.

    **a.** Écrire le résultat que la requête suivante renvoie&nbsp;:

    ```sql
    SELECT COUNT(*)
    FROM Fusee
    WHERE constructeur = 'SpaceX';
    ```

    //// html | div.reponse
    2 (le Falcon 9 et le Starship).
    ////

    **b.** Écrire une requête SQL qui renvoie le modèle et le constructeur des fusées ayant au moins quatre places.

    //// html | div.reponse
    ```sql
    SELECT modele, constructeur
    FROM Fusee
    WHERE nb_places >= 4;
    ```
    ////

    **c.** Écrire une requête SQL qui renvoie les noms et prénoms des astronautes dans l’ordre alphabétique du nom.

    //// html | div.reponse
    ```sql
    SELECT nom, prenom
    FROM Astronaute
    ORDER BY nom;
    ```
    ////

1. **a.** Recopier et compléter les requêtes SQL suivantes permettant d’ajouter un cinquième vol avec la fusée `'Soyouz'` le 12/04/2023 avec l’équipage composé de PESQUET Thomas et MCARTHUR Megan. On ne s’intéresse pas ici à la mise à jour qui suivra.

    ```sql
    INSERT INTO Vol VALUES(………………………………);
    INSERT INTO Equipe VALUES(………………………);
    INSERT INTO ……………… VALUES(………………………);
    ```

    //// html | div.reponse
    La Soyouz a l’identifiant 3, PESQUET Thomas l’identifiant 1 et MCARTHUR Megan l’identifiant 4&nbsp;:

    ```sql
    INSERT INTO Vol VALUES(5, 3, '12/04/2023');
    INSERT INTO Equipe VALUES(5, 1);
    INSERT INTO Equipe VALUES(5, 4);
    ```
    ////

    **b.** Écrire une requête SQL permettant d’obtenir le nom et le prénom des astronautes ayant décollé le `'25/10/2022'`.

    //// html | div.reponse
    ```sql
    SELECT Astronaute.nom, Astronaute.prenom
    FROM Astronaute
    JOIN Equipe ON Astronaute.id_astronaute = Equipe.id_astronaute
    JOIN Vol ON Equipe.id_vol = Vol.id_vol
    WHERE Vol.Date = '25/10/2022';
    ```

    Il s’agit du vol 2&nbsp;: on obtient PESQUET Thomas et MAURER Mathias.
    ////

</div>


## Exercice 3 – Identifiants clients

*Cet exercice porte sur les arbres binaires, les files et la programmation orientée objet.*

Cet exercice comporte deux parties indépendantes.

### Partie 1

Une entreprise stocke les identifiants de ses clients dans un arbre binaire de recherche.

On rappelle qu’un arbre binaire est composé de nœuds, chacun des nœuds possédant éventuellement un sous-arbre gauche et éventuellement un sous-arbre droit.

La taille d’un arbre est le nombre de nœuds qu’il contient. Sa hauteur est le nombre de nœuds du plus long chemin qui joint le nœud racine à l’une des feuilles. On convient que la hauteur d’un arbre ne contenant qu’un nœud vaut 1 et celle de l’arbre vide vaut 0.

Dans cet arbre binaire de recherche, chaque nœud contient une valeur, ici une chaîne de caractères, qui est, avec l’ordre lexicographique (celui du dictionnaire)&nbsp;:

* strictement supérieure à toutes les valeurs des nœuds du sous-arbre gauche&nbsp;;
* strictement inférieure à toutes les valeurs des nœuds du sous-arbre droit.

Ainsi les valeurs de cet arbre sont toutes distinctes.

On considère l’arbre binaire de recherche suivant&nbsp;:

![](assets/23-NSIJ2ME1-3.1.svg){ .center-img }
/// caption
Figure 1. Arbre binaire de recherche.
///

<div class="sl-steps" markdown>

1. Donner la taille et la hauteur de l’arbre binaire de recherche de la figure 1.

    //// html | div.reponse
    Taille&nbsp;: 5 nœuds. Hauteur&nbsp;: 3 (par exemple le chemin `'dfifi'` → `'annieji'` → `'aalice'`).
    ////

1. Recopier cet arbre après l’ajout des identifiants suivants&nbsp;: `'davidbg'` et `'papicoeur'` dans cet ordre.

    //// html | div.reponse
    * `'davidbg'` &lt; `'dfifi'` (car `'a'` &lt; `'f'`) → à gauche&nbsp;; `'davidbg'` &gt; `'annieji'` → à droite&nbsp;; `'davidbg'` &gt; `'celine'` → fils droit de `'celine'`.
    * `'papicoeur'` &gt; `'dfifi'` → à droite&nbsp;; `'papicoeur'` &gt; `'helene'` → fils droit de `'helene'`.

    ![](assets/23-NSIJ2ME1-3.1C.svg){ .center-img }
    ////

1. On décide de parcourir cet arbre pour obtenir la liste des identifiants dans l’ordre lexicographique.

    Recopier la lettre correspondant au parcours à utiliser parmi les propositions suivantes&nbsp;:

    * A - Parcours en largeur d’abord
    * B - Parcours en profondeur dans l’ordre préfixe
    * C - Parcours en profondeur dans l’ordre infixe
    * D - Parcours en profondeur dans l’ordre suffixe (ou postfixe)

    //// html | div.reponse
    **C**&nbsp;: le parcours infixe d’un arbre binaire de recherche donne les valeurs dans l’ordre croissant.
    ////

1. Pour traiter informatiquement les arbres binaires, nous allons utiliser une classe `ABR`.

    Un arbre binaire de recherche, nommé `abr` dispose des méthodes suivantes&nbsp;:

    * `abr.est_vide()`&nbsp;: renvoie `True` si `abr` est vide et `False` sinon.
    * `abr.racine()`&nbsp;: renvoie l’élément situé à la racine de `abr` si `abr` n’est pas vide et `None` sinon.
    * `abr.sg()`&nbsp;: renvoie le sous-arbre gauche de `abr` s’il existe et `None` sinon.
    * `abr.sd()`&nbsp;: renvoie le sous-arbre droit de `abr` s’il existe et `None` sinon.

    On a commencé à écrire une méthode récursive `present` de la classe `ABR`, où le paramètre `identifiant` est une chaîne de caractères et qui retourne `True` si `identifiant` est dans l’arbre et `False` sinon.

    ```python linenums="1"
    def present(self, identifiant):
        if self.est_vide():
            return False
        elif self.racine() == identifiant:
            return ...
        elif self.racine() < identifiant:
            return self.sd(). ...
        else:
            return ...
    ```

    Recopier et compléter les lignes 5, 7 et 9 de cette méthode.

    //// html | div.reponse
    Si la racine est plus petite que l’identifiant cherché, celui-ci ne peut être que dans le sous-arbre droit, sinon dans le sous-arbre gauche&nbsp;:

    ```python linenums="1" hl_lines="5 7 9"
    def present(self, identifiant):
        if self.est_vide():
            return False
        elif self.racine() == identifiant:
            return True
        elif self.racine() < identifiant:
            return self.sd().present(identifiant)
        else:
            return self.sg().present(identifiant)
    ```

    Ce code suppose que `sg()` et `sd()` renvoient un arbre vide (et non `None`) quand le sous-arbre n’existe pas&nbsp;; sinon, l’appel `None.present(…)` provoquerait une erreur.
    ////

</div>

### Partie 2

On considère une structure de données file que l’on représentera par des éléments en ligne, l’élément à droite étant la tête de la file et l’élément à gauche étant la queue de la file.

On appellera `f1` la file suivante&nbsp;: `'bac' 'nsi' '2023' 'file'`

On suppose que les quatre fonctions suivantes ont été programmées préalablement en langage Python&nbsp;:

* `creer_file()`&nbsp;: renvoie une file vide&nbsp;;
* `est_vide(f)`&nbsp;: renvoie `True` si la file `f` est vide et `False` sinon&nbsp;;
* `enfiler(f, e)`&nbsp;: ajoute l’élément `e` à la queue de la file `f`&nbsp;;
* `defiler(f)`&nbsp;: renvoie l’élément situé à la tête de la file `f` et le retire de la file.

<div class="sl-steps" start="5" markdown>

1. Les trois questions suivantes sont indépendantes.

    **a.** Donner le résultat renvoyé après l’appel de la fonction `est_vide(f1)`.

    //// html | div.reponse
    `False`&nbsp;: la file `f1` contient quatre éléments.
    ////

    **b.** Représenter la file `f1` après l’exécution du code `defiler(f1)`.

    //// html | div.reponse
    La tête (à droite), `'file'`, est retirée&nbsp;: `'bac' 'nsi' '2023'`
    ////

    **c.** Représenter la file `f2` après l’exécution du code suivant&nbsp;:

    ```python linenums="1"
    f2 = creer_file()
    liste = ['castor', 'python', 'poule']
    for elt in liste:
        enfiler(f2, elt)
    ```

    //// html | div.reponse
    Chaque élément est ajouté en queue, c’est-à-dire à gauche&nbsp;: `'poule' 'python' 'castor'` (`'castor'`, premier entré, est en tête).
    ////

1. Recopier et compléter les lignes 4, 6 et 7 de la fonction `longueur` qui prend en paramètre une file `f` et qui renvoie le nombre d’éléments qu’elle contient. Après un appel à la fonction, la file `f` doit retrouver son état d’origine.

    ```python linenums="1"
    def longueur(f):
        resultat = 0
        g = creer_file()
        while ... :
            elt = defiler(f)
            resultat = ...
            enfiler(... , ...)
        while not(est_vide(g)):
            enfiler(f, defiler(g))
        return resultat
    ```

    //// html | div.reponse
    On vide `f` dans `g` en comptant, puis on remet les éléments dans `f`, dans le même ordre&nbsp;:

    ```python linenums="1" hl_lines="4 6 7"
    def longueur(f):
        resultat = 0
        g = creer_file()
        while not(est_vide(f)):
            elt = defiler(f)
            resultat = resultat + 1
            enfiler(g, elt)
        while not(est_vide(g)):
            enfiler(f, defiler(g))
        return resultat
    ```
    ////

1. Un site impose à ses clients des critères sur leur mot de passe. Pour cela il utilise la fonction `est_valide` qui prend en paramètre une chaîne de caractères `mot` et qui retourne `True` si `mot` correspond aux critères et `False` sinon.

    ```python linenums="1"
    def est_valide(mot):
        if len(mot) < 8:
            return False
        for c in mot:
            if c in ['!', '#', '@', ';', ':']:
                return True
        return False
    ```

    Parmi les mots de passe suivants, recopier celui qui sera validé par cette fonction.

    * A - `'best@'`
    * B - `'paptap23'`
    * C - `'2!@59fgds'`

    //// html | div.reponse
    **C** - `'2!@59fgds'`&nbsp;: il a au moins 8 caractères (9) et contient un caractère spécial. `'best@'` est trop court (5 caractères) et `'paptap23'` ne contient aucun des caractères spéciaux.
    ////

1. Le tableau suivant montre, sur deux exemples, l’évolution d’une file `f3` après l’exécution de l’instruction `ajouter_mot(f3, 'super')`&nbsp;:

    /// html | div.center-table
    |           | état initial de `f3`    | état de `f3` après l’instruction `ajouter_mot(f3, 'super')` |
    |:---------:|:-----------------------:|:-----------------------------------------------------------:|
    | Exemple 1 | `'bac' 'nsi' '2023'`    | `'super' 'bac' 'nsi'`                                       |
    | Exemple 2 | `'test' 'info'`         | `'super' 'test' 'info'`                                     |
    ///

    Écrire le code de cette fonction `ajouter_mot` qui prend en paramètres une file `f` (qui a au plus 3 éléments) et une chaîne de caractères valide `mdp`. Cette fonction met à jour la file de stockage `f` des mots de passe en y ajoutant `mdp` et en défilant, si nécessaire, pour avoir au maximum trois éléments dans cette file.

    On pourra utiliser la fonction `longueur` de la question 6.

    //// html | div.reponse
    ```python linenums="1"
    def ajouter_mot(f, mdp):
        enfiler(f, mdp)
        if longueur(f) > 3:
            defiler(f)
    ```

    Dans l’exemple 1, après l’ajout de `'super'` la file a 4 éléments&nbsp;: on défile la tête `'2023'`.
    ////

1. Pour intensifier sa sécurité, le site stocke les trois derniers mots de passe dans une file et interdit au client lorsqu’il change son mot de passe d’utiliser l’un des mots de passe stockés dans cette file.

    Recopier et compléter les lignes 7 et 8 de la fonction `mot_file`&nbsp;:

    * qui prend en paramètres une file `f` et `mdp` de type chaîne de caractères&nbsp;;
    * qui renvoie `True` si le mot de passe est un élément de la file `f` et `False` sinon.

    Après un appel à cette fonction, la file `f` doit retrouver son état d’origine.

    ```python linenums="1"
    def mot_file(f, mdp):
        g = creer_file()
        present = False
        while not(est_vide(f)):
            elt = defiler(f)
            enfiler(g, elt)
            if ...:
                present = ...
        while not(est_vide(g)):
            enfiler(f, defiler(g))
        return present
    ```

    //// html | div.reponse
    ```python linenums="7"
            if elt == mdp:
                present = True
    ```

    On ne renvoie pas `True` directement dans la boucle&nbsp;: il faut d’abord reconstituer la file `f`.
    ////

1. Écrire une fonction `modification` qui prend en paramètres une file `f` et une chaîne de caractères `nv_mdp`. Si le mot de passe `nv_mdp` répond bien aux deux exigences des questions 7 et 9, alors elle modifie la file des mots de passe stockés et renvoie `True`. Dans le cas contraire, elle renvoie `False`.

    On pourra utiliser les fonctions `mot_file`, `est_valide` et `ajouter_mot`.

    //// html | div.reponse
    ```python linenums="1"
    def modification(f, nv_mdp):
        if est_valide(nv_mdp) and not mot_file(f, nv_mdp):
            ajouter_mot(f, nv_mdp)
            return True
        return False
    ```
    ////

</div>
