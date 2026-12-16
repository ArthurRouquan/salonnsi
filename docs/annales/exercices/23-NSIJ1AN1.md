---
hide:
  - navigation
---

[:lucide-arrow-left: Retour aux sujets](../index.md#sujets-2023){ .retour }

# Sujet 2023 Amérique du Nord Jour 1

/// html | div.pdf-links
[:lucide-file-down: Sujet complet](../pdfs/23-NSIJ1AN1.pdf){ download="23-NSIJ1AN1.pdf" }
[:lucide-file-down: Exercice 1](../pdfs/23-NSIJ1AN1-1.pdf){ download="23-NSIJ1AN1-1.pdf" }
[:lucide-file-down: Exercice 2](../pdfs/23-NSIJ1AN1-2.pdf){ download="23-NSIJ1AN1-2.pdf" }
[:lucide-file-down: Exercice 3](../pdfs/23-NSIJ1AN1-3.pdf){ download="23-NSIJ1AN1-3.pdf" }
///


## Exercice 1 – Lieux de covoiturage

*Cet exercice porte sur le traitement des données en table et les bases de données. Il est constitué de deux parties indépendantes.*

Un étudiant souhaite développer une application permettant de faciliter le covoiturage pour les déplacements du quotidien. Dans cet objectif, il étudie des données extraites de la Base Nationale des Lieux de Covoiturage (BNLC), disponible sur le site data.gouv.fr.

Dans un premier temps (partie A), les données d’une table décrivant des lieux de covoiturage (adresse postale, nombre de places, …) sont manipulées à l’aide d’un tableau contenant des dictionnaires en langage Python.

Dans un second temps (partie B), une base de données contenant deux tables (les sites de covoiturage et les caractéristiques des communes de France) est exploitée à l’aide du langage SQL.

### Partie A&nbsp;: traitement de données en table

Une table est implémentée par un tableau nommé `tab_lieux` contenant des dictionnaires en langage Python. Chaque dictionnaire correspond à un lieu de stationnement pour le covoiturage.

Les clés des dictionnaires, communes à tous les dictionnaires, correspondent aux descripteurs utilisés pour cette table&nbsp;:

* `id_lieu`&nbsp;: identifiant du lieu, la donnée est un entier (chaque lieu possède un identifiant unique)&nbsp;;
* `ad_lieu`&nbsp;: adresse du lieu, la donnée est une chaîne de caractères&nbsp;;
* `insee`&nbsp;: code INSEE de la commune où se trouve le lieu, la donnée est une chaîne de caractères&nbsp;;
* `nb_places`&nbsp;: nombre de places du lieu, la donnée est un entier&nbsp;;
* `type`&nbsp;: nature du parking (supermarché, parking municipal, aire de stationnement située en sortie d’autoroute, …), la donnée est une chaîne de caractères.

On donne en illustration les trois premiers éléments de ce tableau de dictionnaires&nbsp;:

```python
tab_lieux = [
{"id_lieu": 1, "ad_lieu": "Place De La Fontaine", "insee": "1024",
 "nb_places": 5, "type": "Supermarché"},
{"id_lieu": 2, "ad_lieu": "La Boisse", "insee": "1049",
 "nb_places": 100, "type": "Parking municipal"},
{"id_lieu": 3, "ad_lieu": "Château-Gaillard", "insee": "1089",
 "nb_places": 15, "type": "Sortie autoroute"},
 ... ]
```

<div class="sl-steps" markdown>

1. Accès aux informations du tableau&nbsp;:

    **a)** Donner, sans justifier, la valeur à laquelle on accède avec l’instruction `tab_lieux[0]["insee"]`.

    //// html | div.reponse
    `"1024"`
    ////

    **b)** Écrire l’instruction qui permet d’obtenir la valeur `"La Boisse"`.

    //// html | div.reponse
    `tab_lieux[1]["ad_lieu"]`
    ////

