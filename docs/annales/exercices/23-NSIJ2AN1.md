---
hide:
  - navigation
---

[:lucide-arrow-left: Retour aux sujets](../index.md#sujets-2023){ .retour }

# Sujet 2023 Amérique du Nord Jour 2

/// html | div.pdf-links
[:lucide-file-down: Sujet complet](../pdfs/23-NSIJ2AN1.pdf){ download="23-NSIJ2AN1.pdf" }
[:lucide-file-down: Exercice 1](../pdfs/23-NSIJ2AN1-1.pdf){ download="23-NSIJ2AN1-1.pdf" }
[:lucide-file-down: Exercice 2](../pdfs/23-NSIJ2AN1-2.pdf){ download="23-NSIJ2AN1-2.pdf" }
[:lucide-file-down: Exercice 3](../pdfs/23-NSIJ2AN1-3.pdf){ download="23-NSIJ2AN1-3.pdf" }
///


## Exercice 1 – Compétition de rugby féminin

*Cet exercice porte sur les bases de données et les protocoles de routage.*

### Partie A

L’énoncé de cette partie utilise les mots du langage SQL suivant&nbsp;: `SELECT`, `FROM`, `WHERE`, `UPDATE`, `JOIN`, `ON`, `INSERT`, `INTO`, `VALUES`, `AND`, `COUNT`, `DISTINCT`.

Une compétition internationale de rugby féminin est organisée en France. Une base de données relationnelle est mise en place afin de gérer l’organisation.

Son schéma relationnel est donné ci-dessous&nbsp;:

* `JOUEUSE` (<u>`idjoueuse`</u>, `#pays`, `nom`, `prenom`, `age`, `numero`)
* `SELECTION` (<u>`#idjoueuse`</u>, <u>`#idmatch`</u>, `points`)
* `MATCH` (<u>`idmatch`</u>, `stade`, `jour`, `horaire`)

Dans ce schéma, les clés primaires sont soulignées et les clés étrangères sont précédées du symbole #.

On donne ci-dessous un extrait de la relation `JOUEUSE`&nbsp;:

<div class="center-table" markdown>

| idjoueuse | pays        | nom       | prenom     | age | numero |
|:---------:|:-----------:|:---------:|:----------:|:---:|:------:|
| 101       | "France"    | "Lefevre" | "Charline" | 23  | 15     |
| 108       | "Australie" | "Porteur" | "Cindy"    | 31  | 7      |
| 305       | "Argentine" | "Gomez"   | "Laëtitia" | 35  | 8      |
| 318       | "Tunisie"   | "Char"    | "Jo"       | 30  | 2      |

</div>

<div class="sl-steps" markdown>

1. **a)** Expliquer ce que renvoie la requête SQL suivante&nbsp;:

    ```sql
    SELECT nom, prenom, numero
    FROM JOUEUSE
    WHERE pays = "France" ;
    ```

    //// html | div.reponse
    Elle renvoie le nom, le prénom et le numéro de toutes les joueuses de l’équipe de France (sur l’extrait&nbsp;: Lefevre, Charline, 15).
    ////

    **b)** Écrire une requête permettant d’obtenir le nom et le prénom de toutes les joueuses de l’équipe d’Argentine ayant au moins 30 ans.

    //// html | div.reponse
    ```sql
    SELECT nom, prenom
    FROM JOUEUSE
    WHERE pays = "Argentine" AND age >= 30;
    ```
    ////

1. **a)** Une erreur de saisie a été commise&nbsp;: la joueuse Charline Lefevre n’a pas 23 ans mais 33 ans. Écrire une requête SQL permettant de mettre à jour son âge.

    //// html | div.reponse
    ```sql
    UPDATE JOUEUSE
    SET age = 33
    WHERE idjoueuse = 101;
    ```
    ////

    **b)** Écrire la requête permettant d’insérer la joueuse dont l’identifiant `idjoueuse` est 105, le nom Warm, le prénom Suzanna, l’âge 29 ans, le pays Angleterre et le numéro 6.

    //// html | div.reponse
    Les valeurs sont données dans l’ordre des attributs du schéma&nbsp;:

    ```sql
    INSERT INTO JOUEUSE
    VALUES (105, "Angleterre", "Warm", "Suzanna", 29, 6);
    ```
    ////

