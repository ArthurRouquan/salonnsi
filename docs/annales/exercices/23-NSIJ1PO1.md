---
hide:
  - navigation
---

[:lucide-arrow-left: Retour aux sujets](../index.md#sujets-2023){ .retour }

# Sujet 2023 Polynésie Jour 1

/// html | div.pdf-links
[:lucide-file-down: Sujet complet](../pdfs/23-NSIJ1PO1.pdf){ download="23-NSIJ1PO1.pdf" }
[:lucide-file-down: Exercice 1](../pdfs/23-NSIJ1PO1-1.pdf){ download="23-NSIJ1PO1-1.pdf" }
[:lucide-file-down: Exercice 2](../pdfs/23-NSIJ1PO1-2.pdf){ download="23-NSIJ1PO1-2.pdf" }
[:lucide-file-down: Exercice 3](../pdfs/23-NSIJ1PO1-3.pdf){ download="23-NSIJ1PO1-3.pdf" }
///


## Exercice 1 – Ligue féminine de basket

*Cet exercice porte sur les bases de données relationnelles et le langage SQL.*

L’énoncé de cet exercice utilise les mots clefs du langage SQL suivants&nbsp;: `SELECT`, `FROM`, `WHERE`, `JOIN ON`, `UPDATE`, `SET`, `INSERT INTO VALUES`, `COUNT`, `ORDER BY`.

La ligue féminine de basket-ball publie les données relatives à chaque saison sur le site web de la ligue. On y retrouve des informations concernant les équipes participantes, les calendriers et les résultats des matchs ainsi que les statistiques des joueuses. Dans cet exercice, nous allons nous intéresser à la base de données relationnelle `LFB_2021_2022` permettant le stockage et la gestion des données de la saison régulière de basket-ball féminin 2021-2022.

<div class="sl-steps" markdown>

1. Voici ci-dessous le contenu entier de la relation (table) `Equipe`&nbsp;:

    /// html | div.center-table
    | id_equipe | nom | adresse | telephone |
    |:--:|:--|:--|:--:|
    | 1 | Saint-Amand | 39 avenue du Clos, 59230 Saint-Amand-les-Eaux | 03 04 05 06 07 |
    | 2 | Basket Landes | 15 place Saint-Roch, 40000 Mont-De-Marsan | 05 06 07 08 09 |
    | 3 | Villeneuve d'Ascq | 2 rue Breughel, 59650 Villeneuve-d'Ascq | 03 02 01 00 01 |
    | 4 | Tarbe | Quai de l'Adour, 65000 Tarbes | 05 04 03 02 02 |
    | 5 | Lyon | 451 cours Emile Zola, 69100 Villeurbanne | 04 05 06 07 08 |
    | 6 | Bourges | 6 rue du Pré Doulet, 18000 Bourges | 02 03 04 05 06 |
    | 7 | Charleville-Mézières | Rue de la Vieille Meuse, 08000 Charleville-Mézières | 03 05 07 09 01 |
    | 8 | Landerneau | Kerouel, 29410 Pleyber-Christ | 02 04 06 08 00 |
    | 9 | Angers | 330 rue Saint-Léonard, 49000 Angers | 02 00 08 06 04 |
    | 10 | Lattes Montpellier | 157 rue de la Porte Lombarde, 34970 Lattes | 04 03 02 01 00 |
    | 11 | Charnay | Allée des Ecoliers, 71850 Charnay-lès-Mâcon | 03 01 09 07 05 |
    | 12 | Roche Vendée | BP 151, 85004 La Roche-Sur-Yon Cedex | 02 05 08 01 04 |
    ///

    On donne ci-dessous le schéma relationnel de la table `Equipe`. Dans ce schéma, un attribut souligné indique qu’il s’agit d’une clé primaire.

    /// html | div.center-table
    | Equipe | |
    |:--|:--|
    | <u>id_equipe</u> | INT |
    | nom | VARCHAR(50) |
    | adresse | VARCHAR(100) |
    | telephone | VARCHAR(20) |
    ///

    **a.** Après le chargement de la table `Equipe`, expliquer pourquoi la requête suivante produit une erreur&nbsp;:

    ```sql
    INSERT INTO Equipe
    VALUES (11,"Toulouse","2 rue du Nord,40100 Dax","05 04 03 02 01");
    ```

    //// html | div.reponse
    La valeur 11 de la clé primaire `id_equipe` est déjà utilisée (équipe de Charnay). Une clé primaire devant être unique, l’insertion est refusée (contrainte d’entité).
    ////

    **b.** Expliquer le choix du domaine pour l’attribut `telephone`.

    //// html | div.reponse
    Un numéro de téléphone n’est pas un nombre sur lequel on calcule&nbsp;: il commence par un 0 (qui serait perdu avec un entier), contient des espaces et peut contenir d’autres caractères (`+33`…). On le stocke donc comme une chaîne de caractères, de longueur maximale 20.
    ////

    **c.** Donner le résultat de la requête suivante&nbsp;:

    ```sql
    SELECT nom, adresse, telephone FROM Equipe WHERE id_equipe = 5;
    ```

    //// html | div.reponse
    /// html | div.center-table
    | nom | adresse | telephone |
    |:--:|:--:|:--:|
    | Lyon | 451 cours Emile Zola, 69100 Villeurbanne | 04 05 06 07 08 |
    ///
    ////

    **d.** Donner et expliquer le résultat de la requête suivante&nbsp;:

    ```sql
    SELECT COUNT(*) FROM Equipe;
    ```

    //// html | div.reponse
    Elle renvoie **12**&nbsp;: le nombre d’enregistrements (d’équipes) de la table `Equipe`.
    ////

    **e.** Écrire la requête SQL permettant d’afficher les noms des équipes par ordre alphabétique.

    //// html | div.reponse
    ```sql
    SELECT nom FROM Equipe ORDER BY nom;
    ```
    ////

    **f.** Écrire la requête SQL permettant de corriger le nom de l’équipe dont l’`id_equipe` est égal à 4. Le nom correct est "Tarbes".

    //// html | div.reponse
    ```sql
    UPDATE Equipe SET nom = 'Tarbes' WHERE id_equipe = 4;
    ```
    ////

2. Sur le site web de la fédération de basket-ball féminin, nous pouvons consulter la composition des équipes. Pour chaque joueuse, on peut y lire en plus de son nom, sa date de naissance, sa taille ainsi que le poste occupé dans l’équipe. Ces informations sont présentées dans une page web dont le titre est « Fiche Joueuse », page construite à partir de la table `Joueuse` dont voici un extrait&nbsp;:

    /// html | div.center-table
    | id_joueuse | nom | prenom | date_naissance | taille | poste | id_equipe |
    |:--:|:--:|:--:|:--:|:--:|:--:|:--:|
    | 1 | Berkani | Lisa | 19/05/1997 | 176 | 2 | 7 |
    | 2 | Alexander | Kayla | 05/01/1991 | 193 | 5 | 5 |
    | 3 | Magarity | Regan | 30/04/1996 | 192 | 4 | 2 |
    | 4 | Muzet | Johanna | 08/07/1997 | 183 | 3 | 11 |
    | 5 | Kalu | Ezinne | 26/06/1992 | 173 | 2 | 8 |
    | 6 | Sigmundova | Jodie Cornelie | 20/04/1993 | 193 | 5 | 9 |
    | 7 | Dumerc | Céline | 09/07/1982 | 162 | 2 | 2 |
    | 8 | Slonjsak | Iva | 16/04/1997 | 183 | 3 | 9 |
    | 9 | Michel | Sarah | 10/01/1989 | 180 | 2 | 6 |
    | 10 | Lithard | Pauline | 11/02/1994 | 164 | 1 | 1 |
    ///

    On donne ci-dessous le schéma relationnel de la table `Joueuse`. Un attribut souligné indique qu’il s’agit d’une clé primaire. Le symbole # devant un attribut indique qu’il s’agit d’une clé étrangère. La clé étrangère `Joueuse.id_equipe` fait référence à la clé primaire `Equipe.id_equipe` de la table `Equipe`.

    /// html | div.center-table
    | Joueuse | |
    |:--|:--|
    | <u>id_joueuse</u> | INT |
    | nom | VARCHAR(50) |
    | prenom | VARCHAR(50) |
    | date_naissance | DATE |
    | taille | INT |
    | poste | INT |
    | #id_equipe | INT |
    ///

    **a.** Expliquer pourquoi l’attribut `id_equipe` a été déclaré clé étrangère.

    //// html | div.reponse
    Il relie chaque joueuse à son équipe, décrite dans la table `Equipe`&nbsp;: le déclarer clé étrangère garantit qu’une joueuse ne peut être rattachée qu’à une équipe existante (intégrité référentielle) et évite de recopier les informations de l’équipe pour chaque joueuse.
    ////

    **b.** On souhaite supprimer toutes les informations relatives à une équipe. Expliquer pourquoi on ne peut pas directement supprimer cette équipe dans la table `Equipe`.

    //// html | div.reponse
    Des joueuses (et des matchs) font référence à cette équipe par leur clé étrangère. La supprimer d’abord laisserait ces références sans équipe correspondante&nbsp;: le SGBD refuse la suppression pour préserver l’intégrité référentielle. Il faut d’abord supprimer (ou modifier) les enregistrements qui la référencent.
    ////

    **c.** Écrire la requête SQL qui permet d’afficher les noms et les prénoms des joueuses de l’équipe d’Angers par ordre alphabétique des noms. On supposera que l’utilisateur qui écrit cette requête ne connaît pas l’identifiant de l’équipe d’Angers.

    //// html | div.reponse
    ```sql
    SELECT Joueuse.nom, Joueuse.prenom
    FROM Joueuse
    JOIN Equipe ON Joueuse.id_equipe = Equipe.id_equipe
    WHERE Equipe.nom = 'Angers'
    ORDER BY Joueuse.nom;
    ```
    ////

3. Les résultats des matchs sont aussi publiés sur le site web de la ligue. Par exemple, pour le match n°10 qui a opposé l’équipe de Villeneuve d’Ascq à l’équipe de Bourges le 23/10/2021 on retrouve les informations suivantes&nbsp;:

    /// html | div.center-table
    | Match n° 10 | 23/10/2021 | |
    |:--:|:--:|:--:|
    | Villeneuve d’Ascq | **73 – 78** | Bourges |
    ///

    Le score final du match a été de 73 points pour l’équipe de Villeneuve d’Ascq qui a joué à domicile (nom affiché à gauche sur la page) contre 78 points pour l’équipe de Bourges qui a joué en déplacement (nom affiché à droite sur la page).

    **a.** À partir de l’analyse de cet exemple, proposer un schéma relationnel pour la table `Match`. Si des clés étrangères sont définies, préciser quelles tables et quels attributs elles référencent.

    //// html | div.reponse
    `Match` (<u>`id_match`</u>&nbsp;: `INT`, `date_match`&nbsp;: `DATE`, `#id_equipe_dom`&nbsp;: `INT`, `#id_equipe_ext`&nbsp;: `INT`, `score_dom`&nbsp;: `INT`, `score_ext`&nbsp;: `INT`)

    `id_equipe_dom` (équipe à domicile) et `id_equipe_ext` (équipe en déplacement) sont deux clés étrangères qui référencent l’attribut `id_equipe` de la table `Equipe`.
    ////

    **b.** Écrire la requête SQL qui permet l’insertion dans la table `Match` de l’enregistrement correspondant à l’exemple donné ci-dessus.

    //// html | div.reponse
    Villeneuve d’Ascq a l’identifiant 3 et Bourges l’identifiant 6&nbsp;:

    ```sql
    INSERT INTO Match VALUES (10, '2021-10-23', 3, 6, 73, 78);
    ```
    ////

4. En plus du score final, sur la page web sont affichées des informations relatives aux performances des joueuses pendant le match. Nous allons retenir ici seulement 3 critères&nbsp;: le nombre de points marqués, les rebonds et les passes décisives effectués.

    Voici un extrait des statistiques du match n°53 qui a opposé l’équipe de Landerneau à celle de Charleville-Mézières le 16/04/2022&nbsp;:

    /// html | div.center-table
    | Match n° 53 | 16/04/2022 | |
    |:--:|:--:|:--:|
    | Landerneau | **56 – 64** | Charleville-Mézières |
    ///

    /// html | div.center-table
    | Equipe | Nom | Prénom | Points | Rebonds | Passes décisives |
    |:--|:--|:--|:--:|:--:|:--:|
    | Charleville-Mézières | Pouye | Tima | 18 | 6 | 2 |
    | Charleville-Mézières | Akhator | Evelyn | 15 | 17 | 0 |
    | Charleville-Mézières | Bouderra | Amel | 10 | 3 | 9 |
    | Landerneau | Mane | Marie | 18 | 2 | 3 |
    | Landerneau | Amukamara | Promise | 12 | 2 | 5 |
    | Landerneau | Geiselsoder | Luisa | 4 | 10 | 2 |
    ///

    /// caption
    Extrait des statistiques
    ///

    **a.** Proposer un schéma relationnel pour stocker les informations relatives aux statistiques des joueuses dans la base de données, telles que présentées ci-dessus.

    //// html | div.reponse
    `Statistique` (<u>`#id_match`, `#id_joueuse`</u>, `points`&nbsp;: `INT`, `rebonds`&nbsp;: `INT`, `passes`&nbsp;: `INT`)

    `id_match` référence `Match.id_match` et `id_joueuse` référence `Joueuse.id_joueuse`&nbsp;; le couple (`id_match`, `id_joueuse`) forme la clé primaire (une ligne par joueuse et par match). L’équipe, le nom et le prénom s’obtiennent par jointure.
    ////

    **b.** Écrire la requête SQL qui a été utilisée pour afficher la partie « Extrait des statistiques » de l’exemple ci-dessus.

    //// html | div.reponse
    ```sql
    SELECT Equipe.nom, Joueuse.nom, Joueuse.prenom,
           Statistique.points, Statistique.rebonds, Statistique.passes
    FROM Statistique
    JOIN Joueuse ON Statistique.id_joueuse = Joueuse.id_joueuse
    JOIN Equipe ON Joueuse.id_equipe = Equipe.id_equipe
    WHERE Statistique.id_match = 53
    ORDER BY Equipe.nom;
    ```
    ////

</div>


## Exercice 2 – Ordonnancement du tourniquet

*Cet exercice porte sur la gestion des processus et la programmation orientée objet.*

On rappelle qu’un processus est l’instance d’un programme en cours d’exécution. Il est identifié par un numéro unique appelé PID. L’ordonnanceur est la composante du système d’exploitation qui gère l’allocation du processeur entre les différents processus. Nous allons nous intéresser à l’algorithme d’ordonnancement du tourniquet dont le fonctionnement est résumé ci-dessous&nbsp;:

![](assets/23-NSIJ1PO1-2.1.svg){ .center-img }
/// caption
Schéma d’ordonnancement du tourniquet
///

* Les processus prêts à être exécutés sont placés dans une file d’attente selon leur ordre d’arrivée&nbsp;;
* L’ordonnanceur alloue le processeur à chaque processus de la file d’attente un même nombre de cycles CPU, appelé quantum&nbsp;;
* Si le processus n’est pas terminé au bout de ce temps, son exécution est suspendue et il est mis à la fin de la file d’attente&nbsp;;
* Si le processus est terminé, il sort définitivement de la file d’attente.

<div class="sl-steps" markdown>

1. On considère trois processus soumis à l’ordonnanceur au même instant pour lesquels on donne les informations ci-dessous&nbsp;:

    /// html | div.center-table
    | PID | Durée (en cycles CPU) | Ordre d’arrivée |
    |:--:|:--:|:--:|
    | 11 | 4 | 1 |
    | 20 | 2 | 2 |
    | 32 | 3 | 3 |
    ///

    **a.** Si le quantum du tourniquet est d’un cycle CPU, recopier et compléter la suite des PID des processus dans l’ordre de leur exécution&nbsp;: 11, 20, 32, 11, …

    //// html | div.reponse
    11, 20, 32, 11, 20, 32, 11, 32, 11

    (20 se termine au 5^e^ cycle, 32 au 8^e^, 11 au 9^e^.)
    ////

    **b.** Donner la composition de la suite des PID lorsque le quantum du tourniquet est de deux cycles CPU.

    //// html | div.reponse
    11, 11, 20, 20, 32, 32, 11, 11, 32

    (soit, par quantum&nbsp;: 11, 20, 32, 11, 32.)
    ////

2. L’objectif de la suite de l’exercice est d’implémenter en langage Python l’algorithme du tourniquet. Nous allons utiliser une liste pour simuler la file d’attente des processus et la classe `Processus` dont le constructeur est donné ci-dessous&nbsp;:

    ```python linenums="1"
    class Processus:
        def __init__(self, pid, duree):
            self.pid = pid
            self.duree = duree
            # Le nombre de cycles qui restent à faire :
            self.reste_a_faire = duree
            self.etat = "Prêt"
    ```

    Les états possibles d’un processus sont&nbsp;: "Prêt", "En cours d’exécution", "Suspendu" et "Terminé".

    **a.** Recopier et compléter l’instruction Python suivante permettant de créer la liste d’attente initiale des processus donnés dans le tableau précédent (le processus PID 11 est à l’indice 0 de la liste d’attente)&nbsp;:

    ```python
    liste_attente = [Processus(...,...), ........., .........]
    ```

    //// html | div.reponse
    ```python
    liste_attente = [Processus(11, 4), Processus(20, 2), Processus(32, 3)]
    ```
    ////

    **b.** Recopier (sans les commentaires) et compléter les trois méthodes suivantes de la classe `Processus`&nbsp;:

    ```python
    def execute_un_cycle(self):
        """Met à jour le reste à faire après l'exécution d'un
        cycle."""
        .............................................

    def change_etat(self, nouvel_etat):
        """Change l'état du processus avec la valeur passée en
        paramètre."""
        .............................................

    def est_termine(self):
        """Renvoie True si le processus est terminé, False sinon,
        en se basant sur le reste à faire."""
        .............................................
    ```

    //// html | div.reponse
    ```python
    def execute_un_cycle(self):
        self.reste_a_faire = self.reste_a_faire - 1

    def change_etat(self, nouvel_etat):
        self.etat = nouvel_etat

    def est_termine(self):
        return self.reste_a_faire == 0
    ```
    ////

    **c.** La fonction `tourniquet` ci-dessous implémente l’algorithme décrit dans l’exercice. Elle prend en paramètres une liste d’objets `Processus` donnés par ordre d’arrivée et un nombre entier positif correspondant au quantum. La fonction renvoie la liste des PID dans l’ordre de leur exécution par le processeur.

    Recopier et compléter sur la copie le code manquant.

    ```python linenums="1"
    def tourniquet(liste_attente, quantum):
        ordre_execution = []
        while liste_attente != []:
            # On extrait le premier processus
            processus = liste_attente.pop(0)
            processus.change_etat("En cours d'exécution")
            compteur_tourniquet = 0
            while ............. and ...................:
                ordre_execution.append(.............)
                processus.execute_un_cycle()
                compteur_tourniquet = compteur_tourniquet + 1
            if .............................. :
                processus.change_etat("Suspendu")
                liste_attente.append(processus)
            else:
                processus.change_etat(.........)
        return ordre_execution
    ```

    //// html | div.reponse
    ```python linenums="8"
            while compteur_tourniquet < quantum and not processus.est_termine():
                ordre_execution.append(processus.pid)
                processus.execute_un_cycle()
                compteur_tourniquet = compteur_tourniquet + 1
            if not processus.est_termine() :
                processus.change_etat("Suspendu")
                liste_attente.append(processus)
            else:
                processus.change_etat("Terminé")
    ```
    ////

</div>


## Exercice 3 – Points les plus proches

*Cet exercice porte sur l’algorithmique, la programmation orientée objet et la méthode diviser-pour-régner.*

L’objectif de cet exercice est de trouver les deux points les plus proches dans un nuage de points pour lesquels on connaît les coordonnées dans un repère orthogonal.

On rappelle que la distance entre deux points A et B de coordonnées $(x_A\,;\,y_A)$ et $(x_B\,;\,y_B)$ est donnée par la formule&nbsp;: $AB = \sqrt{(x_B - x_A)^2 + (y_B - y_A)^2}$.

Les coordonnées d’un point seront stockées dans un tuple de deux nombres réels.

Le nuage de points sera représenté en Python par une liste de tuples de taille $n$, $n$ étant le nombre total de points. On suppose qu’il n’y a pas de points confondus (mêmes abscisses et mêmes ordonnées) et qu’il y a au moins deux points dans le nuage.

Pour calculer la racine carrée, on utilisera la fonction `sqrt` du module `math`, pour rappel&nbsp;:

```pycon linenums="1"
>>> from math import sqrt
>>> sqrt(16)
4.0
```

<div class="sl-steps" markdown>

1. Cette partie comprend plusieurs questions générales&nbsp;:

    **a.** Donner le rôle de l’instruction de la ligne 1 du code précédent.

    //// html | div.reponse
    Elle importe la fonction `sqrt` (racine carrée) du module `math`, qui peut ensuite être appelée directement par son nom.
    ////

    **b.** Expliquer le résultat suivant&nbsp;:

    ```pycon linenums="1"
    >>> 0.1 + 0.2 == 0.3
    False
    ```

    //// html | div.reponse
    Les flottants sont représentés en binaire avec un nombre limité de bits. 0,1, 0,2 et 0,3 n’ont pas d’écriture binaire finie&nbsp;: ils sont stockés sous forme de valeurs approchées. La somme des approximations de 0,1 et 0,2 (`0.30000000000000004`) n’est pas égale à l’approximation de 0,3. On ne doit donc pas tester l’égalité de deux flottants.
    ////

    **c.** Expliquer l’erreur suivante&nbsp;:

    ```pycon linenums="1"
    >>> point_A = (3, 4)
    >>> point_A[0]
    3
    >>> point_A[0] = 2
    Traceback (most recent call last):
      File "<console>", line 1, in <module>
    TypeError: 'tuple' object does not support item assignment
    ```

    //// html | div.reponse
    Un tuple est non mutable&nbsp;: on peut lire ses éléments, mais pas les modifier. Pour changer l’abscisse, il faut créer un nouveau tuple, par exemple `point_A = (2, point_A[1])`.
    ////

2. On définit la classe `Segment` ci-dessous&nbsp;:

    ```python linenums="1"
    from math import sqrt
    class Segment:
        def __init__(self, point1, point2):
            self.p1 = point1
            self.p2 = point2
            self.longueur = ....... # à compléter
    ```

    **a.** Recopier et compléter la ligne 6 du constructeur de la classe `Segment`.

    //// html | div.reponse
    ```python linenums="6"
            self.longueur = sqrt((point2[0] - point1[0])**2 + (point2[1] - point1[1])**2)
    ```
    ////

    La fonction `liste_segments` donnée ci-dessous prend en paramètre une liste de points et renvoie une liste contenant les objets `Segment` qu’il est possible de construire à partir de ces points. On considère les segments [AB] et [BA] comme étant confondus et on ajoutera un seul objet dans la liste.

    ```python linenums="1"
    def liste_segments(liste_points):
        n = len(liste_points)
        segments = []
        for i in range(......):
            for j in range(......, n ):
                # On construit le segment à partir des points i et j.
                seg = .....................................
                segments.append(seg) # On l'ajoute à la liste.
        return segments
    ```

    **b.** Recopier la fonction sans les commentaires et compléter le code manquant.

    //// html | div.reponse
    On associe chaque point aux points d’indice strictement supérieur, pour ne construire chaque segment qu’une fois&nbsp;:

    ```python
    def liste_segments(liste_points):
        n = len(liste_points)
        segments = []
        for i in range(n - 1):
            for j in range(i + 1, n):
                seg = Segment(liste_points[i], liste_points[j])
                segments.append(seg)
        return segments
    ```
    ////

    **c.** Donner en fonction de n la longueur de la liste `segments`. Le résultat peut être laissé sous la forme d’une somme.

    //// html | div.reponse
    Pour i = 0 on construit n − 1 segments, pour i = 1 on en construit n − 2, …, pour i = n − 2 un seul&nbsp;:

    $$(n-1) + (n-2) + \dots + 1 = \frac{n(n-1)}{2}$$
    ////

    **d.** Donner, en fonction de n, la complexité en temps de la fonction `liste_segments`.

    //// html | div.reponse
    Le nombre d’itérations est n(n − 1)/2&nbsp;: la complexité est **quadratique**, en O(n²).
    ////

3. L’objectif de cette partie est d’écrire la fonction de recherche des deux points les plus proches en utilisant la méthode diviser-pour-régner.

    On dispose de deux fonctions&nbsp;: `moitie_gauche` (respectivement `moitie_droite`) qui prennent en paramètre une liste et qui renvoient chacune une nouvelle liste contenant la moitié gauche (respectivement la moitié droite) de la liste de départ. Si le nombre d’éléments de celle-ci est impair, l’élément du centre se trouve dans la partie gauche.

    Exemples&nbsp;:

    ```pycon
    >>> liste = [1, 2, 3, 4]
    >>> moitie_gauche(liste)
    [1, 2]
    >>> moitie_droite(liste)
    [3, 4]
    >>> liste = [1, 2, 3, 4, 5]
    >>> moitie_gauche(liste)
    [1, 2, 3]
    >>> moitie_droite(liste)
    [4, 5]
    ```

    Rechercher les deux points les plus proches revient à rechercher le plus court segment parmi ceux qui ont été construits à partir du nuage de points.

    **a.** Écrire la fonction `plus_court_segment` qui prend en paramètre une liste d’objets `Segment` et renvoie l’objet `Segment` dont la longueur est la plus petite.

    On procédera de la façon suivante&nbsp;:

    * Tester si le cas de base est atteint, c’est-à-dire lorsque la liste contient un seul segment&nbsp;;
    * Découper la liste en deux listes de tailles égales (à une unité près)&nbsp;;
    * Appeler récursivement la fonction pour rechercher le minimum dans chacune des deux listes&nbsp;;
    * Comparer les deux valeurs récupérées et renvoyer la plus petite des deux.

    //// html | div.reponse
    ```python
    def plus_court_segment(segments):
        if len(segments) == 1:
            return segments[0]
        seg_g = plus_court_segment(moitie_gauche(segments))
        seg_d = plus_court_segment(moitie_droite(segments))
        if seg_g.longueur <= seg_d.longueur:
            return seg_g
        else:
            return seg_d
    ```
    ////

4. On considère les trois points A (3&nbsp;; 4), B (2&nbsp;; 3) et C (−3&nbsp;; −1).

    **a.** Donner l’instruction Python permettant de construire la variable `nuage_points` contenant les trois points A, B et C.

    //// html | div.reponse
    ```python
    nuage_points = [(3, 4), (2, 3), (-3, -1)]
    ```
    ////

    **b.** En utilisant les fonctions de l’exercice, écrire les instructions Python qui affichent les coordonnées des deux points les plus proches du nuage de points `nuage_points`.

    //// html | div.reponse
    ```python
    segment = plus_court_segment(liste_segments(nuage_points))
    print(segment.p1, segment.p2)
    ```

    On obtient `(3, 4) (2, 3)`&nbsp;: AB = √2 ≈ 1,41, alors que BC = √41 et AC = √61.
    ////

</div>