1. On propose trois blocs d’instructions pour parcourir le tableau et afficher le nombre de places des lieux de covoiturage.

    Parmi ces trois propositions, deux seulement sont correctes. Indiquer, sans justifier, les deux propositions correctes.

    **Proposition 1**

    ```python linenums="1"
    for i in range(len(tab_lieux)):
        print(dico["nb_places"])
    ```

    **Proposition 2**

    ```python linenums="1"
    for i in range(len(tab_lieux)):
        print(tab_lieux[i]["nb_places"])
    ```

    **Proposition 3**

    ```python linenums="1"
    for dico in tab_lieux:
        print(dico["nb_places"])
    ```

    //// html | div.reponse
    Les propositions **2** et **3**. (Dans la proposition 1, la variable `dico` n’est pas définie.)
    ////

1. On dispose de la fonction ci-dessous&nbsp;:

    ```python linenums="1"
    def fonction_inconnue(table, n, nom_type):
        """
        Entrée : un tableau de dictionnaires, un entier, une
        chaine de caractères
        Sortie : un entier
        """
        k = 0
        for dico in table:
            if dico["nb_places"] >= n and dico["type"] == nom_type:
                k = k + 1
        return k
    ```

    Décrire, dans le contexte de l’exercice, ce que renvoie cette fonction, lors de l’appel&nbsp;:

    ```python
    fonction_inconnue(tab_lieux, 100, "Sortie autoroute")
    ```

    //// html | div.reponse
    Elle renvoie le nombre de lieux de covoiturage situés en sortie d’autoroute qui disposent d’au moins 100 places.
    ////

1. La fonction, dont le code est proposé ci-après, permet de renvoyer le code INSEE du lieu de covoiturage possédant le plus grand nombre de places.

    Recopier et compléter ce code

    ```python linenums="1"
    def insee_max_places(table):
        """
        Entrée : un tableau de dictionnaires
        Sortie : une chaine de caractères (le code INSEE du lieu
        possédant le plus grand nombre de places)
        """
        maxi = ...
        code_insee = ...
        for dico in table:
            if ...
                maxi = ...
                code_insee = ...
        return code_insee
    ```

    //// html | div.reponse
    ```python linenums="1" hl_lines="7 8 10-12"
    def insee_max_places(table):
        """
        Entrée : un tableau de dictionnaires
        Sortie : une chaine de caractères (le code INSEE du lieu
        possédant le plus grand nombre de places)
        """
        maxi = table[0]["nb_places"]
        code_insee = table[0]["insee"]
        for dico in table:
            if dico["nb_places"] > maxi:
                maxi = dico["nb_places"]
                code_insee = dico["insee"]
        return code_insee
    ```

    (On peut aussi initialiser `maxi` à `-1` et `code_insee` à `None`&nbsp;; le tableau est supposé non vide.)
    ////

1. La fonction dont les spécifications sont données ci-après, prend en paramètres une table de lieux de covoiturage au format tableau contenant des dictionnaires et le nom d’un type de lieu de covoiturage.

    Recopier et compléter le code de cette fonction. Dans le code de la fonction, les trois points (`...`) peuvent correspondre à une ou plusieurs lignes de programme.

    ```python linenums="1"
    def moyenne_par_type(table, nom_type):
        """
        Entrée : un tableau de dictionnaires et une chaîne de
        caractères (type de lieu)
        Cette fonction renvoie, parmi les lieux de covoiturage
        dont le type est nom_type, la moyenne du nombre de places
        pour le type choisi.
        Sortie : un flottant
        """
        ...
        return moyenne
    ```

    Exemple, avec la table `tab1` ci-après, contenant uniquement trois enregistrements&nbsp;:

    ```python
    tab1 = [
    {"id_lieu":1, "ad_lieu":"Place Du marché", "insee":"1032",
     "nb_places":10, "type":"Supermarché"},
    {"id_lieu":2, "ad_lieu":"La Pesse", "insee":"1058",
     "nb_places":100, "type":"Parking municipal"},
    {"id_lieu":3, "ad_lieu":"Le Pautet", "insee":"1075",
     "nb_places":20, "type":"Supermarché"}
    ]
    ```

    `moyenne_par_type(tab1, "Supermarché")` vaut 15.

    //// html | div.reponse
    ```python linenums="1" hl_lines="10-16"
    def moyenne_par_type(table, nom_type):
        """
        Entrée : un tableau de dictionnaires et une chaîne de
        caractères (type de lieu)
        Cette fonction renvoie, parmi les lieux de covoiturage
        dont le type est nom_type, la moyenne du nombre de places
        pour le type choisi.
        Sortie : un flottant
        """
        somme = 0
        nb_lieux = 0
        for dico in table:
            if dico["type"] == nom_type:
                somme = somme + dico["nb_places"]
                nb_lieux = nb_lieux + 1
        moyenne = somme / nb_lieux
        return moyenne
    ```

    On suppose qu’au moins un lieu est du type demandé (sinon la division par zéro provoque une erreur). Avec `tab1`&nbsp;: $(10+20)/2=15$.
    ////

