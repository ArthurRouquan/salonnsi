---
hide:
  - navigation
---

[:lucide-arrow-left: Retour aux sujets](../index.md#sujets-2023){ .retour }

# Sujet 2023 Asie Jour 2

/// html | div.pdf-links
[:lucide-file-down: Sujet complet](../pdfs/23-NSIJ2JA1.pdf){ download="23-NSIJ2JA1.pdf" }
[:lucide-file-down: Exercice 1](../pdfs/23-NSIJ2JA1-1.pdf){ download="23-NSIJ2JA1-1.pdf" }
[:lucide-file-down: Exercice 2](../pdfs/23-NSIJ2JA1-2.pdf){ download="23-NSIJ2JA1-2.pdf" }
[:lucide-file-down: Exercice 3](../pdfs/23-NSIJ2JA1-3.pdf){ download="23-NSIJ2JA1-3.pdf" }
///


## Exercice 1 – Routage RIP et OSPF

*Cet exercice comporte trois parties indépendantes. Il porte sur la notion de protocoles réseaux, sur l’adressage IP et les systèmes d’exploitation.*

### Partie A

Le protocole RIP (Routing Information Protocol) est un protocole de routage qui cherche à minimiser le nombre de routeurs traversés (ce qui correspond à la distance ou au nombre de sauts).

On considère un réseau informatique composé de cinq routeurs (A, B, C, D et E), chacun associé directement à un réseau du même nom obtenu avec le protocole RIP.

<div class="sl-steps" markdown>

1. On donne ci-dessous les tables de routage des routeurs A, B, C et D. Schématiser, en vous aidant de ces tables de routage, le réseau composé par les cinq routeurs.

    /// html | div.center-table
    | Destination | Passe par | Distance |
    |:--:|:--:|:--:|
    | B | B | 1 |
    | C | C | 1 |
    | D | B | 2 |
    | E | C | 2 |
    ///

    /// caption
    Routeur A
    ///

    /// html | div.center-table
    | Destination | Passe par | Distance |
    |:--:|:--:|:--:|
    | A | A | 1 |
    | C | C | 1 |
    | D | D | 1 |
    | E | C | 2 |
    ///

    /// caption
    Routeur B
    ///

    /// html | div.center-table
    | Destination | Passe par | Distance |
    |:--:|:--:|:--:|
    | A | A | 1 |
    | B | B | 1 |
    | D | B | 2 |
    | E | E | 1 |
    ///

    /// caption
    Routeur C
    ///

    /// html | div.center-table
    | Destination | Passe par | Distance |
    |:--:|:--:|:--:|
    | A | B | 2 |
    | B | B | 1 |
    | C | B | 2 |
    | E | E | 1 |
    ///

    /// caption
    Routeur D
    ///

    //// html | div.reponse
    Les destinations à distance 1 sont des voisins directs. On obtient les liaisons A–B, A–C, B–C, B–D, C–E et D–E&nbsp;:

    ![](assets/23-NSIJ2JA1-1.1C.svg){ .center-img }
    ////

2. En déduire une table de routage possible pour le routeur E.

    //// html | div.reponse
    /// html | div.center-table
    | Destination | Passe par | Distance |
    |:--:|:--:|:--:|
    | A | C | 2 |
    | B | C (ou D) | 2 |
    | C | C | 1 |
    | D | D | 1 |
    ///
    ////

3. La connexion entre le routeur A et C est coupée. Déterminer alors la nouvelle table de routage du routeur A.

    //// html | div.reponse
    A n’a plus que B comme voisin&nbsp;:

    /// html | div.center-table
    | Destination | Passe par | Distance |
    |:--:|:--:|:--:|
    | B | B | 1 |
    | C | B | 2 |
    | D | B | 2 |
    | E | B | 3 |
    ///

    (E est atteint par A → B → C → E ou A → B → D → E.)
    ////

</div>

### Partie B

Le protocole OSPF (Open Shortest Path First) est un protocole servant à déterminer le chemin le plus rapide (le coût total le plus petit) que peuvent emprunter des paquets de données dans un réseau de routeurs.

Le coût d’une liaison entre deux routeurs est donné par la formule&nbsp;:

$$\text{coût} = \frac{10^8}{d}$$

où $d$ correspond au débit exprimé en bit/s.

On considère un nouveau réseau (figure 1) composé de cinq routeurs (R1, R2, R3, R4 et R5) ci-dessous&nbsp;:

![](assets/23-NSIJ2JA1-1.2.svg){ .center-img }
/// caption
Figure 1 – Schéma du réseau
///

<div class="sl-steps" markdown>

1. Recopier et compléter le tableau ci-dessous&nbsp;:

    /// html | div.center-table
    | Type de liaison | Ethernet | Fast-Ethernet | Fibre |
    |:--|:--:|:--:|:--:|
    | **Débit** | 10^7^ | 10^8^ | 10^9^ |
    | **Coût** | … | … | 0,1 |
    ///

    //// html | div.reponse
    /// html | div.center-table
    | Type de liaison | Ethernet | Fast-Ethernet | Fibre |
    |:--|:--:|:--:|:--:|
    | **Débit** | 10^7^ | 10^8^ | 10^9^ |
    | **Coût** | 10^8^/10^7^ = **10** | 10^8^/10^8^ = **1** | 0,1 |
    ///

    ![](assets/23-NSIJ2JA1-1.2C.svg){ .center-img }
    ////

</div>

On souhaite acheminer un paquet de données depuis le routeur R1 au routeur R4.

<div class="sl-steps" start="2" markdown>

1. Donner la liste des six chemins possibles que peut emprunter ce paquet.

    //// html | div.reponse
    * R1 → R3 → R4
    * R1 → R5 → R4
    * R1 → R2 → R3 → R4
    * R1 → R3 → R5 → R4
    * R1 → R5 → R3 → R4
    * R1 → R2 → R3 → R5 → R4
    ////

2. Déterminer le coût total de chacun de ces chemins puis en déduire le chemin respectant le protocole OSPF.

    //// html | div.reponse
    /// html | div.center-table
    | Chemin | Coût total |
    |:--|:--:|
    | R1 → R3 → R4 | 1 + 10 = 11 |
    | R1 → R5 → R4 | 10 + 10 = 20 |
    | R1 → R2 → R3 → R4 | 0,1 + 0,1 + 10 = **10,2** |
    | R1 → R3 → R5 → R4 | 1 + 1 + 10 = 12 |
    | R1 → R5 → R3 → R4 | 10 + 1 + 10 = 21 |
    | R1 → R2 → R3 → R5 → R4 | 0,1 + 0,1 + 1 + 10 = 11,2 |
    ///

    Le protocole OSPF retient le chemin de coût minimal&nbsp;: **R1 → R2 → R3 → R4** (coût 10,2).
    ////

</div>

### Partie C

!!! note "Quelques rappels"
    Les adresses IP seront conformes à la norme IPv4, à savoir composées de 4 octets. Elles prendront la forme X1.X2.X3.X4, où X1, X2, X3 et X4 sont les valeurs des 4 octets convertis en notation décimale.

    La notation CIDR X1.X2.X3.X4/n signifie que les n premiers bits de poids forts de l’adresse IP représentent la partie « réseau », les bits suivants la partie « hôte » (machine).

    Toutes les adresses des hôtes connectés à un réseau local ont la même partie réseau et peuvent donc communiquer directement.

Au sein d’un réseau, une des interfaces d’un routeur R1 est reliée à un switch lui-même relié à plusieurs machines selon le schéma ci-dessous. L’adresse IPv4 du PC1 est 172.20.14.26/16.

![](assets/23-NSIJ2JA1-1.3.svg){ .center-img }

<div class="sl-steps" markdown>

1. Donner l’adresse de ce réseau.

    //// html | div.reponse
    Avec /16, les deux premiers octets forment la partie réseau&nbsp;; on met les deux derniers à 0&nbsp;: l’adresse du réseau est **172.20.0.0**.
    ////

2. En déduire le nombre de machines pouvant être connectées à ce réseau.

    //// html | div.reponse
    La partie hôte occupe 32 − 16 = 16 bits, soit 2^16^ = 65&nbsp;536 adresses. On retire l’adresse du réseau (172.20.0.0) et l’adresse de diffusion (172.20.255.255)&nbsp;: **65&nbsp;534** machines (interface du routeur comprise).
    ////

3. L’interface du routeur a pour adresse IPv4 172.20.14.254/16. Donner une adresse IPv4 possible pour la machine PC3 appartenant à ce réseau.

    //// html | div.reponse
    Toute adresse de la forme 172.20.x.y libre, différente de l’adresse du réseau et de diffusion, de 172.20.14.26 et de 172.20.14.254&nbsp;: par exemple **172.20.14.27/16**.
    ////

4. L’une de ces machines a pour adresse IPv4 172.20.14.16. Déterminer l’écriture binaire de l’adresse de cette machine.

    //// html | div.reponse
    * 172 = 128 + 32 + 8 + 4 = `10101100`
    * 20 = 16 + 4 = `00010100`
    * 14 = 8 + 4 + 2 = `00001110`
    * 16 = `00010000`

    D’où `10101100.00010100.00001110.00010000`.
    ////

5. L’utilisateur du PC2 souhaiterait connaître l’adresse IPv4 de sa machine. Donner la commande du terminal du système d’exploitation du PC2 permettant de l’obtenir.

    //// html | div.reponse
    Sous Linux&nbsp;: `ip addr` (ou `ifconfig`)&nbsp;; sous Windows&nbsp;: `ipconfig`.
    ////

</div>


## Exercice 2 – Résultats du baccalauréat

*Cet exercice porte sur les bases de données relationnelles et le langage SQL.*

Dans cet exercice, on pourra utiliser les mots clés suivants du langage SQL&nbsp;: `SELECT`, `FROM`, `WHERE`, `JOIN…ON`, `INSERT INTO…VALUES…`, `UPDATE…SET`, `ORDER BY`.

La clause `ORDER BY` suivie d’un attribut permet de trier les résultats par ordre croissant des valeurs de l’attribut.

On veut gérer les résultats d’un groupe d’élèves au baccalauréat à l’aide d’une base de données relationnelle en langage SQL. Pour cela, on a créé deux relations&nbsp;: une contenant les renseignements concernant les élèves et l’autre des indications sur les établissements.

Les figures 1 et 2 donnent les commandes ayant été exécutées pour créer ces deux relations&nbsp;: `candidats` et `etablissements`.

```sql linenums="1"
CREATE TABLE "candidats" (
    "identifiant"   INTEGER NOT NULL,
    "prenom"   TEXT NOT NULL,
    "nom"   TEXT NOT NULL,
    "email" TEXT,
    "telephone" TEXT,
    "moyenne"   REAL,
    "id_etab"   INTEGER NOT NULL,
    FOREIGN KEY("id_etab") REFERENCES "etablissements"("id_etab"),
    PRIMARY KEY("identifiant" AUTOINCREMENT)
);
```

/// caption
Figure 1 – Création de la relation `candidats`
///

```sql linenums="1"
CREATE TABLE "etablissements" (
    "id_etab"   INTEGER NOT NULL,
    "etablissement" TEXT,
    "adresse"   TEXT,
    "mail"  TEXT,
    "proviseur" TEXT,
    PRIMARY KEY("id_etab" AUTOINCREMENT)
);
```

/// caption
Figure 2 – Création de la relation `etablissements`
///

Les figures 3 et 4 ci-dessous donnent les contenus de ces relations.

<div class="center-table" markdown>

| identifiant | prenom | nom | email | telephone | moyenne | id_etab |
|:--:|:--:|:--:|:--:|:--:|:--:|:--:|
| 1 | Kevin | APPA | kevin.appa@gmail.com | 0102030405 | 12.2 | 1 |
| 2 | Paul | TARDI | paul.tardi@gmail.com | 1539457825 | 11.5 | 3 |
| 3 | Pierre | PASTA | pierre.pasta@gmail.com | 1535687725 | 11.5 | 3 |
| 4 | Claire | TOU | claire.tou@gmail.com | 1535712825 | 9.5 | 1 |
| 5 | Lydie | HECTOR | lydie.hector@gmail.com | 9895712825 | 18.5 | 2 |
| 6 | Mathis | PARIS | mathis.paris@gmail.com | 9895719999 | 19.5 | 1 |
| 7 | Roman | LAMI | roman.lami@gmail.com | 9894758999 | 19.5 | 2 |

</div>

/// caption
Figure 3 – Contenu de la relation `candidats`
///

<div class="center-table" markdown>

| id_etab | etablissement | adresse | mail | proviseur |
|:--:|:--:|:--:|:--:|:--:|
| 1 | Vinci | 2 rue de la gare treloupen | vinci@rectorat.com | Gerard LECHEF |
| 2 | Acamus | 3 rue du bord de l’eau saturne 8066 | acamus@rectorat.com | Camille PREMIERE |
| 3 | Gbrassens | avenue de Paris 60555 Beaupre | gbrassens@rectorat.com | Philippe STAR |

</div>

/// caption
Figure 4 – Contenu de la relation `etablissements`
///

<div class="sl-steps" markdown>

1. **a.** Représenter par un schéma relationnel les relations `candidats` et `etablissements` en précisant les types pour les attributs.

    //// html | div.reponse
    * `candidats` (<u>`identifiant`</u>&nbsp;: `INTEGER`, `prenom`&nbsp;: `TEXT`, `nom`&nbsp;: `TEXT`, `email`&nbsp;: `TEXT`, `telephone`&nbsp;: `TEXT`, `moyenne`&nbsp;: `REAL`, `#id_etab`&nbsp;: `INTEGER`)
    * `etablissements` (<u>`id_etab`</u>&nbsp;: `INTEGER`, `etablissement`&nbsp;: `TEXT`, `adresse`&nbsp;: `TEXT`, `mail`&nbsp;: `TEXT`, `proviseur`&nbsp;: `TEXT`)
    ////

    **b.** Indiquer, en justifiant, quelle est la clé étrangère de la relation `candidats`.

    //// html | div.reponse
    C’est `id_etab`&nbsp;: la ligne 9 de la figure 1 (`FOREIGN KEY("id_etab") REFERENCES "etablissements"("id_etab")`) indique que cet attribut fait référence à la clé primaire `id_etab` de la relation `etablissements`.
    ////

    **c.** Écrire une requête permettant d’ajouter le candidat présentant les renseignements suivants&nbsp;:

    * identifiant&nbsp;: 8
    * email&nbsp;: jacques.haddy@gmail.com
    * moyenne&nbsp;: 9.75
    * nom&nbsp;: HADDY
    * prenom&nbsp;: Jacques
    * telephone&nbsp;: 98 76 54 32 10
    * etablissement&nbsp;: Acamus

    //// html | div.reponse
    L’établissement Acamus a pour `id_etab` 2.

    ```sql
    INSERT INTO candidats
    VALUES (8, 'Jacques', 'HADDY', 'jacques.haddy@gmail.com', '9876543210', 9.75, 2);
    ```
    ////

2. **a.** Écrire ce qu’affiche la requête suivante appliquée aux relations précédentes&nbsp;:

    ```sql
    SELECT prenom, nom
    FROM candidats WHERE moyenne > 12.5 ;
    ```

    //// html | div.reponse
    /// html | div.center-table
    | prenom | nom |
    |:--:|:--:|
    | Lydie | HECTOR |
    | Mathis | PARIS |
    | Roman | LAMI |
    ///
    ////

    **b.** Écrire une requête permettant d’afficher les noms, prénoms et moyennes des candidats venant de l’établissement dont l’`id_etab` vaut 1.

    //// html | div.reponse
    ```sql
    SELECT nom, prenom, moyenne
    FROM candidats WHERE id_etab = 1;
    ```
    ////

    **c.** Écrire ce qu’affiche la requête suivante&nbsp;:

    ```sql
    SELECT nom, moyenne
    FROM candidats WHERE moyenne < 16 ORDER BY nom ;
    ```

    //// html | div.reponse
    /// html | div.center-table
    | nom | moyenne |
    |:--:|:--:|
    | APPA | 12.2 |
    | PASTA | 11.5 |
    | TARDI | 11.5 |
    | TOU | 9.5 |
    ///
    ////

3. Écrire une requête donnant les noms des établissements et de leurs proviseurs classés par ordre croissant des notes.

    //// html | div.reponse
    Il faut une jointure pour accéder aux moyennes des candidats&nbsp;:

    ```sql
    SELECT etablissements.etablissement, etablissements.proviseur
    FROM etablissements
    JOIN candidats ON candidats.id_etab = etablissements.id_etab
    ORDER BY candidats.moyenne;
    ```

    Chaque établissement apparaît une fois par candidat&nbsp;; on peut ajouter `candidats.moyenne` dans le `SELECT` pour afficher les notes correspondantes.
    ////

</div>


## Exercice 3 – Plateau à cases et sauts

*Cet exercice porte sur les algorithmes.*

On considère le jeu suivant&nbsp;:

![](assets/23-NSIJ2JA1-3.1.svg){ .center-img }

Le joueur commence sur la première case du plateau. À chaque tour, il peut soit aller sur la case juste à droite, soit la sauter. À chaque fois qu’il passe sur une case, il gagne le nombre de points affichés sur celle-ci. L’objectif est d’atteindre la case arrivée en maximisant le nombre de points. Par exemple, pour le jeu précédent, le maximum possible est 4 en prenant le chemin grisé&nbsp;:

![](assets/23-NSIJ2JA1-3.2.svg){ .center-img }

Dans cet exercice, un plateau est modélisé par une liste de longueur et de valeurs variables.

Par exemple, la liste du plateau précédent est&nbsp;: `[4, -3, -1, 3, -2, -3]`.

<div class="sl-steps" markdown>

1. **a.** Donner sans le justifier le plus haut score possible, si le plateau est défini par la liste `[-2, 4, -1, -2, 1, 4]`.

    //// html | div.reponse
    **8**, par exemple en sautant −2 puis en passant par 4, −1, 1 et 4 (4 − 1 + 1 + 4 = 8).
    ////

    **b.** Si le plateau ne contient que des valeurs positives, quelle est la meilleure stratégie&nbsp;?

    //// html | div.reponse
    Passer par toutes les cases, sans jamais sauter&nbsp;: chaque case rapporte des points.
    ////

2. **a.** Écrire une fonction `parcours1(e)` qui prend en paramètre une liste `e` représentant le plateau et renvoie le score réalisé si le joueur choisit comme stratégie de passer par toutes les cases.

    //// html | div.reponse
    ```python
    def parcours1(e):
        s = 0
        for v in e:
            s = s + v
        return s
    ```
    ////

    Pour la question suivante, on suppose que le nombre de cases est impair.

    **b.** Écrire une fonction `parcours2(e)` qui prend en paramètre une liste `e` représentant le plateau et renvoie le score réalisé si le joueur choisit comme stratégie de ne faire que des sauts.

    //// html | div.reponse
    En ne faisant que des sauts depuis le départ, le joueur passe par les cases d’indices 1, 3, 5, … puis, le nombre de cases étant impair, le dernier saut l’amène sur l’arrivée.

    ```python
    def parcours2(e):
        s = 0
        for i in range(1, len(e), 2):
            s = s + e[i]
        return s
    ```
    ////

3. On modélise les choix du joueur par une chaîne de caractères qui contient les caractères `"D"` (le joueur se déplace sur la case juste à droite) ou `"XS"` (le joueur saute une case toujours sur la droite).

    Écrire une fonction `score(plateau, deplacements)` qui reçoit en paramètre un plateau sous forme de liste et un choix de déplacements donné sous forme d’une chaîne de caractères et retourne le score réalisé par ce choix. Dès que l’arrivée est atteinte, le score est renvoyé. On considère que la chaîne de caractères permet d’atteindre la case arrivée.

    Par exemple&nbsp;: `score([4, -3, -1, 3, -2, -3], "DDXSDDD")` renvoie `-1`, résultat du calcul 4 − 3 + 3 − 2 − 3 = −1.

    //// html | div.reponse
    On repère la position du joueur&nbsp;: −1 pour le départ, `len(plateau)` pour l’arrivée. Un `"D"` avance d’une case et occupe un caractère&nbsp;; un `"XS"` avance de deux cases et occupe deux caractères.

    ```python
    def score(plateau, deplacements):
        pos = -1
        s = 0
        i = 0
        while i < len(deplacements):
            if deplacements[i] == "D":
                pos = pos + 1
                i = i + 1
            else:
                pos = pos + 2
                i = i + 2
            if pos >= len(plateau):
                return s
            s = s + plateau[pos]
        return s
    ```
    ////

</div>

On suppose que la fonction `genere(n)` reçoit en paramètre un entier naturel `n` non nul et renvoie une chaîne de caractères de longueur `n` ne contenant que les caractères `"D"` et `"XS"` de manière aléatoire et permettant d’atteindre la case arrivée. Par exemple `genere(8)` peut renvoyer `"DXSXSDXS"`.

<div class="sl-steps" start="4" markdown>

1. On souhaite écrire une fonction `meilleur(plateau)` qui génère 1000 déplacements dont la longueur est le nombre de cases du plateau pour s’assurer d’arriver au bout et qui renvoie le meilleur score sur ces 1000 déplacements. Recopier puis compléter la fonction ci-dessous&nbsp;:

    ```python linenums="1"
    def meilleur(plateau) :
        score_max = parcours1(plateau)
        for i in range(.....) :
            d = genere(.....)
            s = score(plateau, d)
            if ..... :
                score_max = s
        return score_max
    ```

    //// html | div.reponse
    Chaque caractère d’une chaîne correspond à un déplacement d’une case (`"D"` avance d’une case, `"XS"` de deux). Pour aller du départ à l’arrivée d’un plateau de `len(plateau)` valeurs, il faut avancer de `len(plateau) + 1` cases (c’est le nombre de cases du plateau en comptant l’arrivée, `"DDXSDDD"` a bien 7 caractères pour 6 valeurs).

    ```python linenums="1"
    def meilleur(plateau) :
        score_max = parcours1(plateau)
        for i in range(1000) :
            d = genere(len(plateau) + 1)
            s = score(plateau, d)
            if s > score_max :
                score_max = s
        return score_max
    ```
    ////

2. Écrire la fonction `genere(n)` de la question 3. On pourra à cet effet utiliser la fonction `randint` du module `random` qui reçoit deux entiers `a` et `b` et renvoie un entier de l’intervalle `[a, b]` avec `a` et `b` inclus.

    //// html | div.reponse
    On ajoute aléatoirement `"D"` ou `"XS"` tant que la longueur `n` n’est pas atteinte&nbsp;; s’il ne reste qu’un caractère à placer, on est obligé de mettre `"D"`.

    ```python
    from random import randint

    def genere(n):
        res = ""
        while len(res) < n:
            if len(res) == n - 1 or randint(0, 1) == 0:
                res = res + "D"
            else:
                res = res + "XS"
        return res
    ```
    ////

</div>
