---
hide:
  - navigation
---

[:lucide-arrow-left: Retour aux sujets](../index.md#sujets-2023){ .retour }

# Sujet 2023 Polynésie Jour 2

/// html | div.pdf-links
[:lucide-file-down: Sujet complet](../pdfs/23-NSIJ2PO1.pdf){ download="23-NSIJ2PO1.pdf" }
[:lucide-file-down: Exercice 1](../pdfs/23-NSIJ2PO1-1.pdf){ download="23-NSIJ2PO1-1.pdf" }
[:lucide-file-down: Exercice 2](../pdfs/23-NSIJ2PO1-2.pdf){ download="23-NSIJ2PO1-2.pdf" }
[:lucide-file-down: Exercice 3](../pdfs/23-NSIJ2PO1-3.pdf){ download="23-NSIJ2PO1-3.pdf" }
///


## Exercice 1 – Arbres binaires de recherche

*Cet exercice porte sur les arbres binaires, les arbres binaires de recherche, la programmation orientée objet et la récursivité.*

<div class="sl-steps" markdown>

1. On considère l’arbre ci-dessous&nbsp;:

    ![](assets/23-NSIJ2PO1-1.1.svg){ .center-img }

    **a.** Justifier que cet arbre est un arbre binaire.

    //// html | div.reponse
    Chaque nœud a au plus deux fils (un sous-arbre gauche et un sous-arbre droit, éventuellement vides)&nbsp;: 13 a deux fils, 6 a deux fils, 5 a un seul fils (droit), 7, 4 et 1 sont des feuilles.
    ////

    **b.** Indiquer si l’arbre ci-dessus est un arbre binaire de recherche (ABR). Justifier votre réponse.

    //// html | div.reponse
    Non&nbsp;: par exemple 7 est dans le sous-arbre gauche de 6 alors que 7 &gt; 6 (de même, 4 est dans le sous-arbre droit de 13 alors que 4 &lt; 13).
    ////

2. On considère la classe `Noeud`, nous permettant de définir les arbres binaires, définie de la manière suivante en Python&nbsp;:

    ```python linenums="1"
    class Noeud:
        def __init__(self, g, v, d):
            """crée un noeud d'un arbre binaire"""
            self.gauche = g
            self.valeur = v
            self.droit = d
    ```

    On considère également la fonction `construire` ci-dessous qui prend en paramètre deux entiers `mini` et `maxi` et qui renvoie un arbre.

    ```python linenums="1"
    def construire(mini, maxi):
        """mini, maxi: entiers respectant mini <= maxi"""
        assert isinstance(mini, int) and isinstance(...,...) and ...
        if maxi - mini == 1 or maxi - mini == 0:
            return Noeud(None, mini, None)
        elif maxi - mini == 2:
            return Noeud(None, (mini+maxi)//2, None)
        else:
            sag = construire(mini, (mini+maxi)//2)
            sad = construire((mini+maxi)//2, maxi)
            return Noeud(sag, (mini+maxi)//2, sad)
    ```

    La fonction `isinstance(obj, t)` renvoie `True` si l’objet `obj` est du type `t`, sinon `False`.

    **a.** Recopier et compléter sur votre copie la ligne 3 de l’assertion de la fonction `construire` de manière à vérifier les conditions sur les paramètres `mini` et `maxi`.

    //// html | div.reponse
    ```python linenums="3"
        assert isinstance(mini, int) and isinstance(maxi, int) and mini <= maxi
    ```
    ////

    **b.** On exécute l’instruction `construire(0,8)`. Déterminer quels sont les différents appels récursifs de la fonction `construire` exécutés. On représentera ces appels sous forme d’une arborescence, par exemple&nbsp;:

    ![](assets/23-NSIJ2PO1-1.2.svg){ .center-img }

    //// html | div.reponse
    Pour un écart supérieur à 2, l’appel se divise en deux autour du milieu&nbsp;; les appels d’écart 2 ne font plus d’appel récursif&nbsp;:

    ![](assets/23-NSIJ2PO1-1.2C.svg){ .center-img }
    ////

    **c.** Dessiner l’arbre renvoyé par l’instruction `construire(0,8)`.

    //// html | div.reponse
    `construire(0,2)` renvoie la feuille 1, `construire(2,4)` la feuille 3, `construire(4,6)` la feuille 5 et `construire(6,8)` la feuille 7&nbsp;; les nœuds internes portent les milieux 2, 6 et 4&nbsp;:

    ![](assets/23-NSIJ2PO1-1.3C.svg){ .center-img }
    ////

    **d.** Dessiner l’arbre renvoyé par l’instruction `construire(0,3)`.

    //// html | div.reponse
    3 − 0 = 3&nbsp;: la racine vaut (0 + 3)//2 = 1, son sous-arbre gauche est `construire(0,1)` (feuille 0) et son sous-arbre droit `construire(1,3)` (feuille 2)&nbsp;:

    ![](assets/23-NSIJ2PO1-1.4C.svg){ .center-img }
    ////

    **e.** Donner le résultat d’un parcours infixe sur l’arbre obtenu à la question 2.c. Expliquer pourquoi ce parcours permet d’affirmer que l’arbre est un arbre binaire de recherche.

    //// html | div.reponse
    Parcours infixe&nbsp;: 1, 2, 3, 4, 5, 6, 7.

    Un arbre binaire est un ABR si et seulement si son parcours infixe (gauche, racine, droite) donne les valeurs dans l’ordre croissant&nbsp;; c’est le cas ici.
    ////

    **f.** La fonction récursive `maximum` ci-dessous prend en paramètre un arbre binaire de recherche `abr` et renvoie la valeur maximale de ses nœuds. Recopier et compléter les lignes 5 et 7 de cette fonction.

    ```python linenums="1"
    def maximum(abr):
        if abr is None:
            return None
        elif abr.droit is None:
            return .........
        else :
            return .........
    ```

    //// html | div.reponse
    Dans un ABR, le maximum est le nœud le plus à droite&nbsp;:

    ```python linenums="5"
            return abr.valeur
    ```

    ```python linenums="7"
            return maximum(abr.droit)
    ```
    ////

3. On donne l’arbre binaire de recherche `abr_7_noeuds` suivant&nbsp;:

    ![](assets/23-NSIJ2PO1-1.5.svg){ .center-img }

    On donne également ci-dessous la fonction `mystere` qui prend en paramètres un arbre binaire de recherche `abr`, un entier `x` et une liste `liste`.

    ```python linenums="1"
    def mystere(abr, x, liste):
        """
        abr -- arbre binaire de recherche
        x -- int
        liste -- list
        Renvoie -- list"""
        if abr is None:
            return []
        else:
            liste.append(abr.valeur)
            if x == abr.valeur:
                return liste
            elif x < abr.valeur:
                return mystere(abr.gauche, x, liste)
            else:
                return mystere(abr.droit, x, liste)
    ```

    **a.** Donner les résultats obtenus lorsque l’on exécute les instructions `mystere(abr_7_noeuds,5,[])`, puis `mystere(abr_7_noeuds,6,[])` puis `mystere(abr_7_noeuds,2,[])`.

    //// html | div.reponse
    * `mystere(abr_7_noeuds,5,[])` renvoie `[6, 4, 5]`&nbsp;;
    * `mystere(abr_7_noeuds,6,[])` renvoie `[6]`&nbsp;;
    * `mystere(abr_7_noeuds,2,[])` renvoie `[]`&nbsp;: on passe par 6, 4 puis 3, mais 2 n’est pas dans l’arbre et on arrive sur le sous-arbre vide (gauche de 3), qui renvoie une liste vide.
    ////

    **b.** Décrire quel peut être le rôle de la fonction `mystere`.

    //// html | div.reponse
    Elle recherche `x` dans l’ABR et renvoie le chemin suivi depuis la racine jusqu’au nœud de valeur `x` (liste des valeurs rencontrées), ou une liste vide si `x` n’est pas présent dans l’arbre.
    ////

</div>


## Exercice 2 – Location de matériel

*Cet exercice traite du thème base de données, et principalement du modèle relationnel et du langage SQL.*

L’énoncé de cet exercice peut utiliser les mots du langage SQL suivants&nbsp;: `SELECT`, `FROM`, `WHERE`, `JOIN ON`, `INSERT INTO`, `VALUES`, `UPDATE`, `SET`, `DELETE`, `COUNT`, `AND`, `OR`

Un site permet à ses membres de proposer à la location du matériel et de louer du matériel. Ceci permet de mutualiser du matériel entre membres et au propriétaire de rentabiliser cet achat. Le temps d’utilisation du matériel s’en trouve ainsi augmenté et le nombre d’appareils diminué.

Le modèle relationnel est donné par le schéma ci-dessous.

La table `Membre` contient les informations de chaque utilisateur du site (nom, prénom et code postal). La table `Objet` décrit le type d’objet à la location ainsi que son tarif de location journalier.

La table `Reservation` répertorie toutes les réservations effectuées par les membres du site avec notamment leur date de début et de fin de location. La table `Possede` permet de lier les tables `Membre` et `Objet`.

![](assets/23-NSIJ2PO1-2.1.svg){ .center-img }

Conventions utilisées pour le schéma (adaptées ici)&nbsp;: les clés primaires sont soulignées, les clés étrangères sont précédées de #, et un trait relie chaque clé étrangère à la clé primaire qu’elle référence. Tous les identifiants sont de type `INT`, `nom`, `prenom`, `cp` et `description` de type `TEXT`, `tarif` de type `INT`, `date_location` et `date_retour` de type `DATE`.

On donne ci-dessous le contenu de ces tables à un instant donné&nbsp;:

<div class="center-table" markdown>

| id_membre | nom | prenom | cp |
|:--:|:--:|:--:|:--:|
| 1 | "Ali" | "Mohamed" | "69110" |
| 2 | "Alonso" | "Fernando" | "69005" |
| 3 | "Dupont" | "Antoine" | "69003" |
| 4 | "Ferrand" | "Pauline" | "69160" |
| 5 | "Kane" | "Harry" | "69003" |

</div>

/// caption
Membre
///

<div class="center-table" markdown>

| id_membre | id_objet |
|:--:|:--:|
| 1 | 4 |
| 1 | 6 |
| 2 | 4 |
| 3 | 3 |
| 3 | 5 |
| 4 | 1 |
| 4 | 2 |

</div>

/// caption
Possede
///

<div class="center-table" markdown>

| id_objet | description | tarif |
|:--:|:--:|:--:|
| 1 | "Nettoyeur haute pression" | 20 |
| 2 | "Taille-haie" | 15 |
| 3 | "Perforatrice" | 15 |
| 4 | "Appareil à raclette" | 10 |
| 5 | "Scie circulaire" | 15 |
| 6 | "Appareil à gaufre" | 10 |

</div>

/// caption
Objet
///

<div class="center-table" markdown>

| id_reservation | id_objet | id_membre | date_location | date_retour |
|:--:|:--:|:--:|:--:|:--:|
| 1 | 4 | 5 | 2022-02-18 | 2022-02-19 |
| 2 | 1 | 2 | 2022-05-05 | 2022-05-06 |
| 3 | 3 | 1 | 2022-07-10 | 2022-07-12 |
| 4 | 3 | 1 | 2022-08-12 | 2022-08-14 |
| 5 | 2 | 2 | 2022-10-20 | 2022-10-22 |
| 6 | 2 | 2 | 2022-10-20 | 2022-10-22 |

</div>

/// caption
Reservation
///

<div class="sl-steps" markdown>

1. Dans cette partie, on ne demande pas de requête SQL. En étudiant le contenu des tables ci-dessus&nbsp;:

    **a.** Indiquer quels sont les prénoms et noms du ou des membres du site qui proposent la location d’un appareil à raclette&nbsp;;

    //// html | div.reponse
    L’appareil à raclette a l’`id_objet` 4, possédé par les membres 1 et 2&nbsp;: **Mohamed Ali** et **Fernando Alonso**.
    ////

    **b.** Donner le prénom et le nom du membre qui ne propose pas d’objet à la location.

    //// html | div.reponse
    Le membre 5 n’apparaît pas dans `Possede`&nbsp;: **Harry Kane**.
    ////

2. **a.** Donner le résultat de la requête suivante&nbsp;:

    ```sql
    SELECT nom, prenom FROM Membre WHERE cp = "69003";
    ```

    //// html | div.reponse
    /// html | div.center-table
    | nom | prenom |
    |:--:|:--:|
    | Dupont | Antoine |
    | Kane | Harry |
    ///
    ////

    **b.** Écrire une requête permettant de connaître le tarif de location d’une scie circulaire.

    //// html | div.reponse
    ```sql
    SELECT tarif FROM Objet WHERE description = "Scie circulaire";
    ```
    ////

    **c.** Écrire une requête permettant de modifier le tarif de location d’un nettoyeur à haute pression pour le passer à 15 € par jour au lieu de 20 € par jour.

    //// html | div.reponse
    ```sql
    UPDATE Objet SET tarif = 15
    WHERE description = "Nettoyeur haute pression";
    ```
    ////

    **d.** Écrire une requête SQL permettant d’ajouter Wendie Renard habitant à Villeurbanne (code postal 69100) dans la table `Membre`, avec un `id_membre` de 6.

    //// html | div.reponse
    ```sql
    INSERT INTO Membre VALUES (6, "Renard", "Wendie", "69100");
    ```
    ////

3. **a.** Expliquer la limitation importante d’utilisation du service offert par le site si l’on utilisait le couple de clés étrangères (`id_objet`, `id_membre`) en tant que clé primaire de la relation `Reservation`.

    //// html | div.reponse
    Un même membre ne pourrait réserver un même type d’objet qu’une seule fois&nbsp;: deux réservations auraient la même clé. Par exemple, les réservations 3 et 4 (le membre 1 loue deux fois la perforatrice, à des dates différentes) seraient impossibles.
    ////

    **b.** Mohamed Ali décide de ne plus être membre du site. Il faut donc le supprimer de la table `Membre` à l’aide de la requête&nbsp;:

    ```sql
    DELETE FROM Membre
    WHERE nom = "Ali" AND prenom ="Mohamed";
    ```

    Expliquer pourquoi cette requête produit une erreur.

    //// html | div.reponse
    Son identifiant (1) est référencé par des clés étrangères dans les tables `Possede` et `Reservation`. Le supprimer laisserait des références vers un membre inexistant&nbsp;: la contrainte d’intégrité référentielle interdit cette suppression.
    ////

    **c.** Proposer une suite de requêtes utilisant le mot clé `DELETE`, précédant la requête ci-dessus pour supprimer correctement Mohamed Ali, dont l’`id_membre` est 1, de la base de données.

    Rappel&nbsp;: la relation `Objet` décrit le type d’objet à la location. Il n’y a pas d’objet à supprimer dans cette table lors du départ d’un membre.

    //// html | div.reponse
    ```sql
    DELETE FROM Reservation WHERE id_membre = 1;
    DELETE FROM Possede WHERE id_membre = 1;
    ```
    ////

4. Dans cette partie, les requêtes utilisent des jointures entre tables. On supposera donc les numéros `id_membre` et `id_objet` non connus.

    **a.** Écrire une requête permettant de compter le nombre de réservations réalisées par Fernando Alonso.

    //// html | div.reponse
    ```sql
    SELECT COUNT(*)
    FROM Reservation
    JOIN Membre ON Reservation.id_membre = Membre.id_membre
    WHERE Membre.nom = "Alonso" AND Membre.prenom = "Fernando";
    ```

    Avec les données ci-dessus, on obtient 3 (les réservations 5 et 6 sont d’ailleurs identiques, sans doute un doublon).
    ////

    **b.** Écrire une requête permettant de connaître les noms et prénoms des membres possédant un appareil à raclette.

    //// html | div.reponse
    ```sql
    SELECT Membre.nom, Membre.prenom
    FROM Membre
    JOIN Possede ON Membre.id_membre = Possede.id_membre
    JOIN Objet ON Possede.id_objet = Objet.id_objet
    WHERE Objet.description = "Appareil à raclette";
    ```
    ////

</div>


## Exercice 3 – Processus et ordonnancement

*Cet exercice traite du thème architecture matérielle, et plus particulièrement des processus et leur ordonnancement.*

<div class="sl-steps" markdown>

1. Avec la commande `ps -aef` on obtient l’affichage suivant&nbsp;:

    ```
    PID  PPID  C STIME TTY          TIME CMD
    8600     2  0 17:38 ?        00:00:00 [kworker/u2:0-fl]
    8859     2  0 17:40 ?        00:00:00 [kworker/0:1-eve]
    8866     2  0 17:40 ?        00:00:00 [kworker/0:10-ev]
    8867     2  0 17:40 ?        00:00:00 [kworker/0:11-ev]
    8887  6217  0 17:40 pts/0    00:00:00 bash
    9562     2  0 17:45 ?        00:00:00 [kworker/u2:1-ev]
    9594     2  0 17:45 ?        00:00:00 [kworker/0:0-ev]
    9617  8887 21 17:46 pts/0    00:00:06 /usr/lib/firefox/firefox
    9657  9617 17 17:46 pts/0    00:00:04 /usr/lib/firefox/firefox -contentproc -childID
    9697  9617  4 17:46 pts/0    00:00:01 /usr/lib/firefox/firefox -contentproc -childID
    9750  9617  3 17:46 pts/0    00:00:00 /usr/lib/firefox/firefox -contentproc -childID
    9794  9617 11 17:46 pts/0    00:00:00 /usr/lib/firefox/firefox -contentproc -childID
    9795  9794  0 17:46 pts/0    00:00:00 /usr/lib/firefox/firefox
    9802  7441  0 17:46 pts/2    00:00:00 ps -aef
    ```

    On rappelle que&nbsp;:

    * PID = Identifiant d’un processus (Process Identification)
    * PPID = Identifiant du processus parent d’un processus (Parent Process Identification)

    **a.** Donner sous forme d’un arbre de PID la hiérarchie des processus liés à *firefox*.

    //// html | div.reponse
    ```
    8887 (bash)
    └── 9617
        ├── 9657
        ├── 9697
        ├── 9750
        └── 9794
            └── 9795
    ```
    ////

    **b.** Indiquer la commande qui a lancé le premier processus de *firefox*.

    //// html | div.reponse
    Le processus 9617 a pour parent 8887, c’est-à-dire le shell **`bash`** (dans le terminal pts/0), dans lequel la commande `/usr/lib/firefox/firefox` a été saisie.
    ////

    **c.** La commande `kill` permet de supprimer un processus à l’aide de son PID (par exemple `kill 8600`). Indiquer la commande qui permettra de supprimer tous les processus liés à *firefox* et uniquement cela.

    //// html | div.reponse
    ```
    kill 9617 9657 9697 9750 9794 9795
    ```

    (Tuer le processus parent 9617 entraîne en pratique l’arrêt de ses fils, mais il ne faut surtout pas tuer `bash`, 8887.)
    ////

2. **a.** Recopier et compléter le schéma ci-dessous avec les termes suivants concernant l’ordonnancement des processus&nbsp;: Élu, En attente, Prêt, Blocage, Déblocage, Mise en exécution

    ![](assets/23-NSIJ2PO1-3.1.svg){ .center-img }

    //// html | div.reponse
    ![](assets/23-NSIJ2PO1-3.1C.svg){ .center-img }
    ////

    On donne dans le tableau ci-dessous quatre processus qui doivent être exécutés par un processeur. Chaque processus a un instant d’arrivée et une durée, donnés en nombre de cycles du processeur.

    /// html | div.center-table
    | Processus | P1 | P2 | P3 | P4 |
    |:--|:--:|:--:|:--:|:--:|
    | **Instant d’arrivée** | 0 | 2 | 3 | 7 |
    | Durée | 8 | 6 | 2 | 2 |
    ///

    Les processus sont placés dans une file d’attente en fonction de leur instant d’arrivée. On se propose d’ordonnancer ces quatre processus avec la méthode suivante&nbsp;:

    * Parmi les processus présents en liste d’attente, l’ordonnanceur choisit celui dont la durée restante est la plus courte&nbsp;;
    * Le processeur exécute un cycle de ce processus puis l’ordonnanceur désigne de nouveau le processus dont la durée restante est la plus courte&nbsp;;
    * En cas d’égalité de temps restant entre plusieurs processus, celui choisi sera celui dont l’instant d’arrivée est le plus ancien&nbsp;;
    * Tout ceci jusqu’à épuisement des processus en liste d’attente.

    On donne en exemple ci-dessous, l’ordonnancement des quatre processus de l’exemple précédent suivant l’algorithme ci-dessus.

    ![](assets/23-NSIJ2PO1-3.2.svg){ .center-img }

    On définit le temps d’exécution d’un processus comme la différence entre son instant de terminaison et son instant d’arrivée.

    **b.** Calculer la moyenne des temps d’exécution des quatre processus.

    //// html | div.reponse
    /// html | div.center-table
    | Processus | P1 | P2 | P3 | P4 |
    |:--|:--:|:--:|:--:|:--:|
    | Terminaison | 12 | 18 | 5 | 9 |
    | Temps d’exécution | 12 − 0 = 12 | 18 − 2 = 16 | 5 − 3 = 2 | 9 − 7 = 2 |
    ///

    Moyenne&nbsp;: (12 + 16 + 2 + 2) / 4 = 32 / 4 = **8 cycles**.
    ////

    On se propose de modifier l’ordonnancement des processus. L’algorithme reste identique à celui présenté précédemment mais au lieu d’exécuter un seul cycle, le processeur exécutera à chaque fois deux cycles du processus choisi. En cas d’égalité de temps restant, l’ordonnanceur départagera toujours en fonction de l’instant d’arrivée.

    **c.** Recopier et compléter le schéma ci-dessous donnant le nouvel ordonnancement des quatre processus.

    ![](assets/23-NSIJ2PO1-3.3.svg){ .center-img }

    //// html | div.reponse
    * t = 2&nbsp;: P1 (reste 6) et P2 (6) sont à égalité, P1 est plus ancien&nbsp;: P1 jusqu’à t = 4 (reste 4).
    * t = 4&nbsp;: P3 (2) est le plus court&nbsp;: P3 jusqu’à t = 6, terminé.
    * t = 6&nbsp;: P1 (4) avant P2 (6)&nbsp;: P1 jusqu’à t = 8 (reste 2).
    * t = 8&nbsp;: P1 (2) et P4 (2) à égalité, P1 plus ancien&nbsp;: P1 jusqu’à t = 10, terminé.
    * Puis P4 de 10 à 12 et P2 de 12 à 18.

    ![](assets/23-NSIJ2PO1-3.3C.svg){ .center-img }
    ////

    **d.** Calculer la nouvelle moyenne des temps d’exécution des quatre processus et indiquer si cet ordonnancement est plus performant que le précédent.

    //// html | div.reponse
    P1&nbsp;: 10 − 0 = 10&nbsp;; P2&nbsp;: 18 − 2 = 16&nbsp;; P3&nbsp;: 6 − 3 = 3&nbsp;; P4&nbsp;: 12 − 7 = 5.

    Moyenne&nbsp;: (10 + 16 + 3 + 5) / 4 = 34 / 4 = **8,5 cycles**, supérieure à 8&nbsp;: cet ordonnancement est **moins performant** que le précédent.
    ////

3. On se propose de programmer l’algorithme du premier ordonnanceur. Chaque processus sera représenté par une liste comportant autant d’éléments que de durées (en nombre de cycles). Pour simuler la date de création de chaque processus, on ajoutera en fin de liste de chaque processus autant de chaînes de caractères vides que la valeur de leur date de création.

    ```python linenums="1"
    p1 = ['1.8','1.7','1.6','1.5','1.4','1.3','1.2','1.1']
    p2 = ['2.6','2.5','2.4','2.3','2.2','2.1','','']
    p3 = ['3.2','3.1','','','']
    p4 = ['4.2','4.1','','','','','','','']
    liste_proc = [p1, p2, p3, p4]
    ```

    La fonction `choix_processus` est chargée de sélectionner le processus dont le temps restant d’exécution est le plus court parmi les processus en liste d’attente.

    **a.** Recopier sans les commentaires et compléter la fonction `choix_processus` ci-dessous. Le code peut contenir plusieurs lignes.

    ```python linenums="1"
    def choix_processus(liste_attente):
        """Renvoie l'indice du processus le plus court parmi
        ceux présents en liste d'attente liste_attente"""
        if liste_attente != []:
            mini = len(liste_attente[0])
            indice = 0
            ...
            return indice
    ```

    //// html | div.reponse
    La liste d’attente est rangée par ordre d’arrivée&nbsp;; la comparaison stricte `<` garde donc, en cas d’égalité, le processus arrivé le premier.

    ```python linenums="1"
    def choix_processus(liste_attente):
        if liste_attente != []:
            mini = len(liste_attente[0])
            indice = 0
            for i in range(1, len(liste_attente)):
                if len(liste_attente[i]) < mini:
                    mini = len(liste_attente[i])
                    indice = i
            return indice
    ```
    ////

    Une fonction `scrutation` (non étudiée) est chargée de parcourir la liste `liste_proc` de tous les processus et de renvoyer la liste d’attente des processus en fonction de leur arrivée. À chaque exécution de `scrutation`, les processus présents (sans chaînes de caractères vides en fin de liste) sont ajoutés à la liste d’attente. La fonction supprime pour les autres un élément de chaîne de caractères vides.

    **b.** Recopier et compléter les différentes instructions de la fonction `ordonnancement` pour réaliser le fonctionnement désiré.

    ```python linenums="1"
    def ordonancement(liste_proc):
        """Exécute l'algorithme d'ordonnancement
        liste_proc -- liste des processus
        Renvoie la liste d'exécution des processus"""
        execution = []
        attente = scrutation(liste_proc, [])
        while attente != []:
            indice = choix_processus(attente)
            ... # A FAIRE (plusieurs lignes de code) ...
            attente = scrutation(liste_proc, attente)
        return execution
    ```

    //// html | div.reponse
    On exécute un cycle du processus choisi en retirant le premier élément de sa liste, que l’on ajoute à la liste d’exécution&nbsp;; si le processus est terminé (liste vide), on le retire de la liste d’attente.

    ```python linenums="8"
            indice = choix_processus(attente)
            processus = attente[indice]
            execution.append(processus.pop(0))
            if processus == []:
                attente.pop(indice)
            attente = scrutation(liste_proc, attente)
    ```
    ////

</div>