</div>

### Partie B&nbsp;: base de données

On pourra utiliser les mots du langage SQL suivants&nbsp;: `SELECT`, `FROM`, `WHERE`, `JOIN`, `INSERT INTO`, `VALUES`, `COUNT`.

Afin de pouvoir gérer un site de covoiturage, on utilise une base de données contenant les relations `LIEU` et `COMMUNE`.

Le schéma relationnel, où les clés primaires sont soulignées et les clés étrangères sont précédées du symbole #, est le suivant&nbsp;:

* `LIEU` (<u>`id_lieu`</u>&nbsp;: entier, `ad_lieu`&nbsp;: texte, `#code_insee`&nbsp;: texte, `nb_places`&nbsp;: entier, `type`&nbsp;: texte)
* `COMMUNE` (<u>`code_insee`</u>&nbsp;: texte, `nom`&nbsp;: texte, `departement`&nbsp;: texte, `region`&nbsp;: texte, `latitude`&nbsp;: décimal, `longitude`&nbsp;: décimal)

On rappelle qu’en langage SQL la fonction d’agrégation `COUNT` permet de compter un nombre d’enregistrements.

Par exemple, pour déterminer le nombre de lieux dans la table `LIEU`, on peut utiliser la requête suivante&nbsp;:

```sql linenums="1"
SELECT COUNT(id_lieu)
FROM LIEU ;
```

On donne un extrait des deux premières lignes de ces relations&nbsp;:

<div class="center-table" markdown>

| id_lieu | ad_lieu                | code_insee | nb_places | type                |
|:-------:|:----------------------:|:----------:|:---------:|:-------------------:|
| 1       | "Place De La Fontaine" | "01001"    | 5         | "Supermarché"       |
| 2       | "La Boisse"            | "01049"    | 100       | "Parking municipal" |

</div>

/// caption
LIEU
///

<div class="center-table" markdown>

| code_insee | nom                           | departement | Region         | latitude | longitude |
|:----------:|:-----------------------------:|:-----------:|:--------------:|:--------:|:---------:|
| "01001"    | "L'ABERGEMENT-CLEMENCIAT"     | "AIN"       | "RHONE-ALPES"  | 46.1534  | 4.9261    |
| "01002"    | "L'ABERGEMENT-DE-VAREY"       | "AIN"       | "RHONE-ALPES"  | 46.0092  | 5.4280    |

</div>

/// caption
COMMUNE
///

<div class="sl-steps" start="6" markdown>

1. On se place dans la relation `COMMUNE`. Expliquer pourquoi deux communes ne peuvent pas posséder le même code INSEE `code_insee`.

    //// html | div.reponse
    `code_insee` est la clé primaire de la relation `COMMUNE`&nbsp;: ses valeurs doivent être uniques, pour identifier chaque commune sans ambiguïté (le SGBD refuse un doublon).
    ////

1. Écrire une requête SQL permettant d’obtenir l’identifiant `id_lieu` et le code INSEE `code_insee` des lieux de covoiturage de type `"Sortie autoroute"`.

    //// html | div.reponse
    ```sql
    SELECT id_lieu, code_insee
    FROM LIEU
    WHERE type = "Sortie autoroute";
    ```
    ////

1. Écrire une requête SQL permettant de compter le nombre de lieux de covoiturage se trouvant dans le département `"JURA"`.

    //// html | div.reponse
    Le département est dans `COMMUNE`&nbsp;: il faut une jointure sur le code INSEE.

    ```sql
    SELECT COUNT(id_lieu)
    FROM LIEU
    JOIN COMMUNE ON LIEU.code_insee = COMMUNE.code_insee
    WHERE COMMUNE.departement = "JURA";
    ```
    ////

