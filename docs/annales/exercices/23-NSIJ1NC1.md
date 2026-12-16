---
hide:
  - navigation
---

[:lucide-arrow-left: Retour aux sujets](../index.md#sujets-2023){ .retour }

# Sujet 2023 Nouvelle-Calédonie Jour 1

/// html | div.pdf-links
[:lucide-file-down: Sujet complet](../pdfs/23-NSIJ1NC1.pdf){ download="23-NSIJ1NC1.pdf" }
[:lucide-file-down: Exercice 1](../pdfs/23-NSIJ1NC1-1.pdf){ download="23-NSIJ1NC1-1.pdf" }
[:lucide-file-down: Exercice 2](../pdfs/23-NSIJ1NC1-2.pdf){ download="23-NSIJ1NC1-2.pdf" }
[:lucide-file-down: Exercice 3](../pdfs/23-NSIJ1NC1-3.pdf){ download="23-NSIJ1NC1-3.pdf" }
///


## Exercice 1 – Radio locale

*Dans cet exercice, on utilise le langage SQL (Structured Query Language).*

Une radio locale cherche à organiser les informations concernant la musique qu’elle diffuse à l’antenne. Elle fait appel à une société lui proposant un site web utilisant un système de gestion de base de données.

<div class="sl-steps" markdown>

1. Jusque-là, les informations étaient stockées sur une feuille tableur à laquelle chacun des programmateurs musicaux de la radio avait accès sur le réseau local de la station.

    /// html | div.center-table
    | | Titre | Nom de l’album | Format | Genre | Artiste | Compositeurs | Durée en ms |
    |:--:|:--|:--|:--|:--|:--|:--|:--:|
    | 2 | Paranoid | Tribute | MPEG audio file | Metal | Ozzy Osbourne | A. F. Iommi, W. Ward, T. Butler, J. Osbourne | 176352 |
    | 5 | New Rhumba | Miles Ahead | MPEG audio file | Jazz | Miles Davis | A. Jamal | 276871 |
    | 6 | Astronomy | Garage Inc. (Disc 1) | MPEG audio file | Metal | Metallica | A.Bouchard/J.Bouchard/S.Pearlman | 397531 |
    | 7 | Hard To Handle | Live [Disc 2] | MPEG audio file | Blues | The Black Crowes | A.Isbell/A.Jones/O.Redding | 206994 |
    | 8 | Fanfare for the Commo… | A Copland Celebration… | Protected AAC audi… | Classical | Aaron Copland & Lond… | Aaron Copland | 198064 |
    | 9 | OAM's Blues | Worlds | AAC audio file | Jazz | Aaron Goldberg | Aaron Goldberg | 266936 |
    | 13 | Let There Be Rock | Let There Be Rock | MPEG audio file | Rock | AC/DC | AC/DC | 366654 |
    | 18 | Shock Me | Greatest Kiss | MPEG audio file | Rock | Kiss | Ace Frehley | 227291 |
    | 19 | Cold Gin | Greatest Kiss | MPEG audio file | Rock | Kiss | Ace Frehley | 262243 |
    | 23 | Yahweh | How To Dismantle An… | MPEG audio file | Rock | U2 | Adam Clayton, Bono, Larry Mullen & The Edge | 262034 |
    | 24 | Vertigo | How To Dismantle An… | MPEG audio file | Rock | U2 | Adam Clayton, Bono, Larry Mullen & The Edge | 194612 |
    | 46 | Machine Men | Chemical Wedding | MPEG audio file | Metal | Bruce Dickinson | Adrian Smith | 341655 |
    | 51 | 2 Minutes To Midnight | Rock In Rio [CD1] | MPEG audio file | Metal | Iron Maiden | Adrian Smith/Bruce Dickinson | 386821 |
    | 58 | The Evil That Men Do | Rock In Rio [CD2] | MPEG audio file | Metal | Iron Maiden | Adrian Smith/Bruce Dickinson/Steve Harris | 280737 |
    | 66 | Gangland | The Number of The Be… | MPEG audio file | Metal | Iron Maiden | Adrian Smith/Clive Burr/Steve Harris | 228440 |
    | 73 | The Evil That Men Do | Seventh Son of a Seve… | MPEG audio file | Metal | Iron Maiden | Adrian Smith; Bruce Dickinson; Steve Harris | 273998 |
    | 76 | Too Many Tears | Into The Light | MPEG audio file | Rock | David Coverdale | Adrian Vanderberg/David Coverdale | 359497 |
    ///

    /// caption
    Extrait de la feuille tableur utilisée par la radio
    ///

    Citer le nom d’un système de gestion de base de données.

    //// html | div.reponse
    Par exemple MySQL, PostgreSQL, SQLite, MariaDB ou Oracle Database.
    ////

2. La société propose alors à la radio locale d’utiliser le schéma relationnel suivant pour créer la base de données.

    * **Artiste** (<u>`artisteId`</u>, `artiste`)
    * **Format** (<u>`formatId`</u>, `format`)
    * **Genre** (<u>`genreId`</u>, `genre`)
    * **Album** (<u>`albumId`</u>, `titrealbum`, `#artisteId`)
    * **Titre** (<u>`titreId`</u>, `titre`, `#albumId`, `#formatId`, `#genreId`, `compositeurs`, `duree`)

    Les clés primaires sont soulignées et les clés étrangères sont précédées du caractère #.

    **a.** Indiquer un attribut de la table `Album`.

    //// html | div.reponse
    Par exemple `titrealbum` (les autres attributs sont `albumId` et `artisteId`).
    ////

    **b.** Expliquer en quoi la présence d’une clé primaire est indispensable dans une relation.

    //// html | div.reponse
    La clé primaire identifie chaque enregistrement de manière unique&nbsp;: elle interdit les doublons et permet de désigner sans ambiguïté un enregistrement, notamment depuis une autre table par une clé étrangère.
    ////

    **c.** Expliquer le rôle de la clé étrangère `albumId` dans la table `Titre`.

    //// html | div.reponse
    Elle relie chaque titre à l’album dont il fait partie en faisant référence à la clé primaire `albumId` de la table `Album`. Elle garantit qu’un titre ne peut faire référence qu’à un album existant (intégrité référentielle) et permet les jointures entre les deux tables.
    ////

    **d.** À partir de l’extrait de la feuille tableur de la question 1 et des extraits de tables ci-dessous, indiquer sans justification sur le document réponse, les valeurs des attributs permettant de compléter l’extrait de la table `Titre` proposé.

    /// html | div.center-table
    | formatId | format |
    |:--:|:--:|
    | 1 | 'MPEG audio file' |
    ///

    /// caption
    Extrait table `Format`
    ///

    /// html | div.center-table
    | genreId | genre |
    |:--:|:--:|
    | 2 | 'Metal' |
    ///

    /// caption
    Extrait table `Genre`
    ///

    /// html | div.center-table
    | albumId | titrealbum | #artisteId |
    |:--:|:--:|:--:|
    | 127 | 'Tribute' | 56 |
    ///

    /// caption
    Extrait table `Album`
    ///

    /// html | div.center-table
    | artisteId | artiste |
    |:--:|:--:|
    | 56 | 'Ozzy Osbourne' |
    ///

    /// caption
    Extrait table `Artiste`
    ///

    Document réponse&nbsp;:

    /// html | div.center-table
    | titreId | titre | #albumId | #formatId | #genreId | compositeurs | duree |
    |:--:|:--:|:--:|:--:|:--:|:--:|:--:|
    | 2 | 'Paranoïd' | | | | | |
    ///

    //// html | div.reponse
    /// html | div.center-table
    | titreId | titre | #albumId | #formatId | #genreId | compositeurs | duree |
    |:--:|:--:|:--:|:--:|:--:|:--:|:--:|
    | 2 | 'Paranoïd' | 127 | 1 | 2 | 'A. F. Iommi, W. Ward, T. Butler, J. Osbourne' | 176352 |
    ///
    ////

3. Les Black Eyed Peas ont sorti un nouvel album ‘Translation’ en 2020. Un des programmateurs musicaux de la radio voudrait saisir ce nouvel album dans la base de données.

    Un programmateur exécute la requête&nbsp;: `SELECT * FROM Artiste ;`

    **a.** Le nombre de résultats apparaît trop important pour être lisible. Modifier cette requête pour n’afficher que le groupe Black Eyed Peas.

    //// html | div.reponse
    ```sql
    SELECT * FROM Artiste WHERE artiste = 'Black Eyed Peas';
    ```
    ////

    **b.** Le groupe est bien enregistré dans la base de données. Écrire une requête permettant d’afficher tous les albums du groupe Black Eyed Peas déjà présents dans la base de données.

    La requête doit permettre d’obtenir un résultat semblable au tableau ci-dessous.

    /// html | div.center-table
    | albumId | titrealbum | artisteId | Artiste |
    |:--:|:--:|:--:|:--:|
    | 348 | Elephunk | 169 | Black Eyed Peas |
    | 349 | Monkey Business | 169 | Black Eyed Peas |
    ///

    //// html | div.reponse
    ```sql
    SELECT Album.albumId, Album.titrealbum, Album.artisteId, Artiste.artiste
    FROM Album
    JOIN Artiste ON Album.artisteId = Artiste.artisteId
    WHERE Artiste.artiste = 'Black Eyed Peas';
    ```
    ////

    **c.** Écrire une requête pour ajouter le nouvel album ‘Translation’ qui aura 2500 pour `albumId`.

    //// html | div.reponse
    Le groupe a pour `artisteId` 169&nbsp;:

    ```sql
    INSERT INTO Album VALUES (2500, 'Translation', 169);
    ```
    ////

4. Un programmateur de la radio cherche à obtenir tous les titres auxquels a collaboré Adrian Smith.

    **a.** En se référant à l’extrait de la feuille tableur de la question 1, indiquer le nom d’un titre d’Adrian Smith qui n’apparaît pas dans le résultat de la requête suivante&nbsp;:

    ```sql
    SELECT titre FROM Titre WHERE compositeurs = 'Adrian Smith' ;
    ```

    //// html | div.reponse
    Par exemple « 2 Minutes To Midnight » (compositeurs&nbsp;: « Adrian Smith/Bruce Dickinson »)&nbsp;; ou « The Evil That Men Do », « Gangland ». Seul « Machine Men » apparaît dans le résultat.
    ////

    **b.** Expliquer pourquoi cette requête n’est pas suffisante pour obtenir tous les titres auxquels a collaboré Adrian Smith.

    //// html | div.reponse
    L’attribut `compositeurs` contient une chaîne regroupant parfois plusieurs noms (avec des séparateurs variés&nbsp;: `/`, `;`, `,`). Le test d’égalité ne retient que les titres dont la chaîne vaut exactement 'Adrian Smith', donc ceux qu’il a composés seul. Il faudrait stocker les compositeurs dans une table à part (une ligne par couple titre/compositeur), ou rechercher la sous-chaîne avec `LIKE '%Adrian Smith%'`.
    ////

</div>


## Exercice 2 – Bit de parité et code de Hamming

On considère une donnée binaire émise par un émetteur. La transmission d’informations peut subir différentes perturbations dues à des interférences entre signaux électromagnétiques, à des imperfections du système électronique, etc. Celles-ci sont susceptibles de provoquer des erreurs dans la transmission des données.

Il est donc nécessaire de pouvoir détecter et corriger ces erreurs de transmission.

Une des techniques utilisées est d’adjoindre au signal un bit de parité. L’émetteur calcule la valeur de la parité puis transmet cette valeur dans la trame, selon la règle suivante&nbsp;:

* le bit de parité vaut 0 si la somme des bits de données est un nombre pair&nbsp;;
* le bit de parité vaut 1 si la somme des bits de données est un nombre impair.

Pour un nombre écrit en binaire 1001001, la somme de ses bits est de 3. Sa parité est donc 1. Le signal transmis sera 10010011.

Après réception de la donnée, le récepteur calcule le bit de parité et le compare à celui de l’émetteur contenu dans la trame. Un signal dont le bit de parité est modifié a forcément subi une altération.

<div class="sl-steps" markdown>

1. **a.** Indiquer les bits de parité associés aux représentations binaires des deux entiers naturels 9 et 16 écrits en base 10.

    //// html | div.reponse
    * 9 = `1001`&nbsp;: somme des bits 2, paire, bit de parité **0**&nbsp;;
    * 16 = `10000`&nbsp;: somme des bits 1, impaire, bit de parité **1**.
    ////

    **b.** Les détections d’erreurs utilisant un unique bit de parité sont cependant perfectibles. Proposer deux exemples d’erreurs n’étant pas détectables par cette technique.

    //// html | div.reponse
    Toute erreur portant sur un nombre pair de bits conserve la parité&nbsp;:

    * deux bits inversés, par exemple `10010011` reçu `01010011` (les deux premiers bits échangés)&nbsp;;
    * deux bits de données passant de 1 à 0, par exemple `10010011` reçu `00000011` (somme passée de 3 à 1, toujours impaire).

    Plus généralement, une altération de 2, 4, 6… bits n’est pas détectée.
    ////

2. Écrire en langage Python une fonction `calcul_parite` prenant en paramètre une liste `Liste_bits` constituée d’entiers valant 0 ou 1 et retournant l’entier 1 ou 0 correspondant à son bit de parité.

    Exemple&nbsp;:

    ```pycon
    >>> Liste_bits = [0, 1, 0, 0, 1, 0, 0, 1]
    >>> calcul_parite(Liste_bits)
    1
    ```

    //// html | div.reponse
    ```python
    def calcul_parite(Liste_bits):
        somme = 0
        for b in Liste_bits:
            somme = somme + b
        return somme % 2
    ```
    ////

3. L’utilisation du codage de Hamming permet d’obtenir une technique de détection d’erreurs plus performante que celle étudiée précédemment.

    On s’intéresse au code qui consiste à joindre trois bits de parité [p1, p2, p3] à quatre bits de données [d1, d2, d3, d4]. Ce qui donne un message codé sur sept bits.

    Les trois bits de parité sont définis ainsi&nbsp;:

    * p1 est le bit de parité des trois bits de données d1, d2, d4&nbsp;;
    * p2 est le bit de parité des trois bits de données d1, d3, d4&nbsp;;
    * p3 est le bit de parité des trois bits de données d2, d3, d4.

    Le message encodé que l’on transmet s’écrit alors comme suit&nbsp;: [p1, p2, d1, p3, d2, d3, d4].

    **a.** Justifier que le codage en binaire de Hamming de la donnée binaire [1, 0, 0, 1] est [0, 0, 1, 1, 0, 0, 1].

    //// html | div.reponse
    d1 = 1, d2 = 0, d3 = 0, d4 = 1&nbsp;:

    * p1&nbsp;: d1 + d2 + d4 = 2, pair, donc p1 = 0&nbsp;;
    * p2&nbsp;: d1 + d3 + d4 = 2, pair, donc p2 = 0&nbsp;;
    * p3&nbsp;: d2 + d3 + d4 = 1, impair, donc p3 = 1.

    Le message [p1, p2, d1, p3, d2, d3, d4] vaut donc [0, 0, 1, 1, 0, 0, 1].
    ////

    **b.** Écrire en langage Python une fonction `codage_hamming` prenant en argument une liste de quatre bits valant 0 ou 1 et retournant une liste de sept bits contenant le message encodé selon le codage de Hamming. Cette fonction utilisera la fonction `calcul_parite` définie à la question 2.

    Par exemple&nbsp;:

    ```pycon
    >>> donnees = [1, 0, 0, 1]
    >>> codage_hamming(donnees)
    [0, 0, 1, 1, 0, 0, 1]
    ```

    //// html | div.reponse
    ```python
    def codage_hamming(donnees):
        d1, d2, d3, d4 = donnees[0], donnees[1], donnees[2], donnees[3]
        p1 = calcul_parite([d1, d2, d4])
        p2 = calcul_parite([d1, d3, d4])
        p3 = calcul_parite([d2, d3, d4])
        return [p1, p2, d1, p3, d2, d3, d4]
    ```
    ////

4. Après le codage de Hamming de quatre bits de données, on obtient une liste M de sept bits [p1, p2, d1, p3, d2, d3, d4]. La technique proposée pour détecter des erreurs consiste à évaluer trois bits de contrôle de parité [c1, c2, c3]&nbsp;:

    * c1 est le bit de parité de l’ensemble [p3, d2, d3, d4]&nbsp;;
    * c2 est le bit de parité de l’ensemble [p2, d1, d3, d4]&nbsp;;
    * c3 est le bit de parité de l’ensemble [p1, d1, d2, d4].

    **a.** Soit la liste M = [0, 0, 1, 1, 0, 0, 1]. Lors de la transmission de cette liste, une erreur survient sur le troisième bit&nbsp;: le bit d1 passe à 0. Justifier, en calculant les bits de contrôle de parité, que [c1, c2, c3] = [0, 1, 1].

    //// html | div.reponse
    Le message reçu est [0, 0, 0, 1, 0, 0, 1]&nbsp;: p1 = 0, p2 = 0, d1 = 0, p3 = 1, d2 = 0, d3 = 0, d4 = 1.

    * c1&nbsp;: p3 + d2 + d3 + d4 = 1 + 0 + 0 + 1 = 2, pair, c1 = 0&nbsp;;
    * c2&nbsp;: p2 + d1 + d3 + d4 = 0 + 0 + 0 + 1 = 1, impair, c2 = 1&nbsp;;
    * c3&nbsp;: p1 + d1 + d2 + d4 = 0 + 0 + 0 + 1 = 1, impair, c3 = 1.

    D’où [c1, c2, c3] = [0, 1, 1].
    ////

    **b.** Le tableau suivant indique les bits altérés correspondant aux différentes valeurs de [c1, c2, c3].

    /// html | div.center-table
    | | Pas de bit altéré | p1 altéré | p2 altéré | d1 altéré | p3 altéré | d2 altéré | d3 altéré | d4 altéré |
    |:--|:--:|:--:|:--:|:--:|:--:|:--:|:--:|:--:|
    | [c1, c2, c3] | [0, 0, 0] | [0, 0, 1] | [0, 1, 0] | [0, 1, 1] | [1, 0, 0] | [1, 0, 1] | ? | ? |
    ///

    Indiquer sur la copie les triplets correspondant à d3 altéré et d4 altéré.

    //// html | div.reponse
    * d3 intervient dans c1 et c2 (pas dans c3)&nbsp;: **[1, 1, 0]**&nbsp;;
    * d4 intervient dans les trois contrôles&nbsp;: **[1, 1, 1]**.

    Le triplet [c1, c2, c3], lu comme un nombre binaire, donne la position du bit altéré (de 1 à 7).
    ////

    **c.** Indiquer en quoi cette technique utilisant le code de Hamming est plus performante que celle utilisant le bit de parité.

    //// html | div.reponse
    Le bit de parité permet seulement de détecter une erreur (sur un nombre impair de bits), sans savoir quel bit est faux. Le code de Hamming permet de localiser le bit altéré (en cas d’erreur sur un seul bit) et donc de le **corriger** en l’inversant, sans retransmettre le message.
    ////

</div>


## Exercice 3 – Réseau domestique et RIP

<div class="sl-steps" markdown>

1. On considère un réseau domestique schématisé ci-dessous.

    ![](assets/23-NSIJ1NC1-3.1.svg){ .center-img }

    **a.** Expliciter ce qu’est une adresse MAC (Media Access Control) ou adresse physique.

    //// html | div.reponse
    C’est un identifiant (48 bits, noté en hexadécimal, par exemple `3C:52:82:1A:F0:07`) attribué par le constructeur à chaque carte réseau. Il est en principe unique au monde et sert à désigner les machines au sein d’un même réseau local (couche liaison).
    ////

    **b.** Indiquer l’adresse IP (Internet Protocol) de la passerelle par défaut du téléphone.

    //// html | div.reponse
    C’est l’interface du routeur B sur le réseau du téléphone&nbsp;: **192.168.7.130**.
    ////

    **c.** Lister le ou les équipements qui apparaîtront dans la table ARP (Adress Resolution Protocol) du téléphone lorsqu’il établira la communication avec internet. La table ARP donne la correspondance entre les adresses IP et les adresses MAC d’un réseau local.

    //// html | div.reponse
    Pour sortir de son réseau local, le téléphone envoie ses trames à sa passerelle&nbsp;: seul le **routeur B** (192.168.7.130) apparaît dans sa table ARP. Le point d’accès Wifi relaie les trames sans être leur destinataire, et les équipements situés au-delà du routeur B ne sont pas sur le même réseau local.
    ////

2. On modélise la topologie d’un réseau par un schéma où chaque sommet correspond à un routeur implémentant le protocole RIP (Routing Information Protocol). Le protocole RIP permet de construire les tables de routage des différents routeurs, en indiquant pour chaque routeur, la distance (en nombre de sauts) qui le sépare d’un autre routeur.

    ![](assets/23-NSIJ1NC1-3.2.svg){ .center-img }
    /// caption
    Réseau 1
    ///

    Dans cette question, on utilisera le Réseau 1 ci-dessus. On se place au niveau du routeur A.

    **a.** Indiquer deux routes qui permettent d’atteindre le routeur D et leur nombre de sauts.

    //// html | div.reponse
    * A → C → D&nbsp;: 2 sauts&nbsp;;
    * A → B → E → D&nbsp;: 3 sauts.
    ////

    **b.** Compléter sur le document réponse le tableau des routes et des nombres de sauts respectifs établis par chacun des routeurs pour rejoindre le routeur D.

    /// html | div.center-table
    | Routeur | Destination | Passerelle à utiliser | Nombre de sauts |
    |:--:|:--:|:--:|:--:|
    | A | | C | 2 |
    | B | | | |
    | C | | | |
    | E | D | | |
    | F | | | |
    | G | | | |
    ///

    //// html | div.reponse
    /// html | div.center-table
    | Routeur | Destination | Passerelle à utiliser | Nombre de sauts |
    |:--:|:--:|:--:|:--:|
    | A | D | C | 2 |
    | B | D | E | 2 |
    | C | D | D | 1 |
    | E | D | D | 1 |
    | F | D | C | 2 |
    | G | D | B (ou F) | 3 |
    ///
    ////

    **c.** Compléter sur le document réponse, la table de routage complète du routeur B.

    /// html | div.center-table
    | Routeur | Destination | Passerelle à utiliser | Nombre de sauts |
    |:--:|:--:|:--:|:--:|
    | B | A | | |
    | | C | | |
    | | D | | |
    | | E | | |
    | | F | | |
    | | G | | |
    ///

    //// html | div.reponse
    /// html | div.center-table
    | Routeur | Destination | Passerelle à utiliser | Nombre de sauts |
    |:--:|:--:|:--:|:--:|
    | B | A | A | 1 |
    | | C | A | 2 |
    | | D | E | 2 |
    | | E | E | 1 |
    | | F | G | 2 |
    | | G | G | 1 |
    ///
    ////

    On suppose que, maintenant, dans le réseau 1, le routeur A tombe en panne.

    **d.** Indiquer alors les étapes principales qui se déroulent lors de la gestion de cette panne.

    //// html | div.reponse
    * Les voisins de A (B et C) ne reçoivent plus ses messages RIP périodiques&nbsp;; au bout d’un délai d’expiration, ils considèrent A comme injoignable (distance « infinie », 16 en RIP).
    * Ils mettent à jour leurs tables en supprimant les routes passant par A et en diffusent la nouvelle version à leurs voisins.
    * Chaque routeur recalcule ses meilleures routes à partir des tables reçues de ses voisins encore actifs, jusqu’à ce que les tables ne changent plus (re-convergence).
    ////

    **e.** Compléter, sur le document réponse, la nouvelle table de routage du routeur B.

    /// html | div.center-table
    | Routeur | Destination | Passerelle à utiliser | Nombre de sauts |
    |:--:|:--:|:--:|:--:|
    | B | C | G | |
    | | C | E | |
    | | D | | |
    | | E | | |
    | | F | | |
    | | G | | |
    ///

    //// html | div.reponse
    /// html | div.center-table
    | Routeur | Destination | Passerelle à utiliser | Nombre de sauts |
    |:--:|:--:|:--:|:--:|
    | B | C | G | 3 |
    | | C | E | 3 |
    | | D | E | 2 |
    | | E | E | 1 |
    | | F | G | 2 |
    | | G | G | 1 |
    ///

    Pour atteindre C, les deux routes B → G → F → C et B → E → D → C comptent 3 sauts.
    ////

3. On analyse maintenant une nouvelle topologie du réseau appelé Réseau 2. Chaque sommet représente un routeur et la pondération des arêtes correspond aux coûts des liaisons entre les deux routeurs reliés. Le protocole OSPF (Open Shortest Path First) est ainsi utilisé.

    ![](assets/23-NSIJ1NC1-3.3.svg){ .center-img }
    /// caption
    Réseau 2
    ///

    On considère que les routeurs ont effectué assez d’échanges afin d’obtenir toutes les relations.

    **a.** Indiquer la route entre les routeurs G et E avec le protocole RIP.

    //// html | div.reponse
    **G → H → E** (2 sauts, les autres routes en comptent 4).
    ////

    **b.** Indiquer la route entre les routeurs G et E avec le protocole OSPF.

    //// html | div.reponse
    * G → H → E&nbsp;: 3 + 5 = 8&nbsp;;
    * G → B → A → F → E&nbsp;: 1 + 1 + 3 + 1 = **6**&nbsp;;
    * G → B → C → D → E&nbsp;: 1 + 3 + 1 + 3 = 8.

    La route OSPF est **G → B → A → F → E** (coût 6).
    ////

    **c.** Indiquer ce qui est optimisé dans le protocole OSPF par rapport au protocole RIP.

    //// html | div.reponse
    RIP minimise le nombre de sauts, sans tenir compte de la qualité des liaisons. OSPF minimise le coût total, qui dépend de la bande passante des liaisons&nbsp;: il privilégie les routes les plus rapides, même si elles traversent plus de routeurs.
    ////

    **d.** Compléter, sur le document réponse, la table de routage complète avec le protocole OSPF du routeur B.

    /// html | div.center-table
    | Destination | Passerelle à utiliser | Métrique |
    |:--:|:--:|:--:|
    | A | | |
    | C | | |
    | D | | |
    | E | | |
    | F | | |
    | G | | |
    | H | | |
    ///

    //// html | div.reponse
    /// html | div.center-table
    | Destination | Passerelle à utiliser | Métrique |
    |:--:|:--:|:--:|
    | A | A | 1 |
    | C | C | 3 |
    | D | C | 4 |
    | E | A | 5 |
    | F | A | 4 |
    | G | G | 1 |
    | H | G | 4 |
    ///

    Par exemple, E est atteint par B → A → F → E (1 + 3 + 1 = 5) plutôt que par B → C → D → E (7) ou B → G → H → E (9).
    ////

</div>
