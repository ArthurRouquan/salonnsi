---
hide:
  - navigation
---

[:lucide-arrow-left: Retour aux sujets](../index.md#sujets-2023){ .retour }

# Sujet 2023 Nouvelle-Calédonie Jour 2

/// html | div.pdf-links
[:lucide-file-down: Sujet complet](../pdfs/23-NSIJ2NC1.pdf){ download="23-NSIJ2NC1.pdf" }
[:lucide-file-down: Exercice 1](../pdfs/23-NSIJ2NC1-1.pdf){ download="23-NSIJ2NC1-1.pdf" }
[:lucide-file-down: Exercice 2](../pdfs/23-NSIJ2NC1-2.pdf){ download="23-NSIJ2NC1-2.pdf" }
[:lucide-file-down: Exercice 3](../pdfs/23-NSIJ2NC1-3.pdf){ download="23-NSIJ2NC1-3.pdf" }
///


## Exercice 1 – Association de judo

*Dans cet exercice, on utilise le langage SQL (Structured Query Language).*

Une association sportive « JUDOKA » demande à ses bénévoles d’assurer une permanence téléphonique du lundi au vendredi de 8h à 12h et de 14h à 17h.

Le président de cette association charge le secrétaire de créer une base de données qui stockera des informations concernant les bénévoles de cette association.

Le secrétaire utilise un système de gestion de base de données relationnelles (SGBDR) pour créer une base de données.

<div class="sl-steps" markdown>

1. Le secrétaire utilise le code ci-dessous.

    * `Benevole` (<u>`idbenevole`</u>, `nom`, `prenom`, `rue`, `code_postal`, `ville`, `telephone`, `#idmission`)
    * `Mission` (<u>`idmission`</u>, `designation`)

    Les clés primaires sont soulignées et les clés étrangères sont précédées du caractère #.

    **a.** `idbenevole` est déclaré comme clé primaire de la table `Benevole`. Préciser son rôle.

    //// html | div.reponse
    Il identifie chaque bénévole de manière unique&nbsp;: deux enregistrements de `Benevole` ne peuvent pas avoir la même valeur de `idbenevole` (deux homonymes restent ainsi distingués).
    ////

    **b.** `idmission` est déclaré comme clé étrangère de la table `Benevole`. Préciser son rôle.

    //// html | div.reponse
    Il fait référence à la clé primaire `idmission` de la table `Mission`&nbsp;: il associe à chaque bénévole sa mission et garantit que cette mission existe dans la table `Mission` (intégrité référentielle).
    ////

2. Le secrétaire exécute la requête ci-dessous. Expliquer l’objectif de celle-ci.

    ```sql
    INSERT INTO Benevole
         (nom, prenom, rue, code_postal, ville, telephone, idmission)
    VALUES
         ('POHU', 'Dominique', '12 rue de la Frairie', '49000', 'Angers',
    '+336123456', 1)
         ('MOISY', 'Camille', '33 rue Maurice Bot', '49400', 'Cholet',
    '+337987654', 2) ;
    ```

    //// html | div.reponse
    Elle ajoute deux bénévoles à la table `Benevole`&nbsp;: Dominique POHU (mission 1) et Camille MOISY (mission 2). La clé `idbenevole` n’est pas fournie&nbsp;: elle est générée automatiquement par le SGBD (auto-incrément).

    (Pour être syntaxiquement correcte, la requête nécessite une virgule entre les deux n-uplets de valeurs.)
    ////

3. Les bénévoles réalisent une vente de calendriers au profit de l’association.

    Une table `Collecte` a été créée pour répertorier chaque année les ventes réalisées.

    `Collecte` (<u>`idcollecte`</u>, `#idbenevole`, `annee_ventes`, `montant`)

    * `idbenevole` fait référence à la table `Benevole`&nbsp;;
    * `annee_ventes` contient l’année lors de laquelle le bénévole apporte au trésorier sa collecte dont la valeur en euros est donnée par l’attribut `montant`. Il s’agit d’un nombre entier.

    **a.** Écrire une requête SQL permettant d’afficher l’extrait de la table `Collecte` avec les ventes réalisées en 2020.

    //// html | div.reponse
    ```sql
    SELECT * FROM Collecte WHERE annee_ventes = 2020;
    ```
    ////

    **b.** Écrire une requête SQL permettant d’afficher les noms et prénoms des bénévoles ayant apporté plus de 50 € de dons en 2020.

    //// html | div.reponse
    ```sql
    SELECT Benevole.nom, Benevole.prenom
    FROM Benevole
    JOIN Collecte ON Benevole.idbenevole = Collecte.idbenevole
    WHERE Collecte.annee_ventes = 2020 AND Collecte.montant > 50;
    ```
    ////

    **c.** Écrire une requête SQL permettant de modifier une erreur de saisie sur le montant des ventes en 2020 par la personne dont l’`idbenevole` est égal à 1. En effet, cette personne a collecté 300 € alors que le montant apparaissant dans la base est de 3 €.

    //// html | div.reponse
    ```sql
    UPDATE Collecte
    SET montant = 300
    WHERE idbenevole = 1 AND annee_ventes = 2020;
    ```
    ////

4. Le secrétaire a créé la table suivante afin de suivre l’activité des bénévoles.

    `Presence` (<u>`idpresence`</u>, `jour`, `nb_heures`)

    **a.** Le secrétaire exécute la requête suivante pour insérer un premier enregistrement dans la table&nbsp;:

    ```sql
    INSERT INTO Presence(idpresence, jour , nb_heures)
    VALUES ('11-02-2020', 2) ;
    ```

    Expliquer pourquoi cette requête échoue.

    //// html | div.reponse
    Trois attributs sont annoncés (`idpresence`, `jour`, `nb_heures`) mais seulement deux valeurs sont fournies&nbsp;: la valeur de la clé primaire `idpresence` manque. Il faut par exemple écrire `VALUES (1, '11-02-2020', 2)`.
    ////

    **b.** L’erreur de la question précédente a été corrigée. Le secrétaire exécute la requête suivante pour obtenir la liste des noms des bénévoles présents plus de 2 heures sur une journée&nbsp;:

    ```sql
    SELECT nom FROM Presence WHERE nb_heures > 2 ;
    ```

    Expliquer pourquoi cette requête échoue. Proposer une solution de correction.

    //// html | div.reponse
    La table `Presence` ne possède pas d’attribut `nom`, et elle n’est même pas reliée aux bénévoles&nbsp;: on ne sait pas qui était présent.

    Il faut ajouter une clé étrangère `idbenevole` à la relation&nbsp;: `Presence` (<u>`idpresence`</u>, `#idbenevole`, `jour`, `nb_heures`), puis faire une jointure&nbsp;:

    ```sql
    SELECT Benevole.nom
    FROM Presence
    JOIN Benevole ON Presence.idbenevole = Benevole.idbenevole
    WHERE Presence.nb_heures > 2;
    ```
    ////

</div>


## Exercice 2 – Palindromes et spécification

*Tous les programmes de cet exercice seront écrits en langage Python.*

<div class="sl-steps" markdown>

1. Un mot est un palindrome lorsqu’il s’écrit de la même façon à l’endroit et à l’envers.

    Exemples&nbsp;: radar, abcdcba, kayak, laval, non, ressasser, elle.

    Soit la fonction ci-dessous appelée `palindrome`.

    ```python
    def palindrome(mot):
        n=len(mot)
        est_palindrome=True
        for k in range(n//2):
            if mot[k]!=mot[n-k-1]:
                est_palindrome=False
        return est_palindrome
    ```

    **a.** Écrire les spécifications, sous la forme d’une chaîne de documentation (docstring), de cette fonction. Cette documentation précisera l’entrée et son type, la sortie et son type, le rôle de cette fonction.

    //// html | div.reponse
    ```python
    def palindrome(mot):
        """Teste si mot est un palindrome.
        Entrée : mot (str), le mot à tester
        Sortie : (bool) True si mot se lit de la même façon
                 dans les deux sens, False sinon
        """
    ```
    ////

    **b.** Indiquer sans justification la complexité en temps de calcul de cet algorithme pour un mot de longueur n.

    Remarque&nbsp;: on ne comptera que les comparaisons de caractères.

    //// html | div.reponse
    La boucle effectue n//2 comparaisons&nbsp;: la complexité est **linéaire**, en O(n).
    ////

    **c.** Indiquer ce qu’est une fonction récursive.

    //// html | div.reponse
    C’est une fonction qui s’appelle elle-même dans sa propre définition (avec un ou plusieurs cas de base qui arrêtent les appels).
    ////

    **d.** Écrire et compléter, sur la copie, les lignes 2, 4 et 5 de la fonction récursive appelée `palindrome_recursive`, qui prend en paramètre un mot et qui teste si ce mot est un palindrome.

    ```python linenums="1"
    def palindrome_recursive(mot):
        if len(mot)<=…………………:
            return True
        if mot[0]!=mot[………………]:
            return ……………
        return palindrome_recursive(mot[1:len(mot)-1])
    ```

    Remarque&nbsp;: l’expression `chaine[debut:fin]` donne la sous-chaîne comportant les caractères de l’indice `debut` inclus à l’indice `fin` exclu.

    //// html | div.reponse
    ```python linenums="1"
    def palindrome_recursive(mot):
        if len(mot)<=1:
            return True
        if mot[0]!=mot[len(mot)-1]:
            return False
        return palindrome_recursive(mot[1:len(mot)-1])
    ```
    ////

2. On s’intéresse à une version simplifiée du jeu télévisé Motus. Le jeu repose sur la recherche de mots d’un nombre fixé de lettres. Un candidat propose un mot et doit l’épeler. Le mot doit être correctement orthographié, sinon il est refusé.

    On s’intéresse uniquement aux lettres bien placées. Un mot mystère est défini au préalable. Sa première lettre est donnée et ses lettres restantes signalées par des tirets. Le programme invite alors le candidat à saisir un mot.

    Par exemple&nbsp;:

    * Le mot mystère est MOMIE.
    * Le programme va d’abord afficher « M---- ».
    * Le candidat est ainsi invité à chercher un mot de cinq lettres commençant par M.
    * Le candidat propose le mot MINCE.

    Les lettres M et E sont bien placées dans le mot à deviner MOMIE, la console affiche M---E.

    **a.** Écrire la fonction `test_mot` qui prend en paramètres le mot à deviner en majuscules et un mot proposé en majuscules par le joueur. Cette fonction renvoie le mot formé des lettres correctement placées et de tirets ailleurs comme dans l’exemple ci-dessus. On suppose que le mot proposé par le joueur a le bon nombre de lettres.

    Par exemple&nbsp;:

    ```pycon
    >>> test_mot('MOMIE','MINCE')
    'M---E'
    ```

    //// html | div.reponse
    ```python
    def test_mot(mot, proposition):
        resultat = ''
        for i in range(len(mot)):
            if mot[i] == proposition[i]:
                resultat = resultat + mot[i]
            else:
                resultat = resultat + '-'
        return resultat
    ```
    ////

    **b.** On a rédigé un programme `jeu_motus` qui prend en paramètre le mot à deviner et qui&nbsp;:

    * affiche la première lettre du mot à deviner suivie de tirets&nbsp;;
    * affiche la phrase « donner votre proposition&nbsp;: » qui invite le candidat à entrer une proposition&nbsp;;
    * affiche les lettres bien placées et des tirets ailleurs&nbsp;;
    * recommence jusqu’à ce que le candidat ait gagné ou qu’il ait atteint le nombre maximal d’essais autorisés, ce nombre maximal étant égal au nombre de lettres du mot&nbsp;;
    * affiche le message « Félicitations » si le candidat a gagné&nbsp;;
    * donne le mot mystère si le candidat a perdu.

    Par exemple, on souhaite obtenir les affichages suivants&nbsp;:

    ```pycon
    >>> jeu_motus('MOTUS')
    M----
    donner votre proposition : MATIN
    M-T--
    donner votre proposition : MATHS
    M-T-S
    donner votre proposition : MOTOS
    MOT-S
    donner votre proposition : MOTUS
    Félicitations, vous avez gagné en 4 coups.
    ```

    Expliquer pourquoi le programme suivant ne donne pas toujours le résultat attendu.

    ```python
    def jeu_motus(mot):
        n=len(mot)
        nb_coups=0
        gagne=False
        print(mot[0]+'-'*(n-1))
        while nb_coups<n and gagne==False:
           mot_joueur=input('donner votre proposition : ')
           if mot_joueur==mot:
               gagne=True
           else:
               print(test_mot(mot, mot_joueur))
        if gagne:
           print('Félicitations, vous avez gagné en ', nb_coups, 'coups.')
        else:
           print('perdu, il fallait trouver : ',mot)
    ```

    //// html | div.reponse
    La variable `nb_coups` n’est jamais incrémentée&nbsp;: elle reste à 0. La condition `nb_coups<n` est donc toujours vraie et le jeu ne s’arrête que si le candidat trouve le mot (le nombre d’essais n’est pas limité et le message « perdu » n’est jamais affiché). De plus, en cas de victoire, le programme annonce « gagné en 0 coups ».

    Il faut ajouter `nb_coups = nb_coups + 1` dans la boucle, juste après la saisie du mot.
    ////

</div>


## Exercice 3 – Guichets de concert

<div class="sl-steps" markdown>

1. Pour la réservation de billets à un concert, deux guichets utilisent une même variable `compteur` comptabilisant le nombre de places restantes. Celle-ci est stockée dans une mémoire partagée par les deux guichets. À chaque fois qu’un billet est délivré, la variable `compteur` diminue de 1.

    Deux processus P1 et P2 associés à chacun des guichets accèdent en concurrence à la variable `compteur`.

    Le déroulement de l’exécution des processus s’organise comme ci-dessous (du haut vers le bas). Des variables `compteur1` et `compteur2` sont spécifiques respectivement aux processus P1 et P2.

    /// html | div.center-table
    | | Processus P1 | Processus P2 |
    |:--|:--|:--|
    | Intervalle de temps 1 | `compteur1 ← compteur` | |
    | Intervalle de temps 2 | | `compteur2 ← compteur`<br>`compteur2 ← compteur2 – 1`<br>`compteur ← compteur2` |
    | Intervalle de temps 3 | `compteur1 ← compteur1 – 1`<br>`compteur ← compteur1` | |
    ///

    ![](assets/23-NSIJ2NC1-3.1.svg){ .center-img }
    /// caption
    Figure 1
    ///

    La valeur initiale de la variable `compteur` est 100 (en base 10).

    **a.** Montrer que la valeur de la variable `compteur` après l’intervalle de temps 3 est égale à 99.

    //// html | div.reponse
    * Intervalle 1&nbsp;: `compteur1` prend la valeur 100.
    * Intervalle 2&nbsp;: `compteur2` prend la valeur 100, puis 99&nbsp;; `compteur` vaut 99.
    * Intervalle 3&nbsp;: `compteur1` passe de 100 (valeur lue avant la modification par P2) à 99&nbsp;; `compteur` reçoit 99.

    Deux billets ont été vendus mais `compteur` vaut 99&nbsp;: la mise à jour de P2 a été écrasée.
    ////

    **b.** Modifier l’ordonnancement des processus pour, qu’à la fin, la valeur de la variable `compteur` soit égale à 98.

    //// html | div.reponse
    Il suffit que P1 effectue ses trois instructions sans être interrompu, puis P2 (ou l’inverse)&nbsp;:

    /// html | div.center-table
    | | Processus P1 | Processus P2 |
    |:--|:--|:--|
    | Intervalle de temps 1 | `compteur1 ← compteur`<br>`compteur1 ← compteur1 – 1`<br>`compteur ← compteur1` | |
    | Intervalle de temps 2 | | `compteur2 ← compteur`<br>`compteur2 ← compteur2 – 1`<br>`compteur ← compteur2` |
    ///

    ![](assets/23-NSIJ2NC1-3.1C.svg){ .center-img }

    P1 fait passer `compteur` de 100 à 99, puis P2 lit 99 et écrit 98.
    ////

2. Une autre solution est envisagée.

    La mémoire partagée est alors gérée par un jeton (appelé aussi sémaphore ou drapeau) de type exclusion mutuelle qui autorise ou non son accès. Ce jeton sera nommé `mutex`.

    La classe `Jeton` contient les attributs et les méthodes suivants. Le jeton `mutex` est donc créé comme une instance de la classe `Jeton`.

    /// html | div.center-table
    | Nom de la classe | `Jeton` | |
    |:--|:--|:--|
    | Attributs | `id` | identifiant |
    | | `état` | jeton&nbsp;: libre ou occupé |
    | | ... | |
    | Méthodes | `verrouillage()` | prise du jeton dès qu’il est libre |
    | | `déverrouillage()` | libération du jeton |
    | | ... | |
    ///

    L’algorithme des processus est donné ci-dessous (du haut vers le bas).

    /// html | div.center-table
    | Processus P1 | Processus P2 |
    |:--|:--|
    | `mutex.verrouillage()` | `mutex.verrouillage()` |
    | `compteur1 ← compteur` | `compteur2 ← compteur` |
    | `compteur1 ← compteur1 – 1` | `compteur2 ← compteur2 – 1` |
    | `compteur ← compteur1` | `compteur ← compteur2` |
    | `mutex.deverrouillage()` | `mutex.deverrouillage()` |
    ///

    **a.** Justifier que cette nouvelle solution permet à la variable `compteur` de comptabiliser correctement le nombre de places restantes.

    //// html | div.reponse
    Le processus qui prend le jeton en premier exécute seul ses trois instructions (lecture, décrémentation, écriture)&nbsp;: l’autre processus, bloqué sur `verrouillage()` tant que le jeton est occupé, ne peut ni lire ni modifier `compteur` pendant ce temps. Les deux séquences ne peuvent donc plus s’entremêler&nbsp;: le second processus lit toujours la valeur déjà mise à jour par le premier, et chaque billet vendu fait bien diminuer `compteur` de 1.
    ////

    **b.** Proposer un algorithme identique pour les processus P1 et P2 produisant le même résultat.

    //// html | div.reponse
    ```
    mutex.verrouillage()
    compteur ← compteur – 1
    mutex.deverrouillage()
    ```

    (On peut aussi garder une variable locale&nbsp;: `c ← compteur`, `c ← c – 1`, `compteur ← c`, entre le verrouillage et le déverrouillage.)
    ////

3. Pour l’organisation du concert, l’administrateur crée des guichets avec des priorités d’attribution. Quatre processus P1, P2, P3, P4 sont associés aux quatre guichets et exécutent chacun l’algorithme de la question 2 b. L’ordonnancement choisi est un ordonnancement avec priorité, sans un nouveau calcul de la priorité.

    L’allocation du processeur par tranche (quantum) de temps est de 15 ms. Le quantum est insécable (c’est-à-dire qui ne peut pas être découpé).

    Le détail des processus est donné ci-dessous avec des priorités allant de 0 définissant une priorité haute à 20 définissant une priorité basse.

    /// html | div.center-table
    | processus | priorité | Date arrivée sur le processeur | Durée service |
    |:--:|:--:|:--:|:--:|
    | P1 | 5 | 30 ms | 30 ms |
    | P2 | 5 | 15 ms | 30 ms |
    | P3 | 8 | 15 ms | 30 ms |
    | P4 | 20 | 15 ms | 30 ms |
    ///

    Compléter le diagramme sur le document réponse, à l’image de la figure 1 de la question 1. Les flèches indiquent la date d’arrivée des processus P1 à P4.

    ![](assets/23-NSIJ2NC1-3.2.svg){ .center-img }

    //// html | div.reponse
    * À 15 ms, P2, P3 et P4 arrivent&nbsp;: P2 est le plus prioritaire (5), il s’exécute de 15 à 30 ms.
    * À 30 ms, P1 arrive avec la même priorité que P2&nbsp;; P2, arrivé avant, poursuit de 30 à 45 ms et se termine.
    * P1 s’exécute de 45 à 75 ms, puis P3 (priorité 8) de 75 à 105 ms, enfin P4 (priorité 20) de 105 à 135 ms.

    ![](assets/23-NSIJ2NC1-3.2C.svg){ .center-img }

    Si l’on fait alterner les processus de même priorité à chaque quantum, on obtient P2 (15–30), P1 (30–45), P2 (45–60), P1 (60–75), puis la même fin pour P3 et P4.
    ////

</div>