1. La commune de code INSEE `"40714"` vient d’être intégrée à la commune voisine `"40146"`. En conséquence, il faut mettre à jour la base de données.

    **a)** La requête suivante a été saisie. Une erreur a été renvoyée par le logiciel. Expliquer pourquoi.

    ```sql linenums="1"
    DELETE FROM COMMUNE
    WHERE code_insee = "40714" ;
    ```

    //// html | div.reponse
    Des lieux de la relation `LIEU` font référence, par leur clé étrangère `code_insee`, à la commune `"40714"`. La supprimer violerait la contrainte d’intégrité référentielle (ces lieux pointeraient vers une commune inexistante)&nbsp;: le SGBD refuse la suppression.
    ////

    **b)** Les informations liées à la commune de code INSEE `"40714"` devront désormais être rattachées à la commune de code INSEE `"40146"`. Écrire une requête permettant de mettre à jour la table `LIEU`.

    //// html | div.reponse
    ```sql
    UPDATE LIEU
    SET code_insee = "40146"
    WHERE code_insee = "40714";
    ```

    Ensuite, plus aucun lieu ne fait référence à `"40714"`, et la requête de la question précédente peut être exécutée.
    ////

</div>


## Exercice 2 – Processus et logique booléenne

*Cet exercice porte sur les processus, l’ordonnancement, la logique booléenne. Il est constitué de trois parties indépendantes.*

### Partie A&nbsp;: processus

La ligne de commande `ps` tapée dans un terminal permet d’avoir la liste des processus d’un système.

La commande `ps -eo user, pid, ppid, time, cmd` permet d’afficher pour tous les processus du système les colonnes suivantes&nbsp;:

* `USER`&nbsp;: le nom de l’utilisateur qui exécute le processus
* `PID`&nbsp;: l’identifiant du processus
* `PPID`&nbsp;: l’identifiant du processus parent
* `TIME`&nbsp;: le temps d’utilisation du processeur par le processus
* `CMD`&nbsp;: la commande ou l’application, à l’origine de la création du processus

Voici un extrait de l’écran d’un terminal après exécution de la commande&nbsp;: `ps -eo user, pid, ppid, time, cmd`

```text
USER       PID  PPID  TIME      CMD
root         1     0  00:00:02  /sbin/init
kernoops  1567     1  00:00:00  /usr/sbin/kerneloops
user01    1611     1  00:00:00  /lib/systemd/systemd --user
user01    1752  1611  00:00:00  /usr/libexec/gnome-session-binary --systemd-
user01    1766  1752  00:00:00  /usr/libexec/at-spi-bus-launcher --launch-im
user01    1770  1611  00:00:51  /usr/bin/gnome-shell
user01    5151  1632  00:00:00  /usr/libexec/gvfsd-network --spawner :1.2 /o
user01    5168  1632  00:00:00  /usr/libexec/gvfsd-dnssd --sp
user01    5348  1770  00:00:01  /snap/vlc/2344/usr/bin/vlc
user01    5468  1770  00:00:01  /snap/gimp/393/usr/bin/gimp
user01    5564  1611  00:00:00  /usr/bin/python3 /usr/bin/gnome-terminal --w
user01    5566  5564  00:00:00  /usr/bin/gnome-terminal.real --wait
user01    5571  1611  00:00:00  /usr/libexec/gnome-terminal-server
user01    5589  5571  00:00:00  bash
user01    5596  5589  00:00:01  /usr/bin/python3 /home/user01/.local/bin/tho
user01    5603  5596  00:00:00  /usr/bin/python3 -u -B -m thonny.plugins.cpy
user01    5615  1611  00:00:00  /usr/bin/python3 /usr/bin/gnome-terminal --w
user01    5617  5615  00:00:00  /usr/bin/gnome-terminal.real --wait
user01    5622  5571  00:00:00  bash
user01    5629  5622  00:00:00  ps -eo user,pid,ppid,time,cmd
```

En utilisant les données de l’extrait ci-avant, répondre aux questions suivantes&nbsp;:

<div class="sl-steps" markdown>

1. Déterminer le nom de l’application associée au processus dont l’identifiant est 5468.

    //// html | div.reponse
    GIMP (commande `/snap/gimp/393/usr/bin/gimp`), le logiciel de retouche d’images.
    ////

1. Déterminer l’identifiant du processus qui a sollicité le processeur le plus longtemps.

    //// html | div.reponse
    Le processus 1770 (`gnome-shell`), avec 51 secondes de temps processeur (colonne `TIME`).
    ////

1. Déterminer l’identifiant du processus qui a le plus d’enfants.

    //// html | div.reponse
    Le processus **1611**&nbsp;: il est le parent (PPID) de 1752, 1770, 5564, 5571 et 5615, soit 5 enfants. Les autres en ont au plus 2.
    ////

1. Déterminer le nom du programme dont est issue la commande `ps`.

    //// html | div.reponse
    Le processus `ps` (PID 5629) a pour parent le processus 5622&nbsp;: c’est le shell **bash**.
    ////

1. Déterminer la succession des identifiants des processus qui ont permis de générer le processus associé à la ligne de commande `ps -eo user,pid,ppid,time,cmd` en partant du processus initial dont le PID est 1.

    //// html | div.reponse
    On remonte les PPID depuis 5629&nbsp;: 5629 → 5622 → 5571 → 1611 → 1. Dans l’ordre de création&nbsp;:

    **1 → 1611 → 5571 → 5622 → 5629**

    (`init` → `systemd --user` → `gnome-terminal-server` → `bash` → `ps`)
    ////

</div>

### Partie B&nbsp;: ordonnancement

Dans cet exercice, étant donné un instant initial noté $t_0 = 0$, on dit qu’un processus est caractérisé par&nbsp;:

* sa durée d’exécution, exprimée en unités de temps&nbsp;;
* son instant d’arrivée, défini à partir de $t_0$, correspondant à l’instant où le processus est créé par le système d’exploitation.

<div class="sl-steps" start="6" markdown>

1. Les trois états principaux d’un processus sont «&nbsp;prêt&nbsp;», «&nbsp;bloqué&nbsp;» et «&nbsp;élu&nbsp;». Donner la définition de chacun de ces trois états.

    //// html | div.reponse
    * **Prêt**&nbsp;: le processus pourrait s’exécuter, il attend que l’ordonnanceur lui attribue le processeur.
    * **Élu**&nbsp;: le processus est en cours d’exécution sur le processeur.
    * **Bloqué**&nbsp;: le processus attend un événement ou une ressource indisponible (lecture sur disque, saisie clavier…)&nbsp;; il ne peut pas s’exécuter tant que cette attente n’est pas terminée.
    ////

</div>

On considère un système d’exploitation qui utilise un ordonnancement par tourniquet pour gérer les processus. Dans cet ordonnancement, le processus élu dispose alors d’un temps donné prédéfini appelé quantum, et s’exécute&nbsp;:

* soit jusqu’à ce qu’il soit terminé (durée d’exécution restante inférieure ou égale au quantum),
* soit pendant la durée du quantum (il retourne ensuite à l’état «&nbsp;prêt&nbsp;» et réintègre la file d’attente de l’ordonnanceur en dernière position),
* soit jusqu’à ce qu’il se bloque de lui-même en raison d’une ressource indisponible.

<div class="sl-steps" start="7" markdown>