1. On suppose que la compétition est terminée et que les tables sont correctement remplies.

    **a)** Recopier en intégralité sur la copie la requête SQL ci-dessous et la compléter de façon à ce qu’elle renvoie les noms des joueuses qui ont marqué au moins 10 points lors d’un match.

    ```sql linenums="1"
    SELECT ...
    FROM JOUEUSE
    JOIN SELECTION ON ...
    WHERE ...
    ```

    //// html | div.reponse
    ```sql linenums="1"
    SELECT DISTINCT nom
    FROM JOUEUSE
    JOIN SELECTION ON JOUEUSE.idjoueuse = SELECTION.idjoueuse
    WHERE SELECTION.points >= 10;
    ```

    `DISTINCT` évite qu’une joueuse apparaisse plusieurs fois si elle a marqué au moins 10 points lors de plusieurs matchs.
    ////

    **b)** On rappelle qu’en langage SQL, la fonction d’agrégation `COUNT` permet de compter un nombre d’enregistrements. Par exemple, pour déterminer le nombre de joueuses dans la table `JOUEUSE`, on peut utiliser la requête suivante&nbsp;:

    ```sql linenums="1"
    SELECT COUNT(idjoueuse)
    FROM JOUEUSE ;
    ```

    Écrire une requête permettant de connaître le nombre de sélections de la joueuse Laëtitia Gomez, dont l’identifiant `idjoueuse` est 305, lors de cette compétition.

    //// html | div.reponse
    ```sql
    SELECT COUNT(idmatch)
    FROM SELECTION
    WHERE idjoueuse = 305;
    ```
    ////

    **c)** Écrire une requête permettant de connaître les noms des stades dans lesquels la joueuse Laëtitia Gomez, dont l’identifiant `idjoueuse` est 305, a joué lors de cette compétition.

    //// html | div.reponse
    ```sql
    SELECT DISTINCT MATCH.stade
    FROM MATCH
    JOIN SELECTION ON MATCH.idmatch = SELECTION.idmatch
    WHERE SELECTION.idjoueuse = 305;
    ```
    ////

</div>

### Partie B

Lors de cette compétition, les échanges numériques mondiaux officiels (en particulier les différents flux vidéo) sont effectués de continent à continent en suivant les liaisons simplifiées ci-dessous.

Les routeurs principaux de chaque continent affectés à ces échanges sont identifiés par les lettres de A à G. Le réseau de ces routeurs est modélisé par le schéma suivant&nbsp;:

![](assets/23-NSIJ2AN1-1.1.svg){ .center-img }

* A&nbsp;: Amérique du Nord
* B&nbsp;: Océanie
* C&nbsp;: Asie
* D&nbsp;: Europe
* E&nbsp;: Moyen-Orient
* F&nbsp;: Amérique du Sud
* G&nbsp;: Afrique

Tous les routeurs utilisent le protocole RIP qui minimise la distance, exprimée en nombre de sauts, qui séparent deux routeurs.

<div class="sl-steps" start="4" markdown>

1. Le routeur G de l’Afrique doit transmettre un message au routeur B de l’Océanie, en effectuant un nombre minimal de sauts. Déterminer le trajet parcouru.

    //// html | div.reponse
    B n’est relié qu’à C. Depuis G, on atteint C en 2 sauts par E (G–E–C), contre 3 par D et A (G–D–A–C). Le trajet est donc **G → E → C → B** (3 sauts).
    ////

