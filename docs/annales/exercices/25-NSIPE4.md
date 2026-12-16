---
hide:
  - navigation
---

[:lucide-arrow-left: Retour aux sujets](../index.md#sujets-2025){ .retour }

# Sujet 2025 Asie (remplacement)

/// html | div.pdf-links
[:lucide-file-down: Sujet complet](../pdfs/25-NSIPE4.pdf){ download="25-NSIPE4.pdf" }
[:lucide-file-down: Exercice 1](../pdfs/25-NSIPE4-1.pdf){ download="25-NSIPE4-1.pdf" }
[:lucide-file-down: Exercice 2](../pdfs/25-NSIPE4-2.pdf){ download="25-NSIPE4-2.pdf" }
[:lucide-file-down: Exercice 3](../pdfs/25-NSIPE4-3.pdf){ download="25-NSIPE4-3.pdf" }
///


## Exercice 1 – Club de tennis

*Cet exercice porte sur les bases de données relationnelles et les requêtes SQL.*

Dans cet exercice, on pourra utiliser les clauses du langage SQL pour&nbsp;:

* construire des requêtes d’interrogation à l’aide de `SELECT`, `FROM`, `WHERE` (avec les opérateurs logiques `AND`, `OR`), `JOIN ... ON`&nbsp;;
* construire des requêtes d’insertion et de mise à jour à l’aide de `UPDATE`, `INSERT`, `DELETE`&nbsp;;
* affiner les recherches à l’aide de `ORDER BY`.

Pour analyser les résultats et les performances de plusieurs joueurs et joueuses de tennis d’un club, on élabore une base de données relationnelle. Les données récoltées lors de plusieurs tournois, au fil des saisons, doivent ensuite permettre de fournir des statistiques. Chacune des requêtes demandées devra être écrite en langage SQL.

Voici un extrait de la table `joueurs` dans cette base&nbsp;:

<div class="center-table" markdown>

| id | nom | prenom | genre |
|:-:|:-:|:-:|:-:|
| 1 | Durand | Enzo | 1 |
| 2 | Panais | Lise | 2 |
| 3 | Alpin | Lucas | 1 |
| 4 | Benard | Elsa | 2 |
| 5 | Benard | Emma | 2 |

</div>
/// caption
joueurs
///

* `id` est de type `INT`, cet attribut est la clé primaire de cette table&nbsp;;
* `nom` est de type `TEXT`&nbsp;;
* `prenom` est de type `TEXT`&nbsp;;
* `genre` est de type `INT` (1 pour un joueur, 2 pour une joueuse).

<div class="sl-steps" markdown>

1. Expliquer pourquoi l’attribut `nom` ne peut pas être choisi comme clé primaire.

    //// html | div.reponse
    Une clé primaire doit prendre une valeur différente pour chaque enregistrement. Or deux joueuses portent le même nom, `Benard` (Elsa et Emma)&nbsp;: `nom` ne permet pas d’identifier de façon unique une ligne de la table.
    ////

1. Écrire une requête permettant d’obtenir les noms et prénoms des joueuses du club.

    //// html | div.reponse
    ```sql
    SELECT nom, prenom
    FROM joueurs
    WHERE genre = 2;
    ```
    ////

1. Écrire une requête permettant d’ajouter dans la table le joueur dont le prénom est Nathan et le nom est Gervais, en choisissant une valeur pour l’identifiant `id` cohérente avec le reste de la base.

    //// html | div.reponse
    Le plus grand identifiant utilisé est 5&nbsp;; on choisit 6&nbsp;:

    ```sql
    INSERT INTO joueurs VALUES (6, 'Gervais', 'Nathan', 1);
    ```
    ////

</div>

On s’intéresse maintenant à la table `competitions`, répertoriant les différents tournois auxquels ont participé les joueurs et joueuses du club.

<div class="center-table" markdown>

| id | nom | annee |
|:-:|:-:|:-:|
| 1 | Open de Tours | 2022 |
| 2 | Tournoi de Blois | 2023 |
| 3 | Open de Toums | 2023 |
| 4 | Open de Nantes | 2023 |
| 5 | Open de Nantes | 2021 |
| 6 | Tournoi d’Angers | 2024 |

</div>
/// caption
competitions
///

* `id` est de type `INT`, il s’agit de la clé primaire de cette table&nbsp;;
* `nom` est de type `TEXT`&nbsp;;
* `annee` est de type `INT`.

<div class="sl-steps" start="4" markdown>

1. Une faute de frappe s’est glissée dans le nom de la compétition d’identifiant 3. Écrire une requête permettant de corriger le nom en `Open de Tours`.

    //// html | div.reponse
    ```sql
    UPDATE competitions
    SET nom = 'Open de Tours'
    WHERE id = 3;
    ```
    ////

1. Écrire une requête permettant d’obtenir la liste des noms des tournois, ainsi que leur année, en triant par année croissante.

    //// html | div.reponse
    ```sql
    SELECT nom, annee
    FROM competitions
    ORDER BY annee;
    ```
    ////

</div>

Le lien entre ces deux tables se fait à l’aide d’une table `participe`. Celle-ci contient aussi les statistiques recueillies lors de cette participation.

<div class="center-table" markdown>

| id_joueur | id_compet | nb_fautes | nb_gagnant | aces |
|:-:|:-:|:-:|:-:|:-:|
| 1 | 1 | 16 | 12 | 1 |
| 3 | 1 | 14 | 8 | 2 |
| 1 | 3 | 7 | 15 | 2 |
| 3 | 3 | 12 | 8 | 1 |
| 2 | 2 | 15 | 10 | 3 |
| 2 | 4 | 10 | 17 | 0 |
| 4 | 4 | 7 | 18 | 4 |
| 5 | 4 | 11 | 15 | 1 |

</div>
/// caption
participe
///

* `id_joueur` est de type `INT` et est une clé étrangère se rattachant à la table `joueurs`&nbsp;;
* `id_compet` est de type `INT` et est une clé étrangère se rattachant à la table `competitions`&nbsp;;
* `nb_fautes` est de type `INT` et donne le nombre de fautes directes faites durant le tournoi&nbsp;;
* `nb_gagnant` est de type `INT` et donne le nombre de coups gagnants réalisés durant le tournoi&nbsp;;
* `aces` est de type `INT` et donne le nombre de services gagnants non touchés par l’adversaire durant le tournoi&nbsp;;
* la clé primaire de la table est constituée du couple des attributs `id_joueur` et `id_compet`.

<div class="sl-steps" start="6" markdown>

1. Écrire une requête permettant d’obtenir le nom et le prénom des joueurs et des joueuses ayant obtenu un nombre de coups gagnants strictement supérieur au nombre de fautes lors d’une compétition, la même personne pouvant apparaître plusieurs fois si elle a rempli ces conditions lors de plusieurs compétitions.

    //// html | div.reponse
    ```sql
    SELECT joueurs.nom, joueurs.prenom
    FROM joueurs
    JOIN participe ON joueurs.id = participe.id_joueur
    WHERE participe.nb_gagnant > participe.nb_fautes;
    ```
    ////

1. Écrire une requête permettant d’obtenir le nom, le prénom des joueuses et le nom des compétitions auxquelles elles ont participé en 2023.

    //// html | div.reponse
    ```sql
    SELECT joueurs.nom, joueurs.prenom, competitions.nom
    FROM joueurs
    JOIN participe ON joueurs.id = participe.id_joueur
    JOIN competitions ON competitions.id = participe.id_compet
    WHERE joueurs.genre = 2 AND competitions.annee = 2023;
    ```
    ////

1. On souhaite supprimer de la table `joueurs` la joueuse Emma Benard qui ne fait plus partie du club. Déterminer quelle précaution on doit prendre avant de pouvoir le faire. Justifier.

    //// html | div.reponse
    Emma Benard (`id` 5) apparaît dans la table `participe` (compétition 4). Comme `id_joueur` est une clé étrangère vers `joueurs`, la contrainte d’intégrité référentielle interdit de supprimer la joueuse tant que des lignes y font référence. Il faut donc d’abord supprimer ses participations&nbsp;:

    ```sql
    DELETE FROM participe WHERE id_joueur = 5;
    DELETE FROM joueurs WHERE id = 5;
    ```
    ////

1. Une joueuse du club, de prénom Agathe et de nom Turion, a participé au Tournoi de Blois en 2024, où elle a fait 14 fautes directes, réalisé 15 coups gagnants et servi 2 aces. Écrire les différentes requêtes, dans le bon ordre, permettant d’insérer cette joueuse et ses résultats dans la base, en choisissant pour identifiant pour la table `joueurs` la valeur 7 et pour la table `competitions` la valeur 5.

    //// html | div.reponse
    Il faut d’abord créer la joueuse et la compétition (le Tournoi de Blois 2024 est une nouvelle compétition, distincte de celle de 2023), puis la participation, qui y fait référence&nbsp;:

    ```sql
    INSERT INTO joueurs VALUES (7, 'Turion', 'Agathe', 2);
    INSERT INTO competitions VALUES (5, 'Tournoi de Blois', 2024);
    INSERT INTO participe VALUES (7, 5, 14, 15, 2);
    ```

    Remarque&nbsp;: dans l’extrait donné, l’identifiant 5 est déjà utilisé (Open de Nantes 2021)&nbsp;; en pratique, la deuxième insertion serait refusée et il faudrait choisir un identifiant libre (par exemple 7) pour la compétition, et l’utiliser aussi dans la table `participe`.
    ////

</div>


## Exercice 2 – Réseau d’un aéroport

*Cet exercice porte sur les réseaux, le routage, les graphes et la programmation.*

Un aéroport dispose d’un réseau informatique décomposé en différents sous-réseaux&nbsp;:

* Navigation (N)&nbsp;: utilisé principalement par la tour de contrôle&nbsp;;
* Guichets (G)&nbsp;: utilisé aux guichets dans le hall&nbsp;;
* Achats (A)&nbsp;: utilisé sur les bornes d’achat placées dans le hall&nbsp;;
* Sécurité (S)&nbsp;: utilisé aux contrôles de sécurité&nbsp;;
* Portes (P)&nbsp;: utilisé au niveau des portes d’accès aux avions&nbsp;;
* Bagages (B)&nbsp;: utilisé par les services qui gèrent le transit des bagages&nbsp;;
* Commerces (C)&nbsp;: utilisé par tous les commerces.

Le réseau possède l’architecture suivante, où R1, R2, R3, R4, R5, R6 et R7 sont des routeurs&nbsp;:

![](assets/25-NSIPE4-2.1.svg){ .center-img }
/// caption
Figure 1. Schéma du réseau.
///

### Partie A&nbsp;: Réseau et adressage

On souhaite ajouter des machines sur le sous-réseau Commerces sur lequel sont déjà connectées 207 machines. L’adresse du sous-réseau est 137.254.128.0 et le masque de sous-réseau utilisé est 255.255.255.0 (l’adresse IP du réseau est donc 137.254.128.0/24 en notation CIDR). On rappelle que cela signifie que les adresses IP du réseau ont toutes en commun leurs 24 premiers bits lorsque les adresses IP sont écrites en binaire.

À part le routeur, toutes les machines déjà présentes sur le sous-réseau sont numérotées dans l’ordre croissant en partant de la plus petite IP disponible.

<div class="sl-steps" markdown>

1. Parmi les deux adresses IP suivantes&nbsp;: 137.254.128.200 et 137.254.128.210, donner l’adresse IP de la machine déjà connectée au sous-réseau Commerces.

    //// html | div.reponse
    L’adresse 137.254.128.0 est celle du réseau&nbsp;; les 207 machines occupent donc les adresses 137.254.128.1 à 137.254.128.207. La machine déjà connectée est **137.254.128.200**&nbsp;; l’adresse 137.254.128.210 est encore libre.
    ////

1. Préciser s’il est possible ou non d’ajouter 132 machines sur le sous-réseau Commerces, en justifiant la réponse.

    //// html | div.reponse
    Avec un masque /24, il reste 8 bits pour numéroter les machines, soit $2^8 = 256$ adresses. On retire l’adresse du réseau (.0) et l’adresse de diffusion (.255)&nbsp;: 254 adresses utilisables, dont une pour le routeur, soit 253 machines au maximum. Il y a déjà 207 machines, il reste donc $253 - 207 = 46$ adresses libres&nbsp;: **il n’est pas possible** d’ajouter 132 machines.
    ////

</div>

### Partie B&nbsp;: Programmation d’un protocole de routage

Dans la suite de l’exercice, pour simplifier, on ne considère que les routeurs. Les tables de routage simplifiées sont données dans le tableau suivant, précisant pour chaque routeur en tête de colonne, la passerelle (c’est-à-dire le routeur à contacter) correspondant au routeur destination en début de ligne.

<div class="center-table" markdown>

| Destination \ Source | R1 | R2 | R3 | R4 | R5 | R6 | R7 |
|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
| **R1** | | R1 | R1 | R6 | R2 | R4 | R4 |
| **R2** | R2 | | R2 | R3 | R2 | R5 | R6 |
| **R3** | R3 | R3 | | R3 | R6 | R3 | R4 |
| **R4** | R3 | R3 | R4 | | R6 | R4 | R4 |
| **R5** | R2 | R5 | R2 | R6 | | R5 | R6 |
| **R6** | R2 | R5 | R6 | R6 | R6 | | R6 |
| **R7** | R3 | R3 | R6 | R7 | R6 | R7 | |

</div>

Ainsi, selon ce tableau, si le routeur R3 reçoit des données à transmettre au routeur R5, il enverra ses données au routeur R2.

<div class="sl-steps" start="3" markdown>

1. Donner la liste des routeurs par lesquels transite un message envoyé depuis une machine du sous-réseau Navigation à destination d’une machine du sous-réseau Commerces.

    //// html | div.reponse
    Navigation est relié à R1 et Commerces à R7. Ligne R7 du tableau&nbsp;: R1 envoie à R3, R3 envoie à R6, R6 envoie à R7.

    Le message transite par **R1 → R3 → R6 → R7**.
    ////

1. Décrire le problème rencontré lorsque qu’une machine du sous-réseau Commerces envoie des données à destination d’une machine du sous-réseau Navigation.

    //// html | div.reponse
    Ligne R1 du tableau&nbsp;: R7 envoie à R4, R4 envoie à R6, mais R6 renvoie à R4, qui renvoie à R6… Les paquets **tournent en boucle** entre R4 et R6 et n’atteignent jamais R1&nbsp;; ils finissent par être détruits lorsque leur durée de vie (TTL) atteint 0.
    ////

</div>

Pour éviter ce problème, on veut reconfigurer les routeurs en réécrivant leurs tables de routage à l’aide d’un programme. Pour y parvenir, on modélisera le réseau par un graphe.

Dans toute la suite, les sommets du graphe, qui représenteront les routeurs du réseau, seront décrits par leur nom (type `str`) et un graphe sera représenté par un dictionnaire associant à chaque sommet la liste des sommets qui lui sont liés par une arête.

Pour la prochaine question uniquement, on considère le réseau obtenu en se limitant aux routeurs R1, R2, R3 et R5. On obtient alors le réseau suivant&nbsp;:

![](assets/25-NSIPE4-2.2.svg){ .center-img }
/// caption
Figure 2. Schéma du réseau restreint aux routeurs R1, R2, R3 et R5.
///

<div class="sl-steps" start="5" markdown>

1. Donner le dictionnaire correspondant au réseau de la Figure 2.

    //// html | div.reponse
    ```python
    g = {'R1': ['R2', 'R3'],
         'R2': ['R1', 'R3', 'R5'],
         'R3': ['R1', 'R2'],
         'R5': ['R2']}
    ```
    ////

1. Rappeler le principe d’une fonction récursive.

    //// html | div.reponse
    Une fonction récursive est une fonction qui s’appelle elle-même, sur un problème «&nbsp;plus petit&nbsp;». Elle comporte un ou plusieurs cas de base, traités sans appel récursif, qui garantissent que la suite des appels s’arrête.
    ////

</div>

Pour remplir les tables de routage en évitant le problème soulevé à la question 4, on souhaite utiliser le protocole RIP, qui minimise le nombre de routeurs par lesquels les paquets transitent. Une première idée est de construire la liste de tous les chemins possibles reliant ces deux routeurs puis de choisir un chemin le plus court possible dans cette liste.

On suppose que l’on dispose d’une fonction `liste_chemins(graphe, r_depart, r_arrivee)` qui prend en paramètres un graphe, un routeur de départ et un routeur d’arrivée et qui renvoie la liste de tous les chemins liant les deux routeurs, les chemins étant représentés par les listes des routeurs par lesquels passer.

En notant `g` le graphe écrit à la question 5, on a donc&nbsp;:

```pycon
>>> liste_chemins(g, 'R1', 'R5')
[['R1', 'R2', 'R5'], ['R1', 'R3', 'R2', 'R5']]
```

On a besoin de connaître un chemin le plus court possible entre deux routeurs en utilisant le protocole RIP.

<div class="sl-steps" start="7" markdown>

1. Écrire une fonction `plus_court_chemin(graphe, r_depart, r_arrivee)` qui renvoie une liste représentant un des plus courts chemins entre les routeurs `r_depart` et `r_arrivee` en utilisant le protocole RIP. On utilisera la fonction `liste_chemins` définie à la question précédente.

    //// html | div.reponse
    Avec RIP, la longueur d’un chemin est son nombre de sauts&nbsp;: on cherche le chemin contenant le moins de routeurs.

    ```python linenums="1"
    def plus_court_chemin(graphe, r_depart, r_arrivee):
        chemins = liste_chemins(graphe, r_depart, r_arrivee)
        meilleur = chemins[0]
        for chemin in chemins:
            if len(chemin) < len(meilleur):
                meilleur = chemin
        return meilleur
    ```
    ////

</div>

L’agent responsable du réseau consulte un informaticien au sujet de cette fonction. Il lui explique que cette fonction a un défaut&nbsp;: construire tous les chemins liant deux routeurs peut être long pour un réseau étendu. En effet, le nombre de chemins augmente de façon quasi exponentielle avec le nombre de routeurs. Pour remédier à ce problème et améliorer le temps d’exécution de la recherche d’un plus court chemin, l’informaticien lui propose d’utiliser une autre approche basée sur un parcours en largeur du graphe. En effet, avec un tel parcours, si un chemin est trouvé, il est forcément de longueur minimale.

<div class="sl-steps" start="8" markdown>

1. Compléter la fonction `plus_court_chemin_largeur(graphe, r_depart, r_arrivee)` suivante qui traduit l’idée de l’informaticien, réalisant un parcours en largeur et dans laquelle le dictionnaire `dict_chemins` associe à un routeur le chemin reliant `r_depart` à ce routeur.

    ```python
    def plus_court_chemin_largeur(graphe, r_depart, r_arrivee):
        dict_chemins = {}
        L = [r_depart]
        sommets_marques = [r_depart]
        dict_chemins[r_depart] = [r_depart]
        for r in L:
            for s_r in graphe[r]:
                if not s_r in sommets_marques:
                    sommets_marques.append(...)
                    dict_chemins[s_r] = dict_chemins[r] + [s_r]
                    if s_r == r_arrivee :
                        return ...
                    L.append(s_r)
    ```

    //// html | div.reponse
    ```python hl_lines="9 12"
    def plus_court_chemin_largeur(graphe, r_depart, r_arrivee):
        dict_chemins = {}
        L = [r_depart]
        sommets_marques = [r_depart]
        dict_chemins[r_depart] = [r_depart]
        for r in L:
            for s_r in graphe[r]:
                if not s_r in sommets_marques:
                    sommets_marques.append(s_r)
                    dict_chemins[s_r] = dict_chemins[r] + [s_r]
                    if s_r == r_arrivee :
                        return dict_chemins[s_r]
                    L.append(s_r)
    ```

    La boucle `for r in L` parcourt aussi les éléments ajoutés à `L` pendant la boucle&nbsp;: `L` joue le rôle de la file du parcours en largeur.
    ////

1. Écrire alors une fonction `table_routage(graphe, routeur)` qui renvoie la table de routage du routeur passé en paramètre sous la forme d’un dictionnaire associant à chaque routeur destination la passerelle correspondante. On pourra utiliser les fonctions écrites dans les questions précédentes.

    //// html | div.reponse
    La passerelle est le deuxième routeur du plus court chemin menant à la destination&nbsp;:

    ```python linenums="1"
    def table_routage(graphe, routeur):
        table = {}
        for destination in graphe:
            if destination != routeur:
                chemin = plus_court_chemin_largeur(graphe, routeur, destination)
                table[destination] = chemin[1]
        return table
    ```
    ////

</div>

### Partie C&nbsp;: Utilisation du protocole OSPF

Le réseau utilise trois types de connexion&nbsp;:

* Ethernet (E)&nbsp;: débit de 10 megabits par seconde&nbsp;;
* Fast Ethernet (FE)&nbsp;: débit de 100 megabits par seconde&nbsp;;
* Fibre (F)&nbsp;: débit de 500 megabits par seconde.

Les types de connexion sont reportés sur la figure du réseau suivante&nbsp;:

![](assets/25-NSIPE4-2.3.svg){ .center-img }
/// caption
Figure 3. Types de connexions du réseau.
///

La qualité des liaisons entre les routeurs étant de natures différentes, on décide finalement d’opter pour un routage utilisant le protocole OSPF (*Open Shortest Path First*). On rappelle que le protocole OSPF configure les routeurs en privilégiant les routes dont le coût total est minimal, où le coût des connexions est donné par la formule suivante&nbsp;:

$$\mathrm{coût} = \dfrac{10^9}{\mathrm{débit}}$$

où le débit est exprimé en bits par seconde.

<div class="sl-steps" start="10" markdown>

1. Calculer le coût correspondant à chaque type de liaison.

    //// html | div.reponse
    * Ethernet&nbsp;: $\dfrac{10^9}{10 \times 10^6} = 100$&nbsp;;
    * Fast Ethernet&nbsp;: $\dfrac{10^9}{100 \times 10^6} = 10$&nbsp;;
    * Fibre&nbsp;: $\dfrac{10^9}{500 \times 10^6} = 2$.
    ////

1. Donner la liste des routeurs par lesquels transite un message envoyé depuis le routeur R1 à destination du routeur R7 en respectant le protocole OSPF.

    //// html | div.reponse
    Les deux liaisons Ethernet (R3-R4 et R3-R6, coût 100) sont à éviter. Comparons quelques routes&nbsp;:

    * R1 → R3 → R2 → R5 → R6 → R4 → R7&nbsp;: $2 + 2 + 10 + 2 + 2 + 2 = 20$&nbsp;;
    * R1 → R3 → R2 → R5 → R6 → R7&nbsp;: $2 + 2 + 10 + 2 + 10 = 26$&nbsp;;
    * R1 → R2 → R5 → R6 → R4 → R7&nbsp;: $10 + 10 + 2 + 2 + 2 = 26$&nbsp;;
    * toute route par R3-R4 ou R3-R6 coûte plus de 100.

    Le message transite par **R1 → R3 → R2 → R5 → R6 → R4 → R7** (coût 20).
    ////

1. Recopier et compléter la table de routage du routeur R2 toujours en respectant le protocole OSPF.

    /// html | div.center-table

    | Destination | Suivant |
    |:-:|:-:|
    | R1 | |
    | R2 | |
    | R3 | |
    | R4 | |
    | R5 | |
    | R6 | |
    | R7 | |

    ///

    //// html | div.reponse
    /// html | div.center-table

    | Destination | Suivant | Coût |
    |:-:|:-:|:-:|
    | R1 | R3 | 2 + 2 = 4 |
    | R2 | – | 0 |
    | R3 | R3 | 2 |
    | R4 | R5 | 10 + 2 + 2 = 14 |
    | R5 | R5 | 10 |
    | R6 | R5 | 10 + 2 = 12 |
    | R7 | R5 | 10 + 2 + 2 + 2 = 16 |

    ///

    Pour R1, passer par R3 (coût 4) est moins coûteux que la liaison directe Fast Ethernet (coût 10).
    ////

</div>


## Exercice 3 – Tri dictatorial

*Cet exercice porte sur l’algorithmique des tableaux, la gestion de bugs, les listes, les piles et la programmation orientée objet.*

Le but de cet exercice est d’implémenter un algorithme de pseudo-tri, appelé le tri dictatorial.

L’exercice est constitué de trois parties indépendantes.

Pour chaque question, on peut considérer acquis les résultats et les fonctions demandés dans les questions précédentes, même sans les avoir traitées.

Le pseudo-tri dictatorial d’une série d’entiers suit le principe suivant&nbsp;:

* s’il n’y a aucun ou un seul élément, la série est considérée comme triée et n’est donc pas modifiée&nbsp;;
* sinon&nbsp;:
    * on conserve le premier élément de la série&nbsp;;
    * pour chaque élément de la série à partir du deuxième&nbsp;:
        * si l’élément est plus petit que le dernier élément conservé alors on l’élimine&nbsp;;
        * sinon on le conserve.

Par exemple, si on considère la série 2, 3, 1, 8&nbsp;:

* on conserve le 2 qui est le premier élément&nbsp;;
* le 3 n’est pas plus petit que le dernier conservé (qui est 2) donc on le conserve&nbsp;;
* le 1 est plus petit que le dernier conservé (qui est 3) donc on l’élimine&nbsp;;
* le 8 n’est pas plus petit que le dernier conservé (qui est toujours 3) donc on le conserve.

La série triée obtenue après cet algorithme est donc 2, 3, 8.

### Partie A

Dans cette partie, on implémente le tri dictatorial en utilisant le type `list` de Python pour représenter une série d’entiers.

On souhaite coder une fonction `tri_dictatorial` qui&nbsp;:

* prend en paramètre une liste d’entiers `serie` de type `list`&nbsp;;
* renvoie une nouvelle liste d’entiers obtenue en suivant l’algorithme présenté en introduction, c’est-à-dire une liste triée, éventuellement vide, ne contenant que les éléments de `serie` à conserver&nbsp;;
* ne modifie pas `serie`.

Par exemple, si `#!py s = [5, 2, 6, 8, 3, 7]`, l’appel `tri_dictatorial(s)` devrait renvoyer la liste `[5, 6, 8]` sans modifier `s`. On remarque que la liste obtenue est en effet triée.

<div class="sl-steps" markdown>

1. Donner le résultat que doit renvoyer l’appel&nbsp;: `#!py tri_dictatorial([31, 45, 41, 28, 37, 108, 127, 2, 124, 421])`.

    //// html | div.reponse
    31 et 45 sont conservés&nbsp;; 41, 28 et 37 sont plus petits que 45 et éliminés&nbsp;; 108 et 127 sont conservés&nbsp;; 2 et 124 sont plus petits que 127 et éliminés&nbsp;; 421 est conservé&nbsp;:

    `[31, 45, 108, 127, 421]`
    ////

1. Expliquer pourquoi le tri dictatorial n’est pas un algorithme de tri.

    //// html | div.reponse
    Un algorithme de tri doit renvoyer **tous** les éléments de la série, rangés dans l’ordre (une permutation triée). Le tri dictatorial élimine des éléments&nbsp;: la liste obtenue est triée, mais elle ne contient en général pas les mêmes éléments que la série de départ.
    ////

</div>

Edgar a écrit le programme suivant, qui prétend implémenter le tri dictatorial&nbsp;:

```python linenums="1"
def tri_dictatorial(serie):
    serie_triee = [serie[0]]
    for i in range(1, len(serie)):
        if serie[i] >= serie[i - 1]:
            serie_triee.append(serie[i])
    return serie_triee
```

Edgar souhaite tester si sa fonction fait bien ce qu’elle est censée faire.

<div class="sl-steps" start="3" markdown>

1. Edgar réalise l’appel `#!py tri_dictatorial([8, 2, 9, 6, 12])`. Expliquer pas à pas comment la liste `serie_triee` se construit après cet appel.

    //// html | div.reponse
    * Initialisation&nbsp;: `serie_triee = [8]`.
    * `i = 1`&nbsp;: `2 >= 8`&nbsp;? Non, rien n’est ajouté.
    * `i = 2`&nbsp;: `9 >= 2`&nbsp;? Oui&nbsp;: `serie_triee = [8, 9]`.
    * `i = 3`&nbsp;: `6 >= 9`&nbsp;? Non.
    * `i = 4`&nbsp;: `12 >= 6`&nbsp;? Oui&nbsp;: `serie_triee = [8, 9, 12]`.

    La fonction renvoie `[8, 9, 12]`, qui est bien le résultat attendu… mais par chance (voir question 6).
    ////

1. Edgar réalise maintenant l’appel `tri_dictatorial([])` et obtient l’erreur suivante&nbsp;:

    ```text
    Traceback (most recent call last):
      File "tri_edgar.py", line 8, in <module>
        tri_dictatorial([])
      File "tri_edgar.py", line 2, in tri_dictatorial
        result = [serie[0]]
    IndexError: list index out of range
    ```

    Expliquer précisément l’erreur obtenue et proposer une modification du code d’Edgar afin que cet appel soit conforme à l’algorithme du tri dictatorial décrit en introduction.

    //// html | div.reponse
    À la ligne 2, on accède à `serie[0]`, le premier élément de la liste. Or la liste est vide&nbsp;: l’indice 0 n’existe pas, d’où l’erreur `IndexError: list index out of range` (indice hors des bornes de la liste).

    D’après l’algorithme, une série vide est déjà triée&nbsp;: on renvoie une liste vide.

    ```python linenums="1"
    def tri_dictatorial(serie):
        if len(serie) == 0:
            return []
        serie_triee = [serie[0]]
        ...
    ```
    ////

</div>

Dijkstra lors de la réception de son prix Turing en 1972, a notamment déclaré&nbsp;:

> «&nbsp;Program testing can be a very effective way to show the presence of bugs, but it is hopelessly inadequate for showing their absence.&nbsp;»

ce que l’on peut traduire par&nbsp;:

> «&nbsp;Tester les programmes peut être un moyen très efficace d’y trouver des bugs, mais c’est un moyen désespérément inadéquat pour prouver leur absence.&nbsp;»

<div class="sl-steps" start="5" markdown>

1. Expliquer pourquoi des tests ne peuvent pas prouver de façon certaine l’absence de bugs d’un programme en général.

    //// html | div.reponse
    Un test ne vérifie le comportement du programme que sur une entrée particulière. Le nombre d’entrées possibles est en général infini (ou gigantesque)&nbsp;: on ne peut en tester qu’une petite partie. Un bug peut donc se cacher dans un cas non testé, comme le montre la question 3 où le test passe alors que la fonction est fausse. Seule une preuve (de correction) permet de garantir l’absence de bugs.
    ////

</div>

Edgar décide de procéder à un test supplémentaire et réalise l’appel `#!py tri_dictatorial([8, 2, 3, 5, 12])`. La fonction renvoie alors `[8, 3, 5, 12]` qui n’est pas une liste triée.

<div class="sl-steps" start="6" markdown>

1. Expliquer la cause du problème et proposer une modification du code d’Edgar afin de la corriger.

    //// html | div.reponse
    Edgar compare chaque élément à l’élément **précédent de la série** (`serie[i - 1]`) au lieu de le comparer au **dernier élément conservé**. Ici, 3 est comparé à 2 (éliminé) au lieu de 8, et il est conservé à tort.

    Le dernier élément conservé est le dernier élément de `serie_triee`&nbsp;:

    ```python linenums="1" hl_lines="5"
    def tri_dictatorial(serie):
        if len(serie) == 0:
            return []
        serie_triee = [serie[0]]
        for i in range(1, len(serie)):
            if serie[i] >= serie_triee[-1]:
                serie_triee.append(serie[i])
        return serie_triee
    ```
    ////

</div>

### Partie B

Dans cette partie, on implémente le tri dictatorial sur des listes chaînées. Cette fois-ci on va modifier la liste chaînée initiale au lieu de construire une nouvelle liste.

On dispose d’une classe `Maillon`&nbsp;:

```python linenums="1"
class Maillon:
    def __init__(self, val, suiv):
        self.valeur = val
        self.suivant = suiv
```

L’attribut `suivant` doit correspondre à un `Maillon` (le suivant de `self`), ou à `None` si `self` est le dernier.

On dispose également d’une classe `Liste` qui implémente une liste chaînée avec pour unique attribut `tete` qui est le maillon de tête de la liste chaînée, une instance de `Maillon`&nbsp;:

```python
class Liste:
    def __init__(self, tete):
        self.tete = tete
```

On peut représenter graphiquement une liste chaînée de la manière suivante, avec la barre à hachure symbolisant la valeur `None`&nbsp;:

![](assets/25-NSIPE4-3.1.svg){ .center-img }
/// caption
Figure 1. Liste chaînée constituée de trois maillons m1, m0 et m8.
///

<div class="sl-steps" start="7" markdown>

1. Donner des instructions permettant de construire les trois maillons `m1`, `m0` et `m8` et la liste chaînée représentés ci-dessus. On nommera la liste chaînée `ma_liste`.

    //// html | div.reponse
    On construit les maillons en partant de la fin, puisque chacun a besoin de son suivant&nbsp;:

    ```python
    m8 = Maillon(8, None)
    m0 = Maillon(0, m8)
    m1 = Maillon(1, m0)
    ma_liste = Liste(m1)
    ```
    ////

1. Indiquer ce que renvoie chacune des instructions ci-dessous&nbsp;:

    ```python
    m1.valeur == 1
    m1.suivant.valeur == 8
    m1.suivant.suivant == None
    m1.suivant.suivant.suivant == None
    ```

    //// html | div.reponse
    * `m1.valeur == 1`&nbsp;: `True`&nbsp;;
    * `m1.suivant.valeur == 8`&nbsp;: `False` (le suivant de `m1` est `m0`, de valeur 0)&nbsp;;
    * `m1.suivant.suivant == None`&nbsp;: `False` (c’est `m8`)&nbsp;;
    * `m1.suivant.suivant.suivant == None`&nbsp;: `True` (`m8` est le dernier maillon).
    ////

1. Donner une instruction permettant de transformer `ma_liste` en la liste chaînée représentée ci-dessous&nbsp;:

    ![](assets/25-NSIPE4-3.2.svg){ .center-img }

    //// html | div.reponse
    Il suffit que le suivant de `m1` soit `m8`&nbsp;:

    ```python
    ma_liste.tete.suivant = m8
    ```

    (ou `m1.suivant = m8`). Le maillon `m0` n’est plus accessible depuis la tête de la liste.
    ////

</div>

On souhaite à présent une fonction `tri_dictatorial_chaine` qui prend en paramètre une instance de liste chaînée `chaine` et qui modifie cette liste chaînée en suivant l’algorithme du pseudo-tri dictatorial. La fonction ne renvoie rien.

<div class="sl-steps" start="10" markdown>

1. Recopier et compléter la fonction `tri_dictatorial_chaine` ci-dessous.

    ```python
    def tri_dictatorial_chaine(chaine):
        maillon = chaine.tete
        while maillon.suivant ... :
            if maillon.valeur ...
                maillon = ...
            else:
                maillon.suivant = ...
    ```

    //// html | div.reponse
    `maillon` désigne toujours le dernier maillon conservé&nbsp;:

    ```python
    def tri_dictatorial_chaine(chaine):
        maillon = chaine.tete
        while maillon.suivant != None :
            if maillon.valeur <= maillon.suivant.valeur :
                maillon = maillon.suivant
            else:
                maillon.suivant = maillon.suivant.suivant
    ```

    Si le maillon suivant est plus petit, on l’élimine en le «&nbsp;court-circuitant&nbsp;» (comme à la question 9), sans avancer&nbsp;; sinon on le conserve et on avance. (Pour une liste vide, dont la tête vaut `None`, il faudrait ajouter un test au début.)
    ////

</div>

### Partie C

Une pile `p`, éventuellement vide, stocke des éléments entiers qu’on souhaite trier selon le pseudo-tri dictatorial. À l’issue du tri, on veut que cette pile soit modifiée et ne contienne plus que des éléments triés.

<div class="sl-steps" start="11" markdown>

1. Rappeler le principe du fonctionnement d’une pile.

    //// html | div.reponse
    Une pile fonctionne selon le principe «&nbsp;dernier entré, premier sorti&nbsp;» (LIFO, *Last In First Out*)&nbsp;: on ne peut ajouter (empiler) ou retirer (dépiler) un élément qu’au sommet de la pile.
    ////

1. Remettre dans l’ordre les lignes ci-dessous afin d’obtenir l’algorithme attendu, en respectant une tabulation lorsque la ligne est à l’intérieur d’un bloc *si* ou *tant que*.

    * si `p` n’est pas vide&nbsp;:
        * tant que `p` n’est pas vide&nbsp;:
        * tant que `p2` n’est pas vide&nbsp;:
        * on dépile `p`, on stocke l’élément obtenu dans la variable `dernier_conservé` et on l’empile dans `p2`&nbsp;;
        * on crée une pile intermédiaire `p2` vide&nbsp;;
            * on dépile `p` et on stocke l’élément obtenu dans la variable `candidat`&nbsp;;
            * si `candidat` est supérieur ou égal à `dernier_conservé`&nbsp;:
            * on dépile `p2` et on empile l’élément obtenu dans `p`&nbsp;;
                * `dernier_conservé` prend la valeur de `candidat` et l’empile dans `p2`

    //// html | div.reponse
    ```text
    si p n'est pas vide :
        on crée une pile intermédiaire p2 vide ;
        on dépile p, on stocke l'élément obtenu dans la variable
            dernier_conservé et on l'empile dans p2 ;
        tant que p n'est pas vide :
            on dépile p et on stocke l'élément obtenu dans la variable candidat ;
            si candidat est supérieur ou égal à dernier_conservé :
                dernier_conservé prend la valeur de candidat et l'empile dans p2
        tant que p2 n'est pas vide :
            on dépile p2 et on empile l'élément obtenu dans p ;
    ```

    Les éléments conservés passent dans `p2` (dans l’ordre inverse), puis sont remis dans `p`, ce qui rétablit l’ordre de départ.
    ////

</div>

On suppose maintenant que l’on dispose d’une classe `Pile` implémentant une structure de pile. L’appel `help(Pile)` entraîne l’affichage suivant&nbsp;:

```text
Help on class Pile in module __main__:

class Pile(builtins.object)
 | Methods defined here:
 |
 | __init__(self)
 |      Initialize self. See help(type(self)) for accurate signature.
 |
 | __str__(self)
 |      Return str(self).
 |
 | depiler(self)
 |
 | empiler(self, elt)
 |
 | est_vide(self)
```

<div class="sl-steps" start="13" markdown>

1. Écrire en Python la fonction `tri_dictatorial_pile` qui prend en paramètre `p` une instance de `Pile` et modifie cette pile afin qu’elle ne conserve que des éléments triés selon le pseudo-tri dictatorial.

    //// html | div.reponse
    ```python linenums="1"
    def tri_dictatorial_pile(p):
        if not p.est_vide():
            p2 = Pile()
            dernier_conserve = p.depiler()
            p2.empiler(dernier_conserve)
            while not p.est_vide():
                candidat = p.depiler()
                if candidat >= dernier_conserve:
                    dernier_conserve = candidat
                    p2.empiler(candidat)
            while not p2.est_vide():
                p.empiler(p2.depiler())
    ```
    ////

</div>