1. On s’intéresse à la situation suivante mettant en jeu trois processus avec un quantum fixé à 2 unités de temps.

    /// html | div.center-table
    | Nom du processus | Temps d’exécution | Instant d’arrivée |
    |:----------------:|:-----------------:|:-----------------:|
    | $P_1$            | 5                 | 0                 |
    | $P_2$            | 3                 | 1                 |
    | $P_3$            | 4                 | 5                 |
    ///

    Recopier et compléter le chronogramme d’exécution des processus.

    ![](assets/23-NSIJ1AN1-2.1.svg){ .center-img }

    //// html | div.reponse
    On suit la file d’attente (tête à gauche)&nbsp;:

    * de 0 à 2&nbsp;: $P_1$ (reste 3)&nbsp;; $P_2$ est arrivé à 1, file&nbsp;: $P_2$, $P_1$&nbsp;;
    * de 2 à 4&nbsp;: $P_2$ (reste 1)&nbsp;; file&nbsp;: $P_1$, $P_2$&nbsp;;
    * de 4 à 6&nbsp;: $P_1$ (reste 1)&nbsp;; $P_3$ arrive à 5, file&nbsp;: $P_2$, $P_3$, $P_1$&nbsp;;
    * de 6 à 7&nbsp;: $P_2$ (terminé)&nbsp;;
    * de 7 à 9&nbsp;: $P_3$ (reste 2)&nbsp;; file&nbsp;: $P_1$, $P_3$&nbsp;;
    * de 9 à 10&nbsp;: $P_1$ (terminé)&nbsp;;
    * de 10 à 12&nbsp;: $P_3$ (terminé).

    ![](assets/23-NSIJ1AN1-2.1C.svg){ .center-img }
    ////

</div>

### Partie C&nbsp;: logique booléenne

On donne ci-dessous les tables de vérité des opérateurs `NON`, `ET` et `OU`, dans lesquelles les variables `a` et `b` booléennes prennent les valeurs 0 pour `FAUX` et 1 pour `VRAI`.

<div class="center-table" markdown>

| a | NON a |
|:-:|:-----:|
| 0 | 1     |
| 1 | 0     |

</div>

/// caption
NON
///

<div class="center-table" markdown>

| a | b | a ET b | a OU b |
|:-:|:-:|:------:|:------:|
| 0 | 0 | 0      | 0      |
| 0 | 1 | 0      | 1      |
| 1 | 0 | 0      | 1      |
| 1 | 1 | 1      | 1      |

</div>

/// caption
ET et OU
///

<div class="sl-steps" start="8" markdown>

1. Déterminer la table de vérité de l’expression booléenne `NON (a ET b)`.

    //// html | div.reponse
    /// html | div.center-table
    | a | b | a ET b | NON (a ET b) |
    |:-:|:-:|:------:|:------------:|
    | 0 | 0 | 0      | 1            |
    | 0 | 1 | 0      | 1            |
    | 1 | 0 | 0      | 1            |
    | 1 | 1 | 1      | 0            |
    ///
    ////

1. À l’aide d’une deuxième table de vérité, justifier que&nbsp;: `NON(a ET b) = (NON a) OU (NON b)`

    //// html | div.reponse
    /// html | div.center-table
    | a | b | NON a | NON b | (NON a) OU (NON b) |
    |:-:|:-:|:-----:|:-----:|:------------------:|
    | 0 | 0 | 1     | 1     | 1                  |
    | 0 | 1 | 1     | 0     | 1                  |
    | 1 | 0 | 0     | 1     | 1                  |
    | 1 | 1 | 0     | 0     | 0                  |
    ///

    La dernière colonne est identique à celle de `NON (a ET b)` obtenue à la question précédente, pour toutes les valeurs de `a` et `b`&nbsp;: les deux expressions sont égales (c’est une des lois de De Morgan).
    ////

</div>


## Exercice 3 – Personnages de jeu vidéo

*Cet exercice porte sur la programmation orientée objet et sur les arbres. Il contient deux parties indépendantes.*

Lors de la création d’un jeu vidéo, un développeur décide d’utiliser la programmation orientée objet. Au cours de ce jeu, différents personnages vont s’affronter tour à tour. Pour cela, le développeur décide de créer une classe `Personnage`.

Un personnage est caractérisé par les données suivantes&nbsp;:

* `clan`&nbsp;: chaîne de caractères qui identifie le clan auquel le personnage appartient&nbsp;;
* `vie`&nbsp;: nombre entier qui représente le nombre de points de vie du personnage. Un personnage n’est plus actif dès que le nombre de points de vie devient inférieur ou égal à zéro&nbsp;;
* `force`&nbsp;: nombre entier qui représente le nombre de points de force.

Les personnages peuvent effectuer différentes actions&nbsp;: attaquer un ennemi, se défendre face à un ennemi, etc.

### Partie A&nbsp;: programmation orientée objet

<div class="sl-steps" markdown>