1. On s’intéresse à la table de routage du routeur F de l’Amérique du Sud une fois les tables stabilisées.

    Recopier et compléter sur la copie la table suivante&nbsp;:

    /// html | div.center-table
    | Destination | Routeur suivant | Distance |
    |:-----------:|:---------------:|:--------:|
    | A           | ……              | ……       |
    | B           | ……              | ……       |
    | C           | ……              | ……       |
    | D           | ……              | ……       |
    | E           | ……              | ……       |
    | G           | ……              | ……       |
    ///

    /// caption
    Table du routeur F de l’Amérique du Sud
    ///

    //// html | div.reponse
    F est relié à A et à D&nbsp;:

    /// html | div.center-table
    | Destination | Routeur suivant | Distance |
    |:-----------:|:---------------:|:--------:|
    | A           | A               | 1        |
    | B           | A               | 3        |
    | C           | A               | 2        |
    | D           | D               | 1        |
    | E           | D               | 2        |
    | G           | D               | 2        |
    ///

    (B&nbsp;: F–A–C–B&nbsp;; C&nbsp;: F–A–C&nbsp;; E&nbsp;: F–D–E&nbsp;; G&nbsp;: F–D–G.)
    ////

1. Déterminer une panne qui obligerait toutes les données échangées entre l’Afrique et l’Amérique du Sud à transiter par le routeur d’Asie. Justifier la réponse.

    //// html | div.reponse
    Une panne du **routeur D** (Europe). Habituellement, F et G communiquent par F–D–G. Sans D, F n’a plus que A comme voisin, A n’a plus que C (en plus de F), et G n’a plus que E&nbsp;: la seule route restante est F–A–C–E–G, qui passe par le routeur C d’Asie.
    ////

</div>


## Exercice 2 – Arbres binaires de recherche

*Cet exercice porte sur les arbres binaires, notamment les arbres binaires de recherche et sur la programmation en langage Python.*

### Partie A

Dans cet exercice, on considère que la hauteur de l’arbre vide est 0.

On considère l’arbre binaire suivant, noté `A` dans la suite de l’exercice.

![](assets/23-NSIJ2AN1-2.1.svg){ .center-img }
/// caption
L’arbre binaire A
///

<div class="sl-steps" markdown>

1. Déterminer, sans justifier, la hauteur et la taille de l’arbre binaire `A`.

    //// html | div.reponse
    Hauteur&nbsp;: 4. Taille&nbsp;: 12.
    ////

1. On utilise l’interface suivante pour un arbre binaire&nbsp;:

    !!! note "Structure de données abstraite&nbsp;: Arbre Binaire"
        Utilise&nbsp;: `Entier`, `Booléen`

        Opérations&nbsp;:

        * `arbre_vide()` vaut un arbre vide
        * `est_vide(A)` vaut `True` si l’arbre binaire `A` est vide ou `False` sinon.
        * `cons(v, SAG, SAD)` vaut un arbre binaire dont la valeur de la racine est `v`, le sous-arbre gauche `SAG` et le sous-arbre droit `SAD`.
        * `gauche(A)` vaut le sous arbre-gauche de l’arbre binaire `A`.
        * `droit(A)` vaut le sous arbre-droit de l’arbre binaire `A`.
        * `racine(A)` vaut la valeur du nœud racine de l’arbre binaire `A`.

    Cette interface a été implémentée en langage Python.

    **a)** Dessiner l’arbre binaire obtenu avec l’instruction suivante&nbsp;:

    ```python linenums="1"
    cons(7,
         cons(4,
              cons(2, arbre_vide(), arbre_vide()),
              cons(6,
                   cons(5, arbre_vide(), arbre_vide()),
                   arbre_vide())),
         cons(9,
              arbre_vide(),
              cons(8, arbre_vide(), arbre_vide())))
    ```

    //// html | div.reponse
    ![](assets/23-NSIJ2AN1-2.1C.svg){ .center-img }
    ////

    **b)** Déterminer la ou les instructions en langage Python permettant d’obtenir l’arbre binaire suivant&nbsp;:

    ![](assets/23-NSIJ2AN1-2.2.svg){ .center-img }

    //// html | div.reponse
    ```python linenums="1"
    cons(12,
         cons(10,
              cons(8, arbre_vide(), arbre_vide()),
              cons(11, arbre_vide(), arbre_vide())),
         cons(14,
              arbre_vide(),
              cons(16, arbre_vide(), arbre_vide())))
    ```
    ////

