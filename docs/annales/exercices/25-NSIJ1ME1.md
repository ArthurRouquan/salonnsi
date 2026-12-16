---
hide:
  - navigation
---

[:lucide-arrow-left: Retour aux sujets](../index.md#sujets-2025){ .retour }

# Sujet 2025 Métropole Jour 1

/// html | div.pdf-links
[:lucide-file-down: Sujet complet](../pdfs/25-NSIJ1ME1.pdf){ download="25-NSIJ1ME1.pdf" }
[:lucide-file-down: Exercice 1](../pdfs/25-NSIJ1ME1-1.pdf){ download="25-NSIJ1ME1-1.pdf" }
[:lucide-file-down: Exercice 2](../pdfs/25-NSIJ1ME1-2.pdf){ download="25-NSIJ1ME1-2.pdf" }
[:lucide-file-down: Exercice 3](../pdfs/25-NSIJ1ME1-3.pdf){ download="25-NSIJ1ME1-3.pdf" }
///


## Exercice 1 – Collection de guitares

*Cet exercice porte sur les bases de données relationnelles et les requêtes SQL.*

Dans cet exercice, on pourra utiliser les clauses du langage SQL pour&nbsp;:

* construire des requêtes d’interrogation à l’aide de `#!sql SELECT`, `#!sql FROM`, `#!sql WHERE` (avec les opérateurs logiques `#!sql AND`, `#!sql OR`), `#!sql JOIN ... ON`&nbsp;;
* construire des requêtes d’insertion et de mise à jour à l’aide de `#!sql UPDATE`, `#!sql INSERT`, `#!sql DELETE`&nbsp;;
* affiner les recherches à l’aide de `#!sql DISTINCT`, `#!sql ORDER BY`.

Dans un schéma relationnel, on utilisera les conventions suivantes&nbsp;:

* la clé primaire d’une relation est définie par son attribut souligné&nbsp;;
* les attributs précédés de # sont les clés étrangères.

Le guitariste Slash possède une incroyable collection de guitares. Maud est une grande fan de Slash. Elle décide de faire un inventaire de la collection de guitares sous la forme d’une base de données relationnelle.

### Partie A

Dans cette partie, Maud utilise la relation suivante&nbsp;:

> inventaire (<u>id</u>, marque, modele, annee, num_ser, prix)

`num_ser` représente le numéro de série d’une guitare. Il est unique pour chaque guitare d’une même marque. Le prix est en euro.

Voici un extrait de la table `inventaire`.

<div class="center-table" markdown>
| id | marque | modele | annee | num_ser | prix |
|:---:|:---:|:---:|:---:|:---:|:---:|
| 1 | Gibson | Les Paul Goldtop | 1956 | @70562 | 100000 |
| 2 | Gibson | Les Paul Goldtop | 1988 | 81738349 | 20000 |
| 3 | Gibson | Les Paul Standard | 1959 | @90663 | 250000 |
| 4 | Gibson | Les Paul Standard | 1987 | 81757532 | 25000 |
| 5 | Fender | Telecaster | 1952 | 000230 | 150000 |
| 6 | Fender | Telecaster | 1965 | 81345673 | 10000 |
| 7 | Fender | Stratocaster | 1956 | 001359 | 200000 |
| 8 | Fender | Stratocaster | 1965 | 81757532 | 15000 |
</div>
/// caption
Table `inventaire`
///

<div class="sl-steps" markdown>

1. Expliquer pourquoi l’attribut `num_ser` ne peut pas être une clé primaire de la relation `inventaire`.

    //// html | div.reponse
    Le numéro de série n’est unique que pour une même marque&nbsp;: deux guitares de marques différentes peuvent avoir le même. C’est le cas dans l’extrait&nbsp;: les guitares 4 (Gibson) et 8 (Fender) ont toutes deux le numéro 81757532. Or une clé primaire doit identifier chaque ligne de manière unique.
    ////

2. Donner, sous forme de tableau, le résultat de la requête suivante appliquée à l’extrait de table précédent.

    ```sql
    SELECT marque, modele
    FROM inventaire
    WHERE annee = 1956
    ```

    //// html | div.reponse
    /// html | div.center-table
    | marque | modele |
    |:---:|:---:|
    | Gibson | Les Paul Goldtop |
    | Fender | Stratocaster |
    ///
    ////

3. Écrire une requête SQL permettant d’obtenir toutes les années du modèle Les Paul Standard dans la collection.

    //// html | div.reponse
    ```sql
    SELECT annee FROM inventaire WHERE modele = 'Les Paul Standard';
    ```
    ////

4. Écrire une requête SQL permettant d’obtenir tous les modèles de guitares de la marque Gibson par ordre croissant de l’année dans la collection.

    //// html | div.reponse
    ```sql
    SELECT modele FROM inventaire
    WHERE marque = 'Gibson'
    ORDER BY annee;
    ```
    ////

5. Maud a fait une erreur de saisie pour la guitare d’identifiant `id=1`. L’année est en réalité 1957. Écrire une requête SQL permettant de corriger cette erreur de saisie.

    //// html | div.reponse
    ```sql
    UPDATE inventaire SET annee = 1957 WHERE id = 1;
    ```
    ////

</div>

### Partie B

Maud change de représentation pour l’inventaire de la collection. Dans cette partie, Maud utilise maintenant les trois relations suivantes&nbsp;:

> marque (<u>id</u>, nom)
>
> modele (<u>id</u>, nom, #id_marque)
>
> guitare (<u>id</u>, #id_modele, annee, num_ser, prix)

Dans la relation `modele`, `#id_marque` est une clé étrangère reliée à la clé primaire `id` de la relation `marque`. Dans la relation `guitare`, `#id_modele` est une clé étrangère reliée à la clé primaire `id` de la relation `modele`.

Voici des extraits des trois tables `marque`, `modele`, `guitare`.

<div class="center-table" markdown>
| id | nom |
|:---:|:---:|
| 1 | Gibson |
| 2 | Fender |
</div>
/// caption
Table `marque`
///

<div class="center-table" markdown>
| id | nom | id_marque |
|:---:|:---:|:---:|
| 1 | Les Paul Goldtop | 1 |
| 2 | Les Paul Standard | 1 |
| 3 | Telecaster | 2 |
| 4 | Stratocaster | 2 |
</div>
/// caption
Table `modele`
///

<div class="center-table" markdown>
| id | id_modele | annee | num_ser | prix |
|:---:|:---:|:---:|:---:|:---:|
| 1 | 1 | 1956 | @70562 | 100000 |
| 2 | 1 | 1988 | 81738349 | 20000 |
| 3 | 2 | 1959 | @90663 | 250000 |
| 4 | 2 | 1987 | 81757532 | 25000 |
| 5 | 3 | 1952 | 000230 | 150000 |
| 6 | 3 | 1965 | 81345673 | 10000 |
| 7 | 4 | 1956 | 001359 | 200000 |
| 8 | 4 | 1965 | 81757532 | 15000 |
</div>
/// caption
Table `guitare`
///

<div class="sl-steps" start="6" markdown>

6. Expliquer brièvement, en justifiant, dans quel ordre les trois tables doivent être créées.

    //// html | div.reponse
    D’abord `marque`, puis `modele`, puis `guitare`. Une clé étrangère doit référencer une table qui existe déjà&nbsp;: `modele` référence `marque` et `guitare` référence `modele`.
    ////

7. Écrire une requête SQL permettant d’obtenir le numéro de série et l’année de toutes les guitares Les Paul Standard de la collection.

    //// html | div.reponse
    ```sql
    SELECT guitare.num_ser, guitare.annee
    FROM guitare
    JOIN modele ON modele.id = guitare.id_modele
    WHERE modele.nom = 'Les Paul Standard';
    ```
    ////

</div>

Maud vient d’apprendre que Slash a fait cadeau d’une de ses guitares à un ami. Elle doit donc la retirer de sa base de données.

<div class="sl-steps" start="8" markdown>

8. Écrire une requête SQL permettant de retirer de la collection la guitare d’identifiant `id=3`.

    //// html | div.reponse
    ```sql
    DELETE FROM guitare WHERE id = 3;
    ```
    ////

</div>

Slash a aussi acheté une guitare d’une marque qu’il n’avait pas encore dans sa collection. Maud décide de la rajouter.

<div class="sl-steps" start="9" markdown>

9. Écrire l’ensemble des requêtes SQL permettant d’ajouter la guitare suivante&nbsp;:

    * marque&nbsp;: BC Rich&nbsp;;
    * modèle&nbsp;: Mockingbird&nbsp;;
    * année&nbsp;: 1992&nbsp;;
    * numéro de série&nbsp;: 92R&nbsp;;
    * prix&nbsp;: 5000.

    On supposera que l’on peut attribuer la valeur 3 pour l’attribut `id` dans la table `marque` pour la marque BC Rich, que l’on peut attribuer la valeur 5 pour l’attribut `id` dans la table `modele` pour le modèle Mockingbird et que l’on peut attribuer la valeur 9 pour l’attribut `id` dans la table `guitare` pour cette guitare.

    //// html | div.reponse
    Dans l’ordre imposé par les clés étrangères&nbsp;:

    ```sql
    INSERT INTO marque VALUES (3, 'BC Rich');
    INSERT INTO modele VALUES (5, 'Mockingbird', 3);
    INSERT INTO guitare VALUES (9, 5, 1992, '92R', 5000);
    ```
    ////

</div>

Maud souhaite connaître la valeur totale des modèles Stratocaster de la collection. Son ami David lui conseille de regarder la fonction `#!sql SUM`. La syntaxe pour utiliser cette fonction SQL peut être similaire à celle-ci&nbsp;:

```sql
SELECT SUM(nom_colonne)
FROM tab
```

Cette requête SQL permet de calculer la somme des valeurs contenues dans la colonne `nom_colonne` de la table `tab`.

<div class="sl-steps" start="10" markdown>

10. Écrire une requête SQL permettant de calculer la valeur totale des modèles Stratocaster de la collection de Slash.

    //// html | div.reponse
    ```sql
    SELECT SUM(guitare.prix)
    FROM guitare
    JOIN modele ON modele.id = guitare.id_modele
    WHERE modele.nom = 'Stratocaster';
    ```

    Sur l’extrait&nbsp;: 200000 + 15000 = 215000.
    ////

</div>

## Exercice 2 – Liste de tâches d’Alice

*Cet exercice porte sur l’algorithmique, les structures de données, et la gestion de processus.*

On cherche à créer une application de type liste de tâches à faire pour aider Alice à planifier sa journée. Pour cela Alice saisit les informations concernant chacune des tâches qu’elle doit effectuer&nbsp;: elle indique un nom pour la tâche, ainsi que la durée qu’elle estime nécessaire afin de la réaliser. On représente une tâche saisie par Alice à l’aide d’un objet de type `Tache`, muni de quatre attributs&nbsp;:

* le `numero` de la tâche, saisi par Alice&nbsp;;
* le `nom` de la tâche, saisi par Alice&nbsp;;
* la `duree` (un entier exprimé en minute) nécessaire à la réalisation de la tâche saisie par Alice&nbsp;;
* la `duree_restante` (un entier exprimé en minute) avant la fin de la tâche. Cet attribut sera initialisé avec la durée totale nécessaire à la réalisation de la tâche.

Avancer de `n` minutes (`n` entier positif) dans une tâche consiste à diminuer de `n` la durée restante de cette tâche. Une tâche est terminée si la durée restante est négative ou nulle.

Lors de la phase de planification de ses tâches (aucune d’entre elles n’est commencée), Alice liste les tâches suivantes qui doivent être effectuées&nbsp;:

<div class="center-table" markdown>
| Numéro | Nom | Durée | Durée restante |
|:---:|:---|:---:|:---:|
| 1 | Répondre aux e-mails | 45 | 45 |
| 2 | Ranger ma chambre | 60 | 60 |
| 3 | Réviser la NSI | 90 | 90 |
| 4 | S’entraîner aux échecs | 30 | 30 |
| 5 | Apprendre le vocabulaire de chinois | 30 | 30 |
| 6 | Lire Fondation | 60 | 60 |
| 7 | Écrire ma lettre au Père Noël | 20 | 20 |
</div>

On dispose de la classe `Tache` ci-dessous pour représenter les tâches&nbsp;:

```python linenums="1"
class Tache:
    def __init__(self, numero, nom, duree):
        self.numero = numero
        self.nom = nom
        self.duree_initiale = duree
        self.duree_restante = duree

    def __repr__(self):
        return '<t'+str(self.numero)+'>'
```

<div class="sl-steps" markdown>

1. Donner le code Python qui permet d’instancier deux variables `tache1` et `tache2` représentant les tâches&nbsp;:

    * tâche numéro 1&nbsp;: Répondre aux e-mails. Durée estimée&nbsp;: 45 minutes.
    * tâche numéro 2&nbsp;: Ranger ma chambre. Durée estimée&nbsp;: 60 minutes.

    //// html | div.reponse
    ```python
    tache1 = Tache(1, "Répondre aux e-mails", 45)
    tache2 = Tache(2, "Ranger ma chambre", 60)
    ```
    ////

</div>

On supposera dans la suite que les variables `tache1`, `tache2`, …, `tache7` représentent les tâches établies par Alice lors de la phase de planification.

La méthode `__repr__` renvoie une représentation de l’instance sous forme d’une chaîne de caractères. La fonction `print` utilise cette méthode. Ainsi on a&nbsp;:

```pycon
>>> print(tache1)
<t1>
```

<div class="sl-steps" start="2" markdown>

2. Recopier et compléter le code de la méthode `avancer` de la classe `Tache` qui permet d’avancer la tâche `self` de `n` minutes.

    ```python linenums="1"
    def avancer(self, n):
        ...
    ```

    //// html | div.reponse
    ```python linenums="1"
    def avancer(self, n):
        self.duree_restante = self.duree_restante - n
    ```
    ////

3. Recopier et compléter le code de la méthode `est_terminee` de la classe `Tache` qui renvoie `#!py True` si la tâche est terminée, ou `#!py False` sinon.

    ```python linenums="1"
    def est_terminee(self):
        ...
    ```

    //// html | div.reponse
    ```python linenums="1"
    def est_terminee(self):
        return self.duree_restante <= 0
    ```
    ////

</div>

Afin d’aider Alice à planifier sa journée, on lui propose d’associer à chacune des tâches une priorité. La priorité d’une tâche est représentée par un entier de la manière suivante&nbsp;: 1 est la priorité minimale et, plus le nombre est grand, plus la tâche associée est prioritaire.

Pour stocker toutes les tâches à effectuer, on utilise une file, dans laquelle les éléments sont des tuples `(tache, priorite)`. Les éléments stockés dans la file doivent respecter les deux conditions ci-après.

* **Condition 1&nbsp;:** les éléments sont rangés par ordre décroissant de priorité. L’élément de priorité maximale se trouve au début de la file, l’élément le moins prioritaire se trouve à la fin de la file.
* **Condition 2&nbsp;:** parmi les éléments de même priorité, les éléments sont rangés dans l’ordre dans lequel ils ont été insérés dans la file. Ainsi, le premier élément de priorité $p$ inséré se trouve devant les éléments de même priorité $p$ insérés plus tard.

Par exemple, si la file de tâches `f` est la file&nbsp;:

```text
[début] (<t3>, 4) (<t1>, 3) (<t2>, 3) (<t4>, 1) (<t5>, 1) [fin]
```

Cela signifie que&nbsp;:

* la tâche de priorité maximale est la tâche numéro 3&nbsp;;
* les deux tâches à exécuter en priorité après la tâche numéro 3 sont les tâches numéro 1 et numéro 2. La tâche numéro 1 a été ajoutée à la file des tâches à traiter avant la tâche numéro 2&nbsp;;
* il n’y a pas de tâche de priorité 2&nbsp;;
* les tâches les moins prioritaires de la file sont les tâches numéro 4 et numéro 5. La tâche numéro 4 a été ajoutée avant la tâche numéro 5.

<div class="sl-steps" start="4" markdown>

4. Représenter l’état de la file `f` lorsqu’on lui ajoute successivement la tâche numéro 6 avec la priorité 2, puis la tâche numéro 7 avec la priorité 4 en respectant les conditions 1 et 2 décrites ci-dessus.

    //// html | div.reponse
    Après l’ajout de la tâche 6 (entre les priorités 3 et 1)&nbsp;:

    ```text
    [début] (<t3>, 4) (<t1>, 3) (<t2>, 3) (<t6>, 2) (<t4>, 1) (<t5>, 1) [fin]
    ```

    Après l’ajout de la tâche 7 (après la tâche 3, de même priorité mais insérée avant)&nbsp;:

    ```text
    [début] (<t3>, 4) (<t7>, 4) (<t1>, 3) (<t2>, 3) (<t6>, 2) (<t4>, 1) (<t5>, 1) [fin]
    ```
    ////

</div>

On suppose déjà définies les méthodes suivantes pour la classe `File`&nbsp;:

* `File()`&nbsp;: crée et renvoie un objet de type `File`, vide.
* `enfiler(self, e)`&nbsp;: ajoute l’élément `e` à la fin de la file `f`.
* `defiler(self)`&nbsp;: renvoie, en le supprimant de la file, le premier élément de la file si cela est possible.
* `examiner(self)`&nbsp;: renvoie, sans le supprimer de la file, le premier élément de la file si cela est possible.
* `est_vide(self)`&nbsp;: renvoie `#!py True` si la file est vide, ou `#!py False` sinon.

<div class="sl-steps" start="5" markdown>

5. En repartant de la file `f` suivante&nbsp;:

    ```text
    [début] (<t3>, 4) (<t1>, 3) (<t2>, 3) (<t4>, 1) (<t5>, 1) [fin]
    ```

    donner la valeur de `f.defiler()[0]`, et représenter le contenu de la file `f` après l’exécution de cette instruction.

    //// html | div.reponse
    `f.defiler()` renvoie le tuple `(<t3>, 4)`, dont l’élément d’indice 0 est la tâche `<t3>`. Ce tuple est retiré de la file&nbsp;:

    ```text
    [début] (<t1>, 3) (<t2>, 3) (<t4>, 1) (<t5>, 1) [fin]
    ```
    ////

6. En repartant de la file `f` suivante&nbsp;:

    ```text
    [début] (<t3>, 4) (<t1>, 3) (<t2>, 3) (<t4>, 1) (<t5>, 1) [fin]
    ```

    donner la valeur de `f.examiner()[1]`, et représenter le contenu de la file `f` après l’exécution de cette instruction.

    //// html | div.reponse
    `f.examiner()` renvoie `(<t3>, 4)` sans le retirer&nbsp;: la valeur est la priorité **4** et la file est inchangée&nbsp;:

    ```text
    [début] (<t3>, 4) (<t1>, 3) (<t2>, 3) (<t4>, 1) (<t5>, 1) [fin]
    ```
    ////

</div>

On souhaite écrire une fonction `ajouter_file_prio` qui prend en paramètres&nbsp;:

* une file `f` dont les éléments sont des tuples `(tache, priorite)` respectant les deux conditions de l’énoncé&nbsp;;
* une tâche `t`&nbsp;;
* la priorité `p` de la tâche `t`&nbsp;;

et qui ajoute le tuple `(t, p)` à la bonne position dans la file `f`.

On utilise une file auxiliaire `f_aux` que l’on remplit en défilant les éléments en début de file `f` tant que la priorité du premier élément de la file est supérieure ou égale à `p`. Puis on enfile l’élément `(t, p)` dans la file auxiliaire. On défile ensuite tous les éléments restants de `f` dans `f_aux` et enfin on enfile dans `f` tous les éléments de `f_aux`.

<div class="sl-steps" start="7" markdown>

7. Recopier et compléter le code de la fonction `ajouter_file_prio`.

    ```python linenums="1"
    def ajouter_file_prio(f, t, p):
        f_aux = File()
        while ...:
            ...
        ...enfiler(...)
        while not ...:
            ...
        while not ...:
            ...
    ```

    //// html | div.reponse
    ```python linenums="1"
    def ajouter_file_prio(f, t, p):
        f_aux = File()
        while not f.est_vide() and f.examiner()[1] >= p:
            f_aux.enfiler(f.defiler())
        f_aux.enfiler((t, p))
        while not f.est_vide():
            f_aux.enfiler(f.defiler())
        while not f_aux.est_vide():
            f.enfiler(f_aux.defiler())
    ```

    Le test `not f.est_vide()` doit être fait en premier, pour ne pas examiner une file vide.
    ////

8. Donner le coût d’exécution temporel dans le pire des cas de la fonction `ajouter_file_prio`, en fonction du nombre $m$ d’éléments de la file `f`.

    //// html | div.reponse
    Chaque élément de `f` est défilé puis enfilé dans `f_aux`, puis défilé de `f_aux` et réenfilé dans `f`&nbsp;: environ $2(m+1)$ opérations à coût constant. Le coût est **linéaire**, en $O(m)$ (et c’est le cas quelle que soit la priorité `p`).
    ////

</div>

Une fois qu’Alice a entré les tâches qu’elle doit effectuer, leur durée estimée, ainsi que la priorité à laquelle elle doit les effectuer, l’application lui propose un planning en utilisant la technique dite Pomodoro&nbsp;:

* la tâche à effectuer est la tâche qui se trouve en tête de file&nbsp;;
* on défile cette tâche de la file des tâches à effectuer&nbsp;;
* on avance cette tâche de 25 minutes&nbsp;;
* si cette tâche n’est pas terminée, on rajoute cette tâche dans la file des tâches à effectuer, avec la même priorité qu’initialement (en utilisant la fonction `ajouter_file_prio`)&nbsp;;
* si cette tâche se termine au cours des 25 minutes, alors Alice attend la fin des 25 minutes en se reposant&nbsp;;
* on continue ces étapes tant que la file des tâches à effectuer n’est pas vide.

On rappelle les tâches à effectuer ci-dessous, classées par ordre de priorité. On considérera que les tâches sont ajoutées à la file de priorité dans l’ordre du tableau ci-dessous&nbsp;:

<div class="center-table" markdown>
| Numéro | Nom | Durée | Priorité |
|:---:|:---|:---:|:---:|
| 3 | Réviser la NSI | 90 | 4 |
| 7 | Écrire ma lettre au Père Noël | 20 | 4 |
| 1 | Répondre aux e-mails | 45 | 3 |
| 2 | Ranger ma chambre | 60 | 3 |
| 6 | Lire Fondation | 60 | 2 |
| 4 | S’entraîner aux échecs | 30 | 1 |
| 5 | Apprendre le vocabulaire de chinois | 30 | 1 |
</div>

<div class="sl-steps" start="9" markdown>

9. Indiquer pour chaque bloc de 25 minutes la tâche qui avance, en suivant le modèle proposé, jusqu’à la fin de toutes les tâches.

    On fera particulièrement attention au cas où la tâche n’est pas terminée&nbsp;: celle-ci est rajoutée à la file des tâches à effectuer (dont elle avait été supprimée) avec la même priorité qu’initialement, en respectant les conditions 1 et 2 de l’énoncé.

    //// html | div.reponse
    Une tâche non terminée est réinsérée **après** les tâches de même priorité encore présentes&nbsp;:

    /// html | div.center-table
    | Bloc | Tâche | Durée restante après le bloc |
    |:---:|:---:|:---:|
    | 1 | t3 | 65 (réinsérée après t7) |
    | 2 | t7 | terminée |
    | 3 | t3 | 40 |
    | 4 | t3 | 15 |
    | 5 | t3 | terminée |
    | 6 | t1 | 20 (réinsérée après t2) |
    | 7 | t2 | 35 (réinsérée après t1) |
    | 8 | t1 | terminée |
    | 9 | t2 | 10 |
    | 10 | t2 | terminée |
    | 11 | t6 | 35 |
    | 12 | t6 | 10 |
    | 13 | t6 | terminée |
    | 14 | t4 | 5 (réinsérée après t5) |
    | 15 | t5 | 5 (réinsérée après t4) |
    | 16 | t4 | terminée |
    | 17 | t5 | terminée |
    ///

    Soit la suite t3, t7, t3, t3, t3, t1, t2, t1, t2, t2, t6, t6, t6, t4, t5, t4, t5 (17 blocs).
    ////

10. Écrire le code d’une fonction `planning` qui prend en paramètre une file de priorité `f` dont les éléments sont des tuples `(tache, prio)`, et qui renvoie une liste de tâches, dans l’ordre dans lequel elles vont être effectuées par tranche de 25 minutes avec la méthode Pomodoro.

    Par exemple, si `tache1`, `tache2` et `tache3` sont les tâches numéro 1, numéro 2 et numéro 3, alors le programme suivant&nbsp;:

    ```python linenums="1"
    file = File()
    for t, p in [(tache1, 3), (tache2, 3), (tache3, 4)]:
        ajouter_file_prio(file, t, p)
    print(planning(file))
    ```

    produit l’affichage&nbsp;:

    ```text
    [<t3>, <t3>, <t3>, <t3>, <t1>, <t2>, <t1>, <t2>, <t2>]
    ```

    //// html | div.reponse
    ```python
    def planning(f):
        ordre = []
        while not f.est_vide():
            tache, prio = f.defiler()
            ordre.append(tache)
            tache.avancer(25)
            if not tache.est_terminee():
                ajouter_file_prio(f, tache, prio)
        return ordre
    ```
    ////

</div>

## Exercice 3 – Réseau de la chaîne CaféNet

*Cet exercice porte sur l’architecture matérielle (réseau), les arbres binaires de recherche et la programmation Python.*

L’entreprise CaféNet possède plusieurs cafés répartis dans différentes villes. Le réseau de la chaîne de cafés est représenté en figure 1.

![](assets/25-NSIJ1ME1-3.1.svg){ .center-img }
/// caption
Figure 1. Schéma d’une partie du réseau.
///

Sur le schéma sont représentés 4 routeurs, le réseau du siège social, le réseau du café 1, le réseau du café 2. Dans les réseaux du café 1 et du café 2, des bornes de commandes sont connectées à des switchs (ce sont des boîtiers de connexion qui n’ont pas eux-mêmes d’adresse IP). Les 4 routeurs représentés sont composés d’au moins 3 interfaces réseau capables de relier des réseaux ensemble. Chaque interface possède donc une adresse IPv4 sur le réseau auquel elle est reliée.

Les masques des sous-réseaux sont tous 255.255.255.0. Avec ce masque, les trois premiers octets des adresses IP codent l’adresse réseau. Le dernier octet, c’est-à-dire les 8 derniers bits, code l’adresse des machines à l’intérieur de chaque sous-réseau.

### Partie A

Le gérant veut faire installer une troisième borne de commande dans le café 1.

<div class="sl-steps" markdown>

1. Indiquer les deux seules adresses IP valides pour cette nouvelle borne, parmi les quatre adresses IP proposées.

    * (a) 192.168.20.2
    * (b) 192.168.20.157
    * (c) 192.168.20.261
    * (d) 192.168.24.10

    //// html | div.reponse
    **(a)** et **(b)**. L’adresse (c) est impossible car un octet ne dépasse pas 255, et l’adresse (d) n’appartient pas au réseau 192.168.20.0 du café 1.
    ////

</div>

L’adresse de diffusion, appelée aussi adresse de broadcast, est la dernière adresse disponible à l’intérieur d’un réseau local.

<div class="sl-steps" start="2" markdown>

2. Déterminer l’adresse de diffusion du réseau du café 1.

    //// html | div.reponse
    192.168.20.255 (tous les bits de la partie machine à 1).
    ////

3. Déterminer combien de machines informatiques il est encore possible de connecter au réseau du café 1 après l’installation de la troisième borne de commande.

    //// html | div.reponse
    Le dernier octet offre 256 adresses, dont 2 réservées (réseau 192.168.20.0 et diffusion 192.168.20.255)&nbsp;: 254 adresses pour les machines. Quatre sont déjà utilisées (l’interface 192.168.20.1 du routeur 2 et les trois bornes)&nbsp;: on peut encore connecter **250** machines.
    ////

</div>

Le réseau local du café 1 n’a pas besoin de plus de 8 adresses IP différentes. Ce décompte d’adresses IP inclut les adresses IP réservées (à savoir l’adresse de diffusion et l’adresse du réseau). Il est rappelé que la longueur du masque de sous-réseau est actuellement de 24 bits (c’est-à-dire 3 octets).

<div class="sl-steps" start="4" markdown>

4. Expliquer quelle est la longueur maximale du masque de sous-réseau que l’on pourrait choisir pour le réseau local du café 1.

    //// html | div.reponse
    Pour 8 = $2^3$ adresses, il suffit de 3 bits pour la partie machine. Il reste $32 - 3 = 29$ bits pour la partie réseau&nbsp;: le masque peut avoir une longueur de **29 bits** (/29, soit 255.255.255.248). Cela laisse 6 adresses de machines, assez pour le routeur et les trois bornes.
    ////

</div>

### Partie B

RIP (Routing Information Protocol) est un protocole de routage utilisé dans les réseaux IP. Il est conçu pour réduire le nombre de sauts entre deux réseaux. Un «&nbsp;saut&nbsp;» correspond au transfert des données d’un routeur à un autre. Le protocole RIP utilise le nombre de sauts comme critère principal pour évaluer le coût d’un chemin. Autrement dit, il considère que le chemin le plus optimal est celui qui traverse le moins de routeurs.

La table de routage du routeur 2 de la figure 1 est représentée ci-dessous&nbsp;:

<div class="center-table" markdown>
| Réseau destination | Interface de sortie | Prochain routeur | Nombre de sauts |
|:---:|:---:|:---:|:---:|
| 192.168.20.0 | 192.168.20.1 | aucun | 0 |
| 172.16.3.0 | 172.16.3.1 | aucun | 0 |
| 172.16.4.0 | 172.16.4.1 | aucun | 0 |
| 192.168.10.0 | 172.16.3.1 | 172.16.3.2 | 2 |
| 172.16.0.0 | 172.16.4.1 | 172.16.4.2 | 1 |
| 172.16.2.0 | 172.16.4.1 | 172.16.4.2 | 1 |
| 192.168.30.0 | … | … | … |
| 172.16.1.0 | … | … | … |
</div>
/// caption
Table de routage du routeur 2
///

<div class="sl-steps" start="5" markdown>

5. Recopier et compléter les deux dernières lignes de la table de routage du routeur 2.

    //// html | div.reponse
    /// html | div.center-table
    | Réseau destination | Interface de sortie | Prochain routeur | Nombre de sauts |
    |:---:|:---:|:---:|:---:|
    | 192.168.30.0 | 172.16.4.1 | 172.16.4.2 | 1 |
    | 172.16.1.0 | 172.16.3.1 | 172.16.3.2 | 1 |
    ///

    Le réseau du café 2 est relié au routeur 3, et le réseau 172.16.1.0 (entre les routeurs 1 et 4) est accessible par le routeur 1.
    ////

</div>

La table de routage du routeur 2 contient un réseau de destination pour lequel deux routes différentes sont possibles. La ligne correspondante dans la table de routage aurait donc pu être remplie différemment tout en respectant le protocole RIP.

<div class="sl-steps" start="6" markdown>

6. Identifier, dans la table de routage du routeur 2, le réseau de destination que l’on peut atteindre d’une autre façon et indiquer comment cette ligne de la table de routage pourrait être modifiée.

    //// html | div.reponse
    Le réseau **172.16.0.0** (liaison entre les routeurs 1 et 3) est à 1 saut aussi bien par le routeur 3 que par le routeur 1. La ligne pourrait être&nbsp;:

    /// html | div.center-table
    | Réseau destination | Interface de sortie | Prochain routeur | Nombre de sauts |
    |:---:|:---:|:---:|:---:|
    | 172.16.0.0 | 172.16.3.1 | 172.16.3.2 | 1 |
    ///

    (Le même raisonnement s’applique d’ailleurs à 192.168.10.0, joignable en 2 sauts en passant par le routeur 3 puis le routeur 4&nbsp;: interface 172.16.4.1, prochain routeur 172.16.4.2.)
    ////

</div>

Une adresse IP qui n’est pas référencée dans la table de routage doit être routée par défaut vers Internet.

<div class="sl-steps" start="7" markdown>

7. Recopier et compléter la ligne à ajouter à la table de routage du routeur 2.

    /// html | div.center-table
    | Réseau destination | Interface de sortie | Prochain routeur |
    |:---:|:---:|:---:|
    | autre | … | … |
    ///

    //// html | div.reponse
    Internet est relié au routeur 1&nbsp;:

    /// html | div.center-table
    | Réseau destination | Interface de sortie | Prochain routeur |
    |:---:|:---:|:---:|
    | autre | 172.16.3.1 | 172.16.3.2 |
    ///
    ////

</div>

### Partie C

OSPF est également un protocole d’échanges de données entre les routeurs qui prend en compte le coût des routes. Le coût est lié au débit des liaisons entre les routeurs par la formule suivante&nbsp;:

$$\text{coût} = \frac{10^9}{\text{débit}} \text{ avec le débit en bit} \cdot \text{s}^{-1}.$$

<div class="sl-steps" start="8" markdown>

8. Recopier et compléter la dernière colonne du tableau ci-dessous&nbsp;:

    /// html | div.center-table
    | Type de connexion | Débit en bit·s^−1^ | Coût |
    |:---:|:---:|:---:|
    | Ethernet | 10 Mbit·s^−1^ = 10^7^ bit·s^−1^ | 100 |
    | Fast Ethernet | 100 Mbit·s^−1^ = 10^8^ bit·s^−1^ | … |
    | Fibre optique | 1 Gbit·s^−1^ = 10^9^ bit·s^−1^ | … |
    ///

    //// html | div.reponse
    * Fast Ethernet&nbsp;: $\dfrac{10^9}{10^8} = 10$&nbsp;;
    * Fibre optique&nbsp;: $\dfrac{10^9}{10^9} = 1$.
    ////

</div>

Le schéma ci-dessous met en évidence les types de connexion qui relient les routeurs.

![](assets/25-NSIJ1ME1-3.2.svg){ .center-img }
/// caption
Figure 2. Schéma des types de connexion.
///

<div class="sl-steps" start="9" markdown>

9. Déterminer la route dont le coût est minimal pour aller du routeur 1 jusqu’au routeur 4 et calculer son coût au sens du protocole OSPF.

    //// html | div.reponse
    * R1 → R4 (Ethernet)&nbsp;: 100&nbsp;;
    * R1 → R3 → R4&nbsp;: 100 + 1 = 101&nbsp;;
    * R1 → R2 → R3 → R4&nbsp;: 10 + 10 + 1 = **21**.

    La route de coût minimal est R1 → R2 → R3 → R4, de coût 21.
    ////

</div>

### Partie D

Le but de cette partie est de classer les adresses IP des différents réseaux afin de faciliter leur recherche.

La fonction `ip_bin` prend en argument une chaîne de caractères décrivant une adresse IP en notation décimale, et renvoie une chaîne de caractères, de longueur 35 (32 bits et les 3 points), décrivant l’adresse IP en notation binaire.

Exemple&nbsp;:

```pycon
>>> ip_bin('192.168.10.1')
'11000000.10101000.00001010.00000001'
```

<div class="sl-steps" start="10" markdown>

10. Donner la chaîne de caractères renvoyée par `ip_bin('192.168.20.12')`.

    //// html | div.reponse
    20 = 16 + 4 s’écrit 00010100 et 12 = 8 + 4 s’écrit 00001100&nbsp;:

    ```python
    '11000000.10101000.00010100.00001100'
    ```
    ////

</div>

La fonction `precede` prend en paramètres deux adresses IP en notation binaire, sous forme de chaînes de caractères identiques à celles renvoyées par la fonction `ip_bin`. La fonction `precede` renvoie un booléen qui vaut `#!py True` si la première adresse IP en paramètre précède la seconde adresse IP.

Exemple&nbsp;:

```pycon
>>> a = '11000000.10101000.00001010.00000001'
>>> b = '11000000.10101000.00001111.00000001'
>>> precede(a, b)
True
```

L’algorithme compare bit à bit les deux chaînes binaires, en lisant les chaînes de caractères dans le sens usuel (de gauche à droite). Dans l’exemple ci-dessus, tous les caractères sont identiques jusqu’au sixième caractère du troisième octet. Comme le bit de l’adresse `a` est inférieur à celui de l’adresse `b`, on en déduit que l’adresse IP `a` précède l’adresse IP `b`.

Si la première adresse IP ne précède pas la seconde, la fonction doit renvoyer `#!py False`.

L’algorithme de comparaison est traduit dans le langage Python sous la forme suivante&nbsp;:

```python linenums="1"
def precede(ip_1, ip_2):
    for i in range(35):
        if ip_1[i] < ip_2[i]:
            return ...
        elif ip_1[i] > ip_2[i]:
            return ...
    return ...
```

<div class="sl-steps" start="11" markdown>

11. Expliquer dans quel cas la fonction `precede` exécutera la dernière instruction `#!py return` de la ligne 7.

    //// html | div.reponse
    Lorsque la boucle se termine sans avoir trouvé de caractère différent, c’est-à-dire lorsque les deux adresses sont **identiques**.
    ////

12. Recopier et compléter les lignes 4, 6 et 7 du code de la fonction `precede`.

    //// html | div.reponse
    ```python linenums="4"
                return True
            elif ip_1[i] > ip_2[i]:
                return False
        return False
    ```

    Une adresse ne précède pas une adresse égale.
    ////

</div>

Les tables de routage de chaque routeur sont implémentées sous la forme d’arbre binaire de recherche avec la classe `Abr`.

```python linenums="1"
class Abr:
    def __init__(self, adresse_ip,
                  interface, passerelle,
                  cout):
        self.adresse_ip = adresse_ip
        self.interface = interface
        self.passerelle = passerelle
        self.cout       = cout
        if adresse_ip != '':
            self.gauche = Abr('','','',0)
            self.droite = Abr('','','',0)

    def est_vide(self):
        return ...
```

Dans cette représentation&nbsp;:

* `adresse_ip` désigne l’adresse IP de la destination&nbsp;;
* `interface` désigne l’interface réseau&nbsp;;
* `passerelle` désigne l’adresse IP du prochain routeur&nbsp;;
* `cout` désigne le nombre de sauts pour atteindre la destination&nbsp;;
* par convention, l’arbre binaire vide est une instance de `Abr` pour laquelle `adresse_ip` est une chaîne de caractères vide&nbsp;;
* un arbre binaire de recherche non vide possède nécessairement un sous-arbre gauche et un sous-arbre droit, éventuellement vides, qui sont tous les deux des arbres binaires de recherche. Ces sous-arbres sont désignés par `gauche` et `droite` dans la classe `Abr`&nbsp;;
* si elle n’est pas vide, l’adresse IP du sous-arbre gauche précède l’adresse IP de l’instance parent&nbsp;;
* si le sous-arbre droit n’est pas vide, alors l’adresse IP de l’instance parent précède l’adresse IP du sous-arbre droit.

<div class="sl-steps" start="13" markdown>

13. Citer un attribut et citer une méthode de la classe `Abr`.

    //// html | div.reponse
    Attribut&nbsp;: `adresse_ip` (ou `interface`, `passerelle`, `cout`, `gauche`, `droite`). Méthode&nbsp;: `est_vide`.
    ////

14. Recopier et compléter la ligne 14 du code de la classe `Abr`.

    //// html | div.reponse
    ```python linenums="14"
            return self.adresse_ip == ''
    ```
    ////

15. Justifier, en mobilisant des connaissances de cours, l’intérêt qu’il peut y avoir à représenter la table de routage par un arbre binaire de recherche.

    //// html | div.reponse
    Un routeur doit chercher très souvent une destination dans sa table. Dans un arbre binaire de recherche, on descend une seule branche en comparant l’adresse cherchée à celle de chaque nœud&nbsp;: le coût est proportionnel à la hauteur de l’arbre, de l’ordre de $\log_2 n$ pour un arbre équilibré de $n$ entrées, au lieu de $n$ pour une recherche dans une liste non triée.
    ////

</div>

La section de code qui définit `modifie` est incluse dans la classe `Abr`.

```python linenums="16"
    def modifie(self, adresse_ip,
                interface, passerelle,
                cout):
        if self.est_vide():
            self.adresse_ip = adresse_ip
            self.interface = interface
            self.passerelle = passerelle
            self.cout       = cout
            self.gauche = Abr('','','',0)
            self.droite = Abr('','','',0)
        else:
            self.adresse_ip = adresse_ip
            self.interface = interface
            self.passerelle = passerelle
            self.cout       = cout
```

Les lignes 20 à 23 sont exactement les mêmes que les lignes 27 à 30.

<div class="sl-steps" start="16" markdown>

16. Réécrire le code de la fonction `modifie` en évitant cette répétition.

    //// html | div.reponse
    ```python
    def modifie(self, adresse_ip,
                interface, passerelle,
                cout):
        if self.est_vide():
            self.gauche = Abr('','','',0)
            self.droite = Abr('','','',0)
        self.adresse_ip = adresse_ip
        self.interface = interface
        self.passerelle = passerelle
        self.cout = cout
    ```
    ////

</div>

La classe `Abr` est complétée afin de permettre l’ajout de nouvelles lignes à la table de routage, tout en conservant les propriétés que doit posséder un arbre binaire de recherche.

```python linenums="32"
    def rechercher(self, adresse_ip):
        if self.est_vide() or adresse_ip==self.adresse_ip:
            return self
        elif precede(...):
            return self.gauche.rechercher(adresse_ip)
        else:
            return self.droite.rechercher(adresse_ip)

    def inserer(self, adresse_ip,
                interface, passerelle,
                cout):
        destination = self.rechercher(adresse_ip)
        destination.modifie(adresse_ip,
                            interface, passerelle,
                            cout)
```

On rappelle que la fonction `precede` prend en arguments des adresses IP écrites sous forme binaire.

<div class="sl-steps" start="17" markdown>

17. Recopier et compléter la ligne 35 du code de la fonction `rechercher`.

    //// html | div.reponse
    ```python linenums="35"
            elif precede(adresse_ip, self.adresse_ip):
    ```

    Si l’adresse cherchée précède celle du nœud, elle ne peut se trouver que dans le sous-arbre gauche. (On suppose que les adresses stockées dans l’arbre sont en notation binaire&nbsp;; sinon, on écrit `precede(ip_bin(adresse_ip), ip_bin(self.adresse_ip))`.)
    ////

</div>
