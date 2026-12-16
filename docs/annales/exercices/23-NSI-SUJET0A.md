---
hide:
  - navigation
---

[:lucide-arrow-left: Retour aux sujets](../index.md#sujets-2023){ .retour }

# Sujet zéro 2023 A

/// html | div.pdf-links
[:lucide-file-down: Sujet complet](../pdfs/23-NSI-SUJET0A.pdf){ download="23-NSI-SUJET0A.pdf" }
[:lucide-file-down: Exercice 1](../pdfs/23-NSI-SUJET0A-1.pdf){ download="23-NSI-SUJET0A-1.pdf" }
[:lucide-file-down: Exercice 2](../pdfs/23-NSI-SUJET0A-2.pdf){ download="23-NSI-SUJET0A-2.pdf" }
[:lucide-file-down: Exercice 3](../pdfs/23-NSI-SUJET0A-3.pdf){ download="23-NSI-SUJET0A-3.pdf" }
///


## Exercice 1 – Festival de jazz

*L’exercice porte sur les bases de données et les types construits de données.*

On pourra utiliser les mots clés SQL suivants&nbsp;: `AND`, `FROM`, `INSERT`, `INTO`, `JOIN`, `OR`, `ON`, `SELECT`, `SET`, `UPDATE`, `VALUES`, `WHERE`.

On étudie une base de données permettant la gestion de l’organisation d’un festival de musique de jazz, dont voici le schéma relationnel comportant trois relations&nbsp;:

* la relation `groupes` (<u>`idgrp`</u>, `nom`, `style`, `nb_pers`)
* la relation `musiciens` (<u>`idmus`</u>, `nom`, `prenom`, `instru`, `#idgrp`)
* la relation `concerts` (<u>`idconc`</u>, `scene`, `heure_debut`, `heure_fin`, `#idgrp`)

Dans ce schéma relationnel&nbsp;:

* les clés primaires sont soulignées&nbsp;;
* les clés étrangères sont précédées d’un #.

Ainsi `concerts.idgrp` est une clé étrangère faisant référence à `groupes.idgrp`.

Voici un extrait des tables `groupes`, `musiciens` et `concerts`&nbsp;:

<div class="center-table" markdown>

| idgrp | nom                 | style        | nb_pers |
|:-----:|:-------------------:|:------------:|:-------:|
| 12    | 'Weather Report'    | 'Latin Jazz' | 5       |
| 25    | 'Breckers Brothers' | 'Swing Jazz' | 4       |
| 87    | 'Return to Forever' | 'Latin Jazz' | 8       |
| 96    | 'The Jazz Messenger'| 'Free Jazz'  | 3       |

</div>

/// caption
extrait de `groupes`
///

<div class="center-table" markdown>

| idmus | nom      | prenom    | instru      | idgrp |
|:-----:|:--------:|:---------:|:-----------:|:-----:|
| 12    | 'Parker' | 'Charlie' | 'trompette' | 96    |
| 13    | 'Parker' | 'Charlie' | 'trombone'  | 25    |
| 58    | 'Dufler' | 'Candy'   | 'saxophone' | 96    |
| 97    | 'Miles'  | 'Davis'   | 'saxophone' | 87    |

</div>

/// caption
extrait de `musiciens`
///

<div class="center-table" markdown>

| idconc | scene | heure_debut | heure_fin | idgrp |
|:------:|:-----:|:-----------:|:---------:|:-----:|
| 10     | 1     | '20h00'     | '20h45'   | 12    |
| 24     | 2     | '20h00'     | '20h45'   | 15    |
| 36     | 1     | '21h00'     | '22h00'   | 96    |
| 45     | 3     | '18h00'     | '18h30'   | 87    |

</div>

/// caption
extrait de `concerts` — Figure 1&nbsp;: Extrait des tables `groupes`, `musiciens` et `concerts`
///

<div class="sl-steps" markdown>

1. Citer les attributs de la table `groupes`.

    //// html | div.reponse
    `idgrp`, `nom`, `style` et `nb_pers`.
    ////

1. Justifier que l’attribut `nom` de la table `musiciens` ne peut pas être une clé primaire.

    //// html | div.reponse
    Une clé primaire doit prendre des valeurs distinctes pour chaque enregistrement. Or deux musiciens peuvent avoir le même nom&nbsp;: c’est déjà le cas dans l’extrait, où `'Parker'` apparaît deux fois (idmus 12 et 13).
    ////

1. En s’appuyant uniquement sur l’extrait des tables fourni dans la figure 1, écrire ce que renvoie la requête&nbsp;:

    ```sql
    SELECT nom
    FROM groupes
    WHERE style = 'Latin Jazz';
    ```

    //// html | div.reponse
    /// html | div.center-table
    | nom               |
    |:-----------------:|
    | Weather Report    |
    | Return to Forever |
    ///
    ////

1. Le concert dont l’`idconc` est 36 finira à 22h30 au lieu de 22h00. Recopier sur la copie et compléter la requête SQL ci-dessous permettant de mettre à jour la relation `concerts` pour modifier l’horaire de fin de ce concert.

    ```sql
    UPDATE concerts
    SET …
    WHERE … ;
    ```

    //// html | div.reponse
    ```sql
    UPDATE concerts
    SET heure_fin = '22h30'
    WHERE idconc = 36;
    ```
    ////

1. Donner une requête SQL permettant de récupérer le nom de tous les groupes qui jouent sur la scène 1.

    //// html | div.reponse
    Le numéro de scène est dans `concerts`, le nom dans `groupes`&nbsp;: il faut une jointure.

    ```sql
    SELECT groupes.nom
    FROM groupes
    JOIN concerts ON groupes.idgrp = concerts.idgrp
    WHERE concerts.scene = 1;
    ```

    Sur l’extrait, on obtient Weather Report et The Jazz Messenger.
    ////

1. Fournir une requête SQL permettant d’ajouter dans la relation `groupes` le groupe `'Smooth Jazz Fourplay'`, de style `'Free Jazz'`, composé de 4 membres. Ce groupe aura un `idgrp` de 15.

    //// html | div.reponse
    ```sql
    INSERT INTO groupes
    VALUES (15, 'Smooth Jazz Fourplay', 'Free Jazz', 4);
    ```

    On peut aussi préciser les attributs&nbsp;: `INSERT INTO groupes (idgrp, nom, style, nb_pers) VALUES (…);`.
    ////

</div>

Les données sont ensuite récupérées pour être analysées par la société qui produit les festivals de musique. Pour ce faire, elle utilise la programmation en Python afin d’effectuer certaines opérations plus complexes.

Elle stocke les données relatives aux musiciens sous forme d’un tableau de dictionnaires dans laquelle a été ajouté le nombre de concerts effectués par chaque musicien&nbsp;:

```pycon
>>> print(musiciens)
[{'idmus': 12, 'nom': 'Parker', 'prenom': 'Charlie',
  'instru': 'trompette', 'idgrp' : 96, 'nb_concerts': 5},
 {'idmus': 13, 'nom': 'Parker', 'prenom': 'Charlie',
  'instru': 'trombone', 'idgrp' : 25, 'nb_concerts': 9},
 {'idmus': 58, 'nom': 'Dufler', 'prenom': 'Candy',
  'instru': 'saxophone', 'idgrp' : 96, 'nb_concerts': 4},
 {'idmus': 97, 'nom': 'Miles', 'prenom': 'Davis',
  'instru': 'saxophone', 'idgrp' : 87, 'nb_concerts': 2},
 …
]
```

<div class="sl-steps" start="7" markdown>

1. Écrire la fonction `recherche_nom` ayant pour unique paramètre un tableau de dictionnaires (comme `musiciens` présenté précédemment) renvoyant un tableau contenant le nom de tous les musiciens ayant participé à au moins 4 concerts.

    //// html | div.reponse
    ```python linenums="1"
    def recherche_nom(tab):
        noms = []
        for musicien in tab:
            if musicien['nb_concerts'] >= 4:
                noms.append(musicien['nom'])
        return noms
    ```

    Sur l’extrait, on obtient `['Parker', 'Parker', 'Dufler']`.
    ////

</div>


## Exercice 2 – Communication entre Alice et Bob

*L’exercice porte sur l’architecture matérielle, les réseaux et les systèmes d’exploitation.*

Nous allons étudier les communications entre Bob et Alice. Ils communiquent au travers du réseau ci-dessous dont le protocole de routage est le protocole OSPF qui minimise le coût des communications&nbsp;:

![](assets/23-NSI-SUJET0A-2.1.svg){ .center-img }
/// caption
Figure 1&nbsp;: Plan du réseau de communication entre Alice et Bob.
///

LAN&nbsp;: réseau local&nbsp;; WAN&nbsp;: réseau étendu&nbsp;; R&nbsp;: routeur&nbsp;; Sw&nbsp;: Switch

Une adresse IPv4 est composée de quatre octets soit 32 bits. Une adresse de sous-réseau avec la notation `/n` signifie que les `n` premiers bits de l’adresse correspondent à la partie «&nbsp;réseau&nbsp;» et les suivants à la partie «&nbsp;machine&nbsp;».

L’adresse dont tous les bits de la partie «&nbsp;machine&nbsp;» sont à 0 est appelée adresse du réseau.

L’adresse dont tous les bits de la partie «&nbsp;machine&nbsp;» sont à 1 est appelée adresse de diffusion.

Ces adresses sont réservées et ne peuvent pas être attribuées à des machines.

Le choix des routes empruntées par les paquets IP est uniquement basé sur le protocole OSPF. On prendra comme débit maximal de référence 10&nbsp;000 Mbit/s.

Le coût est alors calculé de la façon suivante&nbsp;:

$$\mathrm{cout} = \frac{\text{débit maximal de référence}}{\text{débit du réseau concerné}}$$

<div class="sl-steps" markdown>

1. La configuration IP partielle ci-dessous a été affichée sur l’un des ordinateurs&nbsp;:

    ```text
    IP hôte : 172.16.2.3
    IP passerelle : 172.16.2.253
    ```

    Indiquer en justifiant si cette configuration appartient à l’ordinateur de Bob ou d’Alice.

    //// html | div.reponse
    Le réseau LAN2 est 172.16.2.0/24&nbsp;: ses adresses commencent par 172.16.2. L’adresse 172.16.2.3 (et la passerelle 172.16.2.253, qui est le routeur R6) appartient donc à LAN2&nbsp;: c’est l’ordinateur d’**Alice**. Celui de Bob, dans LAN1 (172.16.1.0/24), aurait une adresse en 172.16.1.
    ////

1. Le réseau WAN8 a un débit de 1&nbsp;000 Mbit/s. Calculer le coût correspondant.

    //// html | div.reponse
    $\mathrm{cout} = \dfrac{10\,000}{1\,000} = 10$.
    ////

1. On donne les tables de routage des routeurs R1 à R5, dans lesquelles Pass. désigne la passerelle (qui correspond au routeur suivant)&nbsp;:

    /// html | div.center-table
    | Destination | Pass. | Coût |
    |:-----------:|:-----:|:----:|
    | LAN1        | -     | -    |
    | LAN2        | R2    | 21   |
    | WAN1        | -     | -    |
    | WAN2        | -     | -    |
    | WAN3        | R2    | 10   |
    | WAN4        | R2    | 11   |
    | WAN5        | R2    | 10   |
    | WAN6        | R2    | 11   |
    | WAN7        | R2    | 11   |
    | WAN8        | R2    | 11   |
    ///

    /// caption
    Routeur R1
    ///

    /// html | div.center-table
    | Destination | Pass. | Coût |
    |:-----------:|:-----:|:----:|
    | LAN1        | R1    | 10   |
    | LAN2        | R5    | 11   |
    | WAN1        | -     | -    |
    | WAN2        | R1    | 10   |
    | WAN3        | -     | -    |
    | WAN4        | R4    | 1    |
    | WAN5        | -     | -    |
    | WAN6        | R5    | 1    |
    | WAN7        | R4    | 1    |
    | WAN8        | R5    | 1    |
    ///

    /// caption
    Routeur R2
    ///

    /// html | div.center-table
    | Destination | Pass. | Coût |
    |:-----------:|:-----:|:----:|
    | LAN1        | R4    | 21   |
    | LAN2        | R5    | 20   |
    | WAN1        | R4    | 11   |
    | WAN2        | -     | -    |
    | WAN3        | R4    | 10   |
    | WAN4        | -     | -    |
    | WAN5        | R5    | 10   |
    | WAN6        | R5    | 10   |
    | WAN7        | R4    | 10   |
    | WAN8        | -     | -    |
    ///

    /// caption
    Routeur R3
    ///

    /// html | div.center-table
    | Destination | Pass. | Coût |
    |:-----------:|:-----:|:----:|
    | LAN1        | R2    | 11   |
    | LAN2        | R2    | 12   |
    | WAN1        | R2    | 1    |
    | WAN2        | R3    | 10   |
    | WAN3        | -     | -    |
    | WAN4        | -     | -    |
    | WAN5        | R2    | 1    |
    | WAN6        | R2    | 2    |
    | WAN7        | -     | -    |
    | WAN8        | R2    | 2    |
    ///

    /// caption
    Routeur R4
    ///

    /// html | div.center-table
    | Destination | Pass. | Coût |
    |:-----------:|:-----:|:----:|
    | LAN1        | R2    | 11   |
    | LAN2        | R6    | 10   |
    | WAN1        | R2    | 1    |
    | WAN2        | R3    | 10   |
    | WAN3        | R2    | 1    |
    | WAN4        | R2    | 2    |
    | WAN5        | -     | -    |
    | WAN6        | -     | -    |
    | WAN7        | R2    | 2    |
    | WAN8        | -     | -    |
    ///

    /// caption
    Routeur R5 — Figure 2&nbsp;: Tables de routage des routeurs R1 à R5
    ///

    Écrire sur votre copie la table de routage du routeur R6.

    //// html | div.reponse
    Dans ces tables, le coût est la somme des coûts des liaisons à traverser pour atteindre un routeur relié directement au réseau de destination (par exemple, pour R2, LAN2 coûte $1+10=11$ par R5). Les réseaux directement reliés à R6 (LAN2, WAN6, WAN7) n’ont ni passerelle ni coût.

    Depuis R6, passer par R5 (coût 10) est toujours meilleur que passer par R4 (coût 100)&nbsp;: R6 → R5 coûte 10, R6 → R5 → R2 coûte 11, R6 → R5 → R2 → R4 coûte 12, R6 → R5 → R3 coûte 20 et R6 → R5 → R2 → R1 coûte 21.

    /// html | div.center-table
    | Destination | Pass. | Coût |
    |:-----------:|:-----:|:----:|
    | LAN1        | R5    | 21   |
    | LAN2        | -     | -    |
    | WAN1        | R5    | 11   |
    | WAN2        | R5    | 20   |
    | WAN3        | R5    | 11   |
    | WAN4        | R5    | 12   |
    | WAN5        | R5    | 10   |
    | WAN6        | -     | -    |
    | WAN7        | -     | -    |
    | WAN8        | R5    | 10   |
    ///
    ////

1. Bob envoie un message à Alice. Énumérer dans l’ordre tous les routeurs par lesquels transitera ce message.

    //// html | div.reponse
    D’après la table de R1, LAN2 est atteint par R2&nbsp;; d’après celle de R2, par R5&nbsp;; d’après celle de R5, par R6. Le message passe donc par **R1 → R2 → R5 → R6**, pour un coût de $10+1+10=21$.
    ////

1. Un routeur tombe en panne, le nouveau coût pour la route entre Bob et Alice est de 111. Déterminer le nom du routeur en panne.

    //// html | div.reponse
    La seule route de coût 111 est R1 → R2 → R4 → R6&nbsp;: $10+1+100=111$. Elle n’est choisie que si la route optimale R1 → R2 → R5 → R6 (21) et l’autre route passant par R5, R1 → R3 → R5 → R6 ($100+10+10=120$), sont impossibles. Le routeur en panne est donc **R5**.

    (Si R2 était en panne, on passerait par R1 → R3 → R5 → R6, de coût 120.)
    ////

</div>


## Exercice 3 – Tâches d’un robot d’entrepôt

*L’exercice porte sur les arbres binaires de recherche et la programmation objet.*

Dans un entrepôt de e-commerce, un robot mobile autonome exécute successivement les tâches qu’il reçoit tout au long de la journée.

La mémorisation et la gestion de ces tâches sont assurées par une structure de données.

<div class="sl-steps" markdown>

1. Dans l’hypothèse où les tâches devraient être extraites de cette structure (pour être exécutées) dans le même ordre qu’elles ont été mémorisées, préciser si ce fonctionnement traduit le comportement d’une file ou d’une pile. Justifier.

    //// html | div.reponse
    C’est le comportement d’une **file**&nbsp;: la première tâche mémorisée est la première exécutée (FIFO, *First In First Out*). Une pile ferait au contraire sortir en premier la dernière tâche reçue.
    ////

</div>

En réalité, selon l’urgence des tâches à effectuer, on associe à chacune d’elles, lors de la mémorisation, un indice de priorité (nombre entier) distinct&nbsp;: il n’y a pas de valeur en double.

Plus cet indice est faible, plus la tâche doit être traitée prioritairement.

La structure de données retenue est assimilée à un arbre binaire de recherche (ABR) dans lequel chaque nœud correspond à une tâche caractérisée par son indice de priorité.

!!! note "Rappel"
    Dans un arbre binaire de recherche, chaque nœud est caractérisé par une valeur (ici l’indice de priorité), telle que chaque nœud du sous-arbre gauche a une valeur strictement inférieure à celle du nœud considéré, et que chaque nœud du sous-arbre droit possède une valeur strictement supérieure à celle-ci.

    Cette structure de données présente l’avantage de mettre efficacement en œuvre l’insertion ou la suppression de nœuds, ainsi que la recherche d’une valeur.

Par exemple, le robot a reçu successivement, dans l’ordre, des tâches d’indice de priorité 12, 6, 10, 14, 8 et 13. En partant d’un arbre binaire de recherche vide, l’insertion des différentes priorités dans cet arbre donne la figure 1.

![](assets/23-NSI-SUJET0A-3.1.svg){ .center-img }
/// caption
Figure 1&nbsp;: Exemple d’un arbre binaire
///

<div class="sl-steps" start="2" markdown>

1. En utilisant le vocabulaire couramment utilisé pour les arbres, préciser le terme qui correspond&nbsp;:

    **a.** au nombre de tâches restant à effectuer, c’est-à-dire le nombre total de nœuds de l’arbre&nbsp;;

    //// html | div.reponse
    La **taille** de l’arbre.
    ////

    **b.** au nœud représentant la tâche restant à effectuer la plus ancienne&nbsp;;

    //// html | div.reponse
    La **racine**&nbsp;: c’est le premier nœud inséré, tous les autres ont été ajoutés en dessous.
    ////

    **c.** au nœud représentant la dernière tâche mémorisée (la plus récente).

    //// html | div.reponse
    Une **feuille**&nbsp;: un nouveau nœud est toujours inséré à la place d’un arbre vide, donc sans enfant.
    ////

1. Lorsque le robot reçoit une nouvelle tâche, on déclare un nouvel objet, instance de la classe `Noeud`, puis on l’insère dans l’arbre binaire de recherche (instance de la classe `ABR`) du robot. Ces 2 classes sont définies comme suit&nbsp;:

    ```python linenums="1"
    class Noeud:
        def __init__(self, tache, indice):
            self.tache = tache   #ce que doit accomplir le robot
            self.indice = indice #indice de priorité (int)
            self.gauche = ABR() #sous-arbre gauche vide (ABR)
            self.droite = ABR() #sous-arbre droit vide (ABR)


    class ABR:
        #arbre binaire de recherche initialement vide
        def __init__(self):
            self.racine = None #arbre vide
            #Remarque : si l'arbre n'est pas vide, racine est
            #une instance de la classe Noeud

        def est_vide(self):
            """renvoie True si l'arbre autoréférencé est vide,
            False sinon"""
            return self.racine == None

        def insere(self, nouveau_noeud):
            """insere un nouveau noeud, instance de la classe
            Noeud, dans l’ABR"""
            if self.est_vide():
                self.racine = nouveau_noeud
            elif self.racine.indice …… nouveau_noeud.indice
                self.racine.gauche.insere(nouveau_noeud)
            else:
                self.racine.droite.insere(nouveau_noeud)
    ```

    **a.** Donner les noms des attributs de la classe `Noeud`.

    //// html | div.reponse
    `tache`, `indice`, `gauche` et `droite`.
    ////

    **b.** Expliquer en quoi la méthode `insere` est dite récursive et justifier rapidement qu’elle se termine.

    //// html | div.reponse
    Elle est récursive car elle s’appelle elle-même (lignes 27 et 29), sur le sous-arbre gauche ou droit.

    Elle se termine car chaque appel porte sur un sous-arbre dont la hauteur est strictement plus petite que celle de l’arbre courant. On finit donc forcément par arriver sur un arbre vide (cas de base, ligne 25), où le nœud est placé sans nouvel appel.
    ////

    **c.** Indiquer le symbole de comparaison manquant dans le test à la ligne 26 de la méthode `insere` pour que l’arbre binaire de recherche réponde bien à la définition de l’encadré «&nbsp;Rappel&nbsp;».

    //// html | div.reponse
    Le nouveau nœud va à gauche s’il est plus petit que la racine&nbsp;:

    ```python linenums="26"
            elif self.racine.indice > nouveau_noeud.indice:
    ```

    (Il manque aussi les deux-points en fin de ligne dans l’énoncé.)
    ////

    **d.** On considère le robot dont la liste des tâches est représentée par l’arbre de la figure 1. Ce robot reçoit, successivement et dans l’ordre, des tâches d’indice de priorité 11, 5, 16 et 7, sans avoir accompli la moindre tâche entretemps. Recopier et compléter la figure 1 après l’insertion de ces nouvelles tâches.

    //// html | div.reponse
    * 11&nbsp;: $11<12$, puis $11>6$, puis $11>10$&nbsp;: fils droit de 10&nbsp;;
    * 5&nbsp;: $5<12$, puis $5<6$&nbsp;: fils gauche de 6&nbsp;;
    * 16&nbsp;: $16>12$, puis $16>14$&nbsp;: fils droit de 14&nbsp;;
    * 7&nbsp;: $7<12$, $7>6$, $7<10$, $7<8$&nbsp;: fils gauche de 8.

    ![](assets/23-NSI-SUJET0A-3.1C.svg){ .center-img }
    ////

1. Avant d’insérer une nouvelle tâche dans l’arbre binaire de recherche, il faut s’assurer que son indice de priorité n’est pas déjà présent. Écrire une méthode `est_present` de la classe `ABR` qui répond à la description&nbsp;:

    ```python linenums="41"
    def est_present(self, indice_recherche) :
        """renvoie True si l’indice de priorité indice_recherche
        (int) passé en paramètre est déjà l’indice d’un nœud
        de l’arbre, False sinon"""
    ```

    //// html | div.reponse
    On utilise la propriété d’ABR pour ne descendre que d’un seul côté&nbsp;:

    ```python linenums="41"
    def est_present(self, indice_recherche) :
        """renvoie True si l’indice de priorité indice_recherche
        (int) passé en paramètre est déjà l’indice d’un nœud
        de l’arbre, False sinon"""
        if self.est_vide():
            return False
        if self.racine.indice == indice_recherche:
            return True
        if indice_recherche < self.racine.indice:
            return self.racine.gauche.est_present(indice_recherche)
        return self.racine.droite.est_present(indice_recherche)
    ```
    ////

1. Comme le robot doit toujours traiter la tâche dont l’indice de priorité est le plus petit, on envisage un parcours infixe de l’arbre binaire de recherche.

    **a.** Donner l’ordre des indices de priorité obtenus à l’aide d’un parcours infixe de l’arbre binaire de recherche de la figure 1.

    //// html | div.reponse
    6, 8, 10, 12, 13, 14.
    ////

    **b.** Expliquer comment exploiter ce parcours pour déterminer la tâche prioritaire.

    //// html | div.reponse
    Le parcours infixe d’un ABR donne les indices dans l’ordre croissant&nbsp;: la tâche prioritaire est la **première** obtenue par ce parcours (ici, celle d’indice 6).
    ////

1. Afin de ne pas parcourir tout l’arbre, il est plus efficace de rechercher la tâche du nœud situé le plus à gauche de l’arbre binaire de recherche&nbsp;: il correspond à la tâche prioritaire. Recopier et compléter la méthode récursive `tache_prioritaire` de la classe `ABR`&nbsp;:

    ```python linenums="61"
    def tache_prioritaire(self):
        """renvoie la tache du noeud situé le plus
        à gauche de l'ABR supposé non vide"""
        if self.racine.……….est_vide():#pas de nœud plus à gauche
            return self.racine.………
        else:
            return self.racine.gauche.………()
    ```

    //// html | div.reponse
    ```python linenums="61" hl_lines="4 5 7"
    def tache_prioritaire(self):
        """renvoie la tache du noeud situé le plus
        à gauche de l'ABR supposé non vide"""
        if self.racine.gauche.est_vide():#pas de nœud plus à gauche
            return self.racine.tache
        else:
            return self.racine.gauche.tache_prioritaire()
    ```
    ////

1. Une fois la tâche prioritaire effectuée, il est nécessaire de supprimer le nœud correspondant pour que le robot passe à la tâche suivante&nbsp;:

    * Si le nœud correspondant à la tâche prioritaire est une feuille, alors il est simplement supprimé de l’arbre (cette feuille devient un arbre vide).
    * Si le nœud correspondant à la tâche prioritaire a un sous-arbre droit non vide, alors ce sous-arbre droit remplace le nœud prioritaire qui est alors écrasé, même s’il s’agit de la racine.

    Dessiner alors, pour chaque étape, l’arbre binaire de recherche (seuls les indices de priorités seront représentés) obtenu pour un robot, initialement sans tâche, et qui a, successivement dans l’ordre&nbsp;:

    * étape 1&nbsp;: reçu une tâche d’indice de priorité 14 à accomplir
    * étape 2&nbsp;: reçu une tâche d’indice de priorité 11 à accomplir
    * étape 3&nbsp;: reçu une tâche d’indice de priorité 8 à accomplir
    * étape 4&nbsp;: accompli sa tâche prioritaire
    * étape 5&nbsp;: reçu une tâche d’indice de priorité 12 à accomplir
    * étape 6&nbsp;: accompli sa tâche prioritaire
    * étape 7&nbsp;: accompli sa tâche prioritaire
    * étape 8&nbsp;: reçu une tâche d’indice de priorité 15 à accomplir
    * étape 9&nbsp;: reçu une tâche d’indice de priorité 19 à accomplir
    * étape 10&nbsp;: accompli sa tâche prioritaire

    //// html | div.reponse
    * Étape 4&nbsp;: la tâche prioritaire est 8, une feuille, qui est supprimée.
    * Étape 6&nbsp;: la tâche prioritaire est 11&nbsp;; son sous-arbre droit (12) prend sa place.
    * Étape 7&nbsp;: la tâche prioritaire est 12, une feuille.
    * Étape 10&nbsp;: la tâche prioritaire est la racine 14 (elle n’a pas de fils gauche)&nbsp;; son sous-arbre droit, de racine 15, la remplace.

    ![](assets/23-NSI-SUJET0A-3.2C.svg){ .center-img }
    ////

</div>