1. **a)** Déterminer l’ordre des valeurs obtenu lorsqu’on parcourt l’arbre `A` à l’aide d’un parcours infixe.

    //// html | div.reponse
    10, 15, 7, 17, 8, 11, 4, 20, 6, 12, 14, 9
    ////

    **b)** La fonction `parcours` incomplète ci-après prend en argument un arbre binaire et renvoie un tableau contenant les valeurs de l’arbre, dans l’ordre obtenu lors d’un parcours infixe.

    ```python linenums="1"
    def parcours(arbre):
        if est_vide(arbre):
            return []
        else:
            ...
    ```

    Déterminer parmi les trois propositions suivantes, quelle instruction doit être écrite à la ligne 5.

    **Proposition 1&nbsp;:**

    ```python
    return [racine(arbre)] + parcours(gauche(arbre)) + parcours(droit(arbre))
    ```

    **Proposition 2&nbsp;:**

    ```python
    return parcours(gauche(arbre)) + [racine(arbre)] + parcours(droit(arbre))
    ```

    **Proposition 3&nbsp;:**

    ```python
    return parcours(gauche(arbre)) + parcours(droit(arbre)) + [racine(arbre)]
    ```

    //// html | div.reponse
    La **proposition 2**&nbsp;: dans un parcours infixe, on traite le sous-arbre gauche, puis la racine, puis le sous-arbre droit. (La proposition 1 donne le parcours préfixe, la 3 le parcours suffixe.)
    ////

</div>

### Partie B

Un arbre binaire de recherche est un arbre binaire dans lequel chaque nœud possède une valeur, telle que chaque nœud du sous arbre gauche ait une valeur inférieure ou égale à celle du nœud considéré, et que chaque nœud du sous arbre droit ait une valeur supérieure à celle-ci.

Par exemple, l’arbre suivant, noté `B` dans la suite de l’exercice, est un arbre binaire de recherche.

![](assets/23-NSIJ2AN1-2.3.svg){ .center-img }
/// caption
L’arbre binaire de recherche B
///

<div class="sl-steps" start="4" markdown>

1. Déterminer en justifiant, parmi les arbres suivants, ceux qui ne sont pas des arbres binaires de recherche.

    ![](assets/23-NSIJ2AN1-2.4.svg){ .center-img }

    //// html | div.reponse
    * **Arbre 1** n’est pas un arbre binaire de recherche&nbsp;: 14 est dans le sous-arbre droit de 15 alors que $14 < 15$.
    * **Arbre 2** n’est pas un arbre binaire de recherche&nbsp;: 4 est dans le sous-arbre droit de 5 (sous 6) alors que $4 < 5$.
    * L’arbre 3 est bien un arbre binaire de recherche (son parcours infixe 2, 4, 5, 7, 8, 10, 12, 13, 14, 17 est croissant).
    ////

1. Déterminer, en justifiant, quel parcours d’un arbre binaire de recherche permet d’obtenir les valeurs de l’arbre classées par ordre croissant.

    //// html | div.reponse
    Le parcours **infixe**. Pour chaque nœud, il affiche d’abord toutes les valeurs du sous-arbre gauche (qui lui sont inférieures ou égales), puis la valeur du nœud, puis celles du sous-arbre droit (qui lui sont supérieures)&nbsp;; par récurrence sur la hauteur, les valeurs sortent dans l’ordre croissant. Pour `B`&nbsp;: 1, 3, 6, 7, 8, 9, 11, 12, 13, 15, 17.
    ////