1. Recopier et compléter les lignes de code numérotées de 2 à 5&nbsp;:

    ```python linenums="1"
    class Personnage:
        def __init__(..., nom_clan, pts_vie, pts_force):
            ...clan = nom_clan
            ...vie = pts_vie
            ...force = pts_force

        def attaque(...):
            ...


        def defense(...):
            ...
    ```

    //// html | div.reponse
    ```python linenums="2"
        def __init__(self, nom_clan, pts_vie, pts_force):
            self.clan = nom_clan
            self.vie = pts_vie
            self.force = pts_force
    ```
    ////

1. Donner les attributs ainsi que les méthodes de cette classe.

    //// html | div.reponse
    * Attributs&nbsp;: `clan`, `vie` et `force`.
    * Méthodes&nbsp;: `__init__` (le constructeur), `attaque` et `defense`.
    ////

1. Écrire l’instruction qui permet d’instancier le personnage `luther` du clan `"Umbrella"` avec 100 points de vie et 15 points de force.

    //// html | div.reponse
    ```python
    luther = Personnage("Umbrella", 100, 15)
    ```
    ////

1. Écrire le code Python de la méthode `attaque` correspondant à la description suivante&nbsp;:

    * elle s’applique sur un personnage (l’attaquant) et prend en paramètre `autre_perso` (le personnage attaqué)&nbsp;;
    * elle abaisse le nombre de points de vie du personnage attaqué d’une valeur égale au nombre de points de force du personnage qui attaque&nbsp;;
    * elle renvoie 1 s’il reste des points de vie au personnage attaqué, 0 sinon.

    Exemple&nbsp;: si le personnage `luther` qui a 15 points de force attaque le personnage `rayleigh` qui a 120 points de vie alors l’appel `luther.attaque(rayleigh)` permet de mettre à jour le nombre de points de vie de `rayleigh`, soit $120 - 15 = 105$ points de vie. La méthode renvoie 1 dans ce cas puisqu’il reste des points de vie à `rayleigh`.

    //// html | div.reponse
    ```python linenums="7"
        def attaque(self, autre_perso):
            autre_perso.vie = autre_perso.vie - self.force
            if autre_perso.vie > 0:
                return 1
            else:
                return 0
    ```
    ////

1. Le développeur souhaite garder en mémoire toutes les actions réalisées par un personnage afin de pouvoir les annuler les unes après les autres et ainsi revenir à un état antérieur du personnage.

    Indiquer sans la justifier la structure de données la plus pertinente à utiliser pour garder en mémoire les différentes actions du personnage.

    //// html | div.reponse
    Une **pile**&nbsp;: la dernière action enregistrée est la première annulée.
    ////

</div>

### Partie B&nbsp;: arbres binaires de recherche

Dans cette partie&nbsp;:

* les arbres binaires de recherche ne peuvent pas contenir plusieurs fois la même clé&nbsp;;
* un arbre binaire de recherche limité à un nœud a une hauteur égale à 1&nbsp;;
* la taille d’un arbre est le nombre de nœuds de cet arbre&nbsp;;
* la valeur d’un nœud (aussi appelée clé) est&nbsp;:
    * strictement supérieure à celle des nœuds de son sous-arbre gauche,
    * strictement inférieure à celle des nœuds de son sous-arbre droit,
* la racine d’un arbre binaire est le seul nœud n’ayant pas de parent.

On dispose de l’interface suivante pour manipuler les arbres binaires de recherche&nbsp;:

<div class="center-table" markdown>

| Fonction        | Signature        | Description                                      |
|:---------------:|:----------------:|:------------------------------------------------:|
| `est_vide`      | arbre → booléen  | renvoie vrai si l’arbre est vide, faux sinon     |
| `gauche`        | arbre → arbre    | renvoie le sous-arbre gauche                     |
| `droit`         | arbre → arbre    | renvoie le sous-arbre droit                      |
| `valeur_racine` | arbre → valeur   | renvoie la valeur de la racine de l’arbre        |

</div>

<div class="sl-steps" start="6" markdown>