1. On ajoute à l’interface des arbres binaires une fonction `inserer_dans_ABR` qui prend en arguments un arbre binaire de recherche et une valeur, et qui ajoute une feuille contenant la valeur, à sa place dans l’arbre binaire de façon à ce que la structure d’arbre binaire de recherche soit toujours respectée.

    **a)** Dessiner l’arbre `B` obtenu après exécution de l’instruction suivante&nbsp;: `inserer_dans_ABR(B, 16)`

    //// html | div.reponse
    $16 > 11$, $16 > 15$, $16 < 17$&nbsp;: 16 devient le fils gauche de 17.

    ![](assets/23-NSIJ2AN1-2.3C.svg){ .center-img }
    ////

    **b)** Dessiner l’arbre binaire de recherche que l’on obtient, en partant de l’arbre vide, et en insérant les valeurs suivantes dans cet ordre&nbsp;: 5, 3, 7, 8, 4, 1, 9, 2 et 6.

    //// html | div.reponse
    ![](assets/23-NSIJ2AN1-2.4C.svg){ .center-img }
    ////

1. On veut écrire une fonction `tri` qui prend en argument un tableau de nombres `T` et qui renvoie un tableau trié en utilisant l’algorithme suivant&nbsp;:

    * on construit un arbre binaire de recherche en insérant, à partir d’un arbre vide, les éléments du tableau `T`&nbsp;;
    * on construit le tableau que l’on obtient en parcourant cet arbre binaire de recherche grâce à la fonction `parcours` de la partie A.

    Écrire la fonction `tri` en Python, en utilisant cet algorithme&nbsp;:

    ```python linenums="1"
    def tri(T):
        """ Trie le tableau de nombres T."""
    ```

    //// html | div.reponse
    ```python linenums="1"
    def tri(T):
        """ Trie le tableau de nombres T."""
        arbre = arbre_vide()
        for valeur in T:
            inserer_dans_ABR(arbre, valeur)
        return parcours(arbre)
    ```

    Si `inserer_dans_ABR` renvoie le nouvel arbre au lieu de modifier son argument, on écrit `arbre = inserer_dans_ABR(arbre, valeur)` à la ligne 5.
    ////

</div>


## Exercice 3 – Arborescence UNIX

*Cet exercice porte sur les systèmes d’exploitation, la programmation en général et les dictionnaires.*

Dans un système d’exploitation de type UNIX, on considère l’arborescence suivante dans laquelle les noms des répertoires sont en gras et ceux des fichiers sont en italique&nbsp;:

![](assets/23-NSIJ2AN1-3.1.svg){ .center-img }
/// caption
Figure 1
///

On donne ci-après un extrait de quelques commandes de base à utiliser dans un terminal sous linux&nbsp;:

!!! note "Extrait des commandes de base linux"
    * `ls`&nbsp;: affiche le contenu d’un répertoire. `ls repertoire1` affiche le contenu de `repertoire1`
    * `cd`&nbsp;: permet de changer de répertoire courant. Après la commande `cd repertoire1`, le répertoire courant devient `repertoire1`
    * `cp`&nbsp;: crée une copie d’un fichier. `cp fichier1.py fichier2.py` copie `fichier1.py` sous le nom `fichier2.py`
    * `mv`&nbsp;: déplace ou renomme un fichier ou un répertoire. `mv fichier.txt dossier1` déplace `fichier.txt` dans `dossier1`
    * `rm`&nbsp;: supprime un fichier ou un répertoire. `rm mon_fichier.mp3` supprime `mon_fichier.mp3`
    * `mkdir`&nbsp;: crée un répertoire. `mkdir dossier2` crée le répertoire `dossier2`
    * `cat`&nbsp;: affiche le contenu d’un fichier. `cat fichier1.txt` affiche le contenu de `fichier1.txt`
    * `touch`&nbsp;: crée un fichier qui n’existait pas jusqu’alors. `touch fichier2` crée `fichier2`

Dans l’arborescence décrite dans la *figure 1* ci-dessus, `alix`, `camille` et `dominique` sont respectivement les répertoires personnels des utilisateurs Alix, Camille et Dominique.

On souhaite explorer et modifier les répertoires et fichiers grâce à l’utilisation d’un terminal.

<div class="sl-steps" markdown>

1. Dans cette question, la problématique des droits d’accès n’est pas prise en compte.

    **a)** Dans l’arborescence précédente, on suppose que le répertoire courant est `camille`. Parmi les quatre propositions suivantes, déterminer la commande qui permet d’afficher son contenu&nbsp;:

    * Proposition 1&nbsp;: `mv`
    * Proposition 2&nbsp;: `cp`
    * Proposition 3&nbsp;: `ls`
    * Proposition 4&nbsp;: `rm`

    //// html | div.reponse
    Proposition 3&nbsp;: `ls`.
    ////

    **b)** Dans l’arborescence précédente, on suppose que le répertoire courant est `camille`. Parmi les quatre propositions suivantes, déterminer toutes celles qui permettent que le répertoire `cours` d’Alix devienne le répertoire courant&nbsp;:

    * Proposition 1&nbsp;: `cd ../alix/cours`
    * Proposition 2&nbsp;: `cd cours`
    * Proposition 3&nbsp;: `cd alix/cours`
    * Proposition 4&nbsp;: `cd /home/alix/cours`

    //// html | div.reponse
    Les propositions **1** (chemin relatif&nbsp;: on remonte dans `home`, puis on descend dans `alix/cours`) et **4** (chemin absolu). Les propositions 2 et 3 cherchent un sous-répertoire de `camille` qui n’existe pas.
    ////

    **c)** Dans l’arborescence précédente, on suppose que le répertoire courant est `alix`. Déterminer l’instruction permettant de copier le fichier `fich2.txt` qui se trouve dans le répertoire d’Alix dans le répertoire `devoirs` de Camille.

    //// html | div.reponse
    ```console
    cp fich2.txt ../camille/devoirs
    ```

    (ou `cp fich2.txt /home/camille/devoirs/fich2.txt`). Remarque&nbsp;: sur la figure, le fichier d’Alix s’appelle `fich1.py`.
    ////

1. Dans cette question, la problématique des droits d’accès est prise en compte. Camille, depuis le répertoire `camille/devoirs` utilise la commande `ls -l` et obtient le résultat suivant&nbsp;:

    ```text
    -rw-r--r-- 1 root    root   1096 juil. 22 17:10 DS1.txt
    -rw-r--r-- 1 camille eleve   128 juil. 22 16:03 algo.py
    -r--r--r-- 1 camille eleve   128 juil. 22 18:21 NSI.txt
    ```

    **a)** Expliquer pourquoi l’instruction `rm DS1.txt` est refusée si l’utilisateur est Camille.

    //// html | div.reponse
    `DS1.txt` appartient à l’utilisateur `root` et au groupe `root`. Camille fait partie des «&nbsp;autres&nbsp;», qui n’ont que le droit de lecture (`r--`)&nbsp;: elle ne peut ni modifier ni supprimer ce fichier.

    (En toute rigueur, sous Linux, la suppression dépend des droits sur le répertoire&nbsp;; ici, `rm` demande au moins une confirmation, car le fichier est protégé en écriture pour Camille.)
    ////

    On donne ci-après un extrait du mode d’emploi de la commande `chmod` à utiliser dans un terminal sous linux&nbsp;:

    !!! note "La commande chmod de linux"
        `chmod`&nbsp;: modifie les permissions d’un fichier ou d’un dossier.

        `chmod` peut prendre en paramètres les caractères suivants et un nom de fichier&nbsp;:

        * `u` pour l’utilisateur (user)
        * `g` pour le groupe (group)
        * `o` pour les autres utilisateurs (other)
        * `+` pour ajouter des droits
        * `-` pour supprimer des droits
        * `r` pour modifier les droits de lecture (read)
        * `w` pour modifier les droits d’écriture (write)
        * `x` pour modifier les droits d’exécution

        Exemple&nbsp;: l’instruction `chmod u+rwx o-x exo.py` ajoute sur `exo.py` des droits en lecture, écriture et exécution à l’utilisateur et supprime les droits d’exécution aux autres utilisateurs.

    **b)** Camille souhaite interdire la lecture du contenu du fichier `algo.py` aux autres utilisateurs (même ceux de son groupe). Elle souhaite également se donner la possibilité de l’exécuter. Écrire l’instruction permettant de modifier les droits sur `algo.py`. On suppose que Camille bénéficie déjà des droits de super utilisateur.

    //// html | div.reponse
    Dans le style de l’exemple&nbsp;:

    ```console
    chmod u+x go-r algo.py
    ```

    (Avec la syntaxe réelle de `chmod`, les modifications sont séparées par une virgule&nbsp;: `chmod u+x,go-r algo.py`.) Les droits deviennent `-rwx------`.
    ////