1. On considère l’arbre binaire de recherche ci-dessous&nbsp;:

    ![](assets/23-NSIJ1AN1-3.1.svg){ .center-img }

    **a)** Donner sans justification la hauteur et la taille de l’arbre.

    //// html | div.reponse
    Hauteur&nbsp;: 3. Taille&nbsp;: 6.
    ////

    **b)** On insère dans l’arbre binaire de recherche ci-avant la clé dont la valeur est 46. Représenter l’arbre obtenu après cette insertion.

    //// html | div.reponse
    $46 < 89$ → à gauche&nbsp;; $46 > 28$ → à droite&nbsp;; $46 < 65$ → fils gauche de 65.

    ![](assets/23-NSIJ1AN1-3.1C.svg){ .center-img }
    ////

1. On propose la fonction `parcours` ci-dessous, en langage Python&nbsp;:

    ```python linenums="1"
    def parcours(arbre):
        if not est_vide(arbre):
            parcours(gauche(arbre))
            print(valeur_racine(arbre))
            parcours(droit(arbre))
    ```

    **a)** Donner le nom de ce parcours.

    //// html | div.reponse
    C’est le parcours en profondeur **infixe** (sous-arbre gauche, racine, sous-arbre droit).
    ////

    **b)** En considérant l’arbre donné en exemple (sans l’ajout de la valeur 46), indiquer l’ordre dans lequel les valeurs des nœuds seront affichées.

    //// html | div.reponse
    11, 28, 65, 89, 214, 320 (l’ordre croissant, puisque c’est un arbre binaire de recherche).
    ////

1. Pour le jeu vidéo défini dans la partie A, on souhaite collecter l’équipement d’un personnage (vêtements, armes, nourriture, …) en utilisant un arbre binaire de recherche.

    Chaque type de matériel est identifié par un nombre entier. D’autre part, un personnage peut disposer d’un même matériel en plusieurs exemplaires&nbsp;; il peut par exemple posséder 12 flèches, toutes de même type (et possédant donc la même référence).

    Dans cette question, les clés sont des tableaux non dynamiques contenant deux informations&nbsp;:

    * un premier entier (la référence du matériel),
    * un deuxième entier (la quantité correspondante pour ce matériel).

    Le placement dans l’arbre binaire de recherche se fait en fonction de la référence du matériel (premier élément du tableau).

    L’arbre donné précédemment peut devenir par exemple&nbsp;:

    ![](assets/23-NSIJ1AN1-3.2.svg){ .center-img }

    Si `cle` vaut `[28, 3]`, alors `cle[0]` vaut 28 et `cle[1]` vaut 3.

    La fonction `recherche_dichotomique` prend en paramètre un arbre binaire de recherche et un entier (référence de matériel) et renvoie la quantité associée au matériel si celui-ci est présent dans l’arbre, -1 sinon.

    Recopier et compléter la fonction `recherche_dichotomique` suivante&nbsp;:

    ```python linenums="1"
    def recherche_dichotomique(arbre, ref_materiel):
        """
        Entrée : un arbre binaire de recherche dont les nœuds
                 sont des tableaux ;
                 un entier (la référence du matériel recherché).
        Sortie : un entier -1 si la référence du matériel
                 n'est pas présente dans l'arbre ou la quantité
                 si la référence est présente.
        """
        if est_vide(arbre):   #  référence absente de l'arbre
            return ...
        elif ref_materiel < valeur_racine(arbre)[...]:# recherche
            return ...                    # dans le sous-arbre gauche
        elif ref_materiel > valeur_racine(arbre)[...]:# recherche
            return ...                    # dans le sous-arbre droit
        else:
            # référence présente, on renvoie la quantité
            #correspondante
            return valeur_racine(arbre)[...]
    ```

    //// html | div.reponse
    ```python linenums="10" hl_lines="2-6 10"
        if est_vide(arbre):   #  référence absente de l'arbre
            return -1
        elif ref_materiel < valeur_racine(arbre)[0]:# recherche
            return recherche_dichotomique(gauche(arbre), ref_materiel)
        elif ref_materiel > valeur_racine(arbre)[0]:# recherche
            return recherche_dichotomique(droit(arbre), ref_materiel)
        else:
            # référence présente, on renvoie la quantité
            #correspondante
            return valeur_racine(arbre)[1]
    ```
    ////

</div>