1. Dans son répertoire `vacances`, Dominique a conservé tous les fichiers durant une année.

    Dominique décide d’indexer ces fichiers selon leur type&nbsp;: `"photo"`, `"vidéo"` ou `"son"`, le mois de leur création (un nombre entre 1 et 12), et leur taille en kilo-octets. Puis Dominique les stocke dans une liste, implémentée par le type `list` de Python.

    Un extrait de la liste est donné ci-dessous&nbsp;:

    ```python
    fichiers_vacances = [
    {"nom_fichier": "plage.jpg", "type": "photo", "mois" : 7,
     "taille" : 152},
    {"nom_fichier" : "mouette.mp3", "type": "son", "mois" : 7,
     "taille" : 54},
    {"nom_fichier" : "famille1.png", "type": "photo", "mois" : 12,
     "taille" : 257},
    ...]
    ```

    **a)** Recopier et compléter sur la copie le code de la fonction `classement_type` qui prend en paramètre une liste `L` au format précédent et qui renvoie trois listes `photos`, `sons` et `videos`, contenant les éléments du type correspondant.

    ```python linenums="1"
    def classement_type(L):
        photos = []
        sons = []
        videos = []
        for fichier in ...:
            if ... == "photo":
                photos.append(fichier)
            elif ... == "son":
                ...
            else:
                ...
        return photos, sons, videos
    ```

    //// html | div.reponse
    ```python linenums="1" hl_lines="5 6 8 9 11"
    def classement_type(L):
        photos = []
        sons = []
        videos = []
        for fichier in L:
            if fichier["type"] == "photo":
                photos.append(fichier)
            elif fichier["type"] == "son":
                sons.append(fichier)
            else:
                videos.append(fichier)
        return photos, sons, videos
    ```
    ////

    **b)** Dominique souhaite maintenant compter le nombre de photos datant du mois de juillet. Écrire une fonction `photo_juillet` qui prend en paramètre une liste de fichiers et qui renvoie le nombre de fichiers de type `"photo"` du mois de juillet.

    //// html | div.reponse
    ```python linenums="1"
    def photo_juillet(L):
        nb = 0
        for fichier in L:
            if fichier["type"] == "photo" and fichier["mois"] == 7:
                nb = nb + 1
        return nb
    ```
    ////

    **c)** À partir des fichiers de la liste `photos_vacances`, Dominique souhaite stocker le plus de fichiers possible sur une clé USB d’une capacité de 64 Go.

    Proposer une démarche algorithmique pour y parvenir (on ne demande pas de la programmer en Python).

    //// html | div.reponse
    On utilise un algorithme glouton&nbsp;:

    * trier les fichiers par taille croissante&nbsp;;
    * parcourir la liste triée en ajoutant chaque fichier sur la clé tant que la taille totale ne dépasse pas 64 Go (environ $64\times10^6$ ko)&nbsp;; s’arrêter au premier fichier qui ne rentre plus (les suivants sont encore plus gros).

    Prendre toujours le plus petit fichier restant maximise le nombre de fichiers copiés&nbsp;: ici, cette stratégie gloutonne est optimale.
    ////

</div>
