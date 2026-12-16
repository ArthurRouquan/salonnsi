---
hide:
  - navigation
---

[:lucide-arrow-left: Retour aux sujets](../index.md#sujets-2025){ .retour }

# Sujet 2025 Asie Jour 2

/// html | div.pdf-links
[:lucide-file-down: Sujet complet](../pdfs/25-NSIJ2JA1.pdf){ download="25-NSIJ2JA1.pdf" }
[:lucide-file-down: Exercice 1](../pdfs/25-NSIJ2JA1-1.pdf){ download="25-NSIJ2JA1-1.pdf" }
[:lucide-file-down: Exercice 2](../pdfs/25-NSIJ2JA1-2.pdf){ download="25-NSIJ2JA1-2.pdf" }
[:lucide-file-down: Exercice 3](../pdfs/25-NSIJ2JA1-3.pdf){ download="25-NSIJ2JA1-3.pdf" }
///


## Exercice 1 – Classe Date

*Cet exercice porte sur la programmation orientée objet et l’algorithmique.*

Pour travailler sur des dates, on a créé la classe `Date` dont le code est écrit ci-dessous&nbsp;:

```python linenums="1"
class Date:
    def __init__(self, jour, mois, annee):
        self.jour = ...
        self.mois = ...
        self.annee = ...
        self.nb_jours_par_mois = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]


    def get_jour(self):
        return self.jour

    def get_mois(self):
        return self.mois

    def get_annee(self):
        return ...

    def set_jour(self, jour):
        self.jour = jour

    def set_mois(self, mois):
        self.mois = ...

    def set_annee(self, annee):
        self.annee = annee

    def est_bissextile(self):
        ...
```

### Partie A&nbsp;: Accès et modification des données

Le constructeur de la classe `Date` prend en paramètres trois entiers représentant le jour, le mois et l’année, puis les affecte respectivement aux attributs `jour`, `mois` et `annee`.

<div class="sl-steps" markdown>

1. Recopier et compléter les lignes 3 à 5 du code précédent.

    //// html | div.reponse
    ```python linenums="3"
            self.jour = jour
            self.mois = mois
            self.annee = annee
    ```
    ////

1. Indiquer à quelle date correspond l’instance de la classe `Date` suivante&nbsp;: `#!py d = Date(1, 5, 2000)`

    //// html | div.reponse
    Le **1^er^ mai 2000**.
    ////

1. Écrire le code permettant de créer une instance `d` de la classe `Date` qui représente la date du 19 juin 2024.

    //// html | div.reponse
    ```python
    d = Date(19, 6, 2024)
    ```
    ////

1. La méthode `get_annee` renvoie la valeur de l’attribut `annee`. Recopier et compléter les lignes 15 et 16 du code précédent.

    //// html | div.reponse
    ```python linenums="15"
        def get_annee(self):
            return self.annee
    ```
    ////

1. La méthode `set_mois` modifie l’attribut `mois` en lui affectant la valeur passée en argument. Recopier et compléter les lignes 21 et 22 du code précédent.

    //// html | div.reponse
    ```python linenums="21"
        def set_mois(self, mois):
            self.mois = mois
    ```
    ////

</div>

L’attribut `nb_jours_par_mois` contient une liste qui correspond au nombre de jours pour chaque mois. Le mois de février contient généralement 28 jours mais lors des années bissextiles il en contient 29.

<div class="sl-steps" start="6" markdown>

1. La classe `Date` dispose d’une méthode `est_bissextile`, qui utilise uniquement l’attribut `annee`, et qui renvoie `True` si l’année de l’instance courante est bissextile et `False` sinon. On veut compléter la méthode `__init__` pour ajuster le nombre de jours par mois pour les années bissextiles. Recopier et compléter les lignes 7 et 8 suivantes&nbsp;:

    ```python linenums="6"
            self.nb_jours_par_mois = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
            if ... :
                self.nb_jours_par_mois[...] = 29
    ```

    //// html | div.reponse
    Février est le deuxième mois, d’indice 1 dans la liste&nbsp;:

    ```python linenums="7"
            if self.est_bissextile() :
                self.nb_jours_par_mois[1] = 29
    ```
    ////

</div>

### Partie B&nbsp;: sur l’année de l’instance courante

Pour déterminer le nombre de jours au cours d’une année, il faut savoir si elle est bissextile.

Une année est bissextile si elle est divisible par 4 mais pas par 100 ou si elle est divisible par 400.

<div class="sl-steps" start="7" markdown>

1. Écrire le code de la méthode `est_bissextile`. On rappelle qu’un entier `a` est divisible par l’entier `n` si `a % n == 0`.

    //// html | div.reponse
    ```python
        def est_bissextile(self):
            return (self.annee % 4 == 0 and self.annee % 100 != 0) \
                   or self.annee % 400 == 0
    ```
    ////

</div>

On dote la classe `Date` de la méthode `nb_jours_passes` qui renvoie le nombre de jours passés dans l’année de l’instance courante.

```python
def nb_jours_passes(self):
    nb_jours = self.jour
    mois = self.mois - 2
    while mois >= 0:
        nb_jours = nb_jours + self.nb_jours_par_mois[mois]
        mois = mois - 1
    return nb_jours
```

<div class="sl-steps" start="8" markdown>

1. Indiquer quel sera l’affichage en console après l’exécution des deux instructions suivantes&nbsp;:

    ```pycon
    >>> d1 = Date(20, 3, 2001)
    >>> d1.nb_jours_passes()
    ```

    //// html | div.reponse
    On part de 20, puis on ajoute les jours de février (indice 1, 28 jours car 2001 n’est pas bissextile) et de janvier (indice 0, 31 jours)&nbsp;: $20 + 28 + 31 = 79$.

    ```pycon
    >>> d1.nb_jours_passes()
    79
    ```
    ////

</div>

On dote la classe `Date` de la méthode `nb_jours_restants` qui renvoie le nombre de jours restants dans l’année de l’instance courante, soit 366 ou 365 moins le nombre de jours déjà passés, selon que l’année est bissextile ou non.

<div class="sl-steps" start="9" markdown>

1. Recopier et compléter le script de la méthode `nb_jours_restants` ci-après&nbsp;:

    ```python
    def nb_jours_restants(self):
        j = 365
        if ...:
            j = 366
        return j - ...
    ```

    //// html | div.reponse
    ```python
    def nb_jours_restants(self):
        j = 365
        if self.est_bissextile():
            j = 366
        return j - self.nb_jours_passes()
    ```
    ////

</div>

### Partie C&nbsp;: entre deux dates

On dote la classe `Date` de la méthode `nb_jours_depuis` qui prend en paramètre une autre instance `other` de la classe `Date` et qui renvoie le nombre de jours écoulés entre la date de l’instance `other` et la date de l’instance courante.

```python
def nb_jours_depuis(self, other):
    if other.get_annee() > self.get_annee():
        return -1
    if other.get_annee() == self.get_annee():
        if other.nb_jours_passes() > self.nb_jours_passes() :
            return -1
        if other.nb_jours_passes() == self.nb_jours_passes() :
            return 0
    nb_jours = self.nb_jours_passes() + other.nb_jours_restants()
    for annee in range(other.get_annee()+1, self.get_annee()):
        d_suivant = date(1, 1, annee)
        if d_suivant.est_bissextile():
            nb_jours += 366
        else:
            nb_jours += 365
    return nb_jours
```

On crée les instances de la classe `Date` suivantes&nbsp;:

```pycon
>>> d1 = Date(15, 6, 2024)
>>> d2 = Date(15, 6, 2024)
>>> d3 = Date(15, 7, 2024)
>>> d4 = Date(15, 6, 2025)
>>> d5 = Date(15, 6, 2022)
```

<div class="sl-steps" start="10" markdown>

1. Indiquer quels seront alors les affichages en console après l’exécution de chacune des instructions suivantes (on précise que l’année 2024 est bissextile)&nbsp;:

    ```pycon
    >>> d1.nb_jours_depuis(d2)
    >>> d1.nb_jours_depuis(d3)
    >>> d1.nb_jours_depuis(d4)
    >>> d1.nb_jours_depuis(d5)
    ```

    //// html | div.reponse
    * `d1.nb_jours_depuis(d2)` affiche `0`&nbsp;: même date.
    * `d1.nb_jours_depuis(d3)` affiche `-1`&nbsp;: même année mais `d3` est postérieure à `d1`.
    * `d1.nb_jours_depuis(d4)` affiche `-1`&nbsp;: l’année de `d4` est postérieure.
    * `d1.nb_jours_depuis(d5)` affiche `731`&nbsp;:
        * jours passés en 2024 (bissextile) au 15 juin&nbsp;: $31 + 29 + 31 + 30 + 31 + 15 = 167$&nbsp;;
        * jours restants en 2022 après le 15 juin&nbsp;: $365 - (31 + 28 + 31 + 30 + 31 + 15) = 365 - 166 = 199$&nbsp;;
        * année complète 2023&nbsp;: 365&nbsp;;
        * total&nbsp;: $167 + 199 + 365 = 731$.

    Remarque&nbsp;: dans le code de l’énoncé, `date(1, 1, annee)` est écrit avec une minuscule&nbsp;; tel quel, le dernier appel lèverait une `NameError`. Il faut lire `Date(1, 1, annee)`.
    ////

</div>

Le *timestamp* est le nombre de secondes qui se sont écoulées depuis le 1^er^ janvier 1970 à 00h00. Il s’agit de la date de la mise en marche du système d’exploitation UNIX.

Par exemple, le 01/01/2024 à 00:00:00 correspond au timestamp de 1704063600.

<div class="sl-steps" start="11" markdown>

1. Recopier et compléter le code de la méthode `timestamp` qui renvoie le nombre de secondes qui se sont écoulées depuis le 1^er^ janvier 1970.

    ```python linenums="1"
    def timestamp(self):
        d = ...
        return self.nb_jours_depuis(d) * 24 * 3600
    ```

    //// html | div.reponse
    ```python linenums="1"
    def timestamp(self):
        d = Date(1, 1, 1970)
        return self.nb_jours_depuis(d) * 24 * 3600
    ```

    Pour le 01/01/2024, on trouve 19&nbsp;723 jours, soit 1&nbsp;704&nbsp;067&nbsp;200 secondes&nbsp;: c’est le timestamp en temps universel. La valeur donnée par l’énoncé (3&nbsp;600 secondes de moins) correspond à minuit à l’heure de Paris (UTC+1).
    ////

</div>


## Exercice 2 – Ordonnancement des processus

*Cet exercice porte sur la programmation Python, la gestion des processus.*

On souhaite élaborer un programme système permettant de gérer l’ordre d’exécution des processus sur le processeur.

<div class="sl-steps" markdown>

1. Donner le nom de ce type de programme.

    //// html | div.reponse
    C’est un **ordonnanceur** (*scheduler*), qui fait partie du système d’exploitation.
    ////

1. Donner les différents états possibles d’un processus.

    //// html | div.reponse
    * **Prêt**&nbsp;: le processus attend que le processeur lui soit attribué&nbsp;;
    * **Élu** (en exécution)&nbsp;: il utilise le processeur&nbsp;;
    * **Bloqué** (en attente)&nbsp;: il attend une ressource ou un événement (entrée-sortie…).

    On ajoute souvent les états «&nbsp;nouveau&nbsp;» (en cours de création) et «&nbsp;terminé&nbsp;».
    ////

</div>

Chaque processus dispose d’une valeur de priorité. Un processus est prioritaire sur un autre processus si sa valeur de priorité est plus petite. Ainsi pour rendre un processus moins prioritaire, il faut augmenter sa valeur de priorité, par exemple en la faisant passer de 2 à 3.

**Fonctionnement du programme gérant l’ordre d’exécution des processus&nbsp;:**

On dispose d’une liste dont les éléments sont des files de processus. La première file contient les processus ayant la valeur de priorité la plus élevée 0, la seconde ceux ayant la valeur de priorité 1, etc.

À l’arrivée d’un nouveau processus&nbsp;:

* Attribuer au nouveau processus la valeur de priorité la plus élevée 0&nbsp;;
* Placer le nouveau processus dans la file d’attente correspondant à sa valeur de priorité (c’est-à-dire la première file de la liste).

À chaque cycle d’horloge&nbsp;:

* S’il n’y a pas de processus en cours d’exécution et s’il reste des processus en attente&nbsp;:
    * Sélectionner un processus avec la priorité la plus élevée dans l’une des files d’attente non vides&nbsp;;
    * Élire ce processus comme nouveau processus en cours d’exécution&nbsp;;
* Sinon si un processus est en cours d’exécution&nbsp;:
    * Si le processus a terminé son exécution, le retirer du processeur&nbsp;;
    * Sinon,
        * incrémenter le temps d’utilisation du processus&nbsp;;
        * Si des processus de priorité supérieure ou égale attendent&nbsp;:
            * Retirer le processus en cours d’exécution du processeur&nbsp;;
            * Réduire sa priorité de 1 et le mettre dans la file d’attente correspondant à sa priorité&nbsp;;
            * Élire un processus dont la priorité est la plus élevée parmi les processus des files d’attente non vides&nbsp;;
        * Sinon, réduire sa priorité de 1 et continuer à exécuter le processus en cours d’exécution.

<div class="sl-steps" start="3" markdown>

1. Parmi les propositions suivantes, donner la structure la plus adaptée pour stocker les processus d’une même priorité&nbsp;:

    * Proposition 1&nbsp;: Liste
    * Proposition 2&nbsp;: File
    * Proposition 3&nbsp;: Pile

    //// html | div.reponse
    **Proposition 2&nbsp;: une file.** Parmi les processus de même priorité, le premier arrivé doit être le premier servi (FIFO), ce qui garantit l’équité entre eux.
    ////

</div>

Pour représenter le processus, on utilise une classe `Processus` qui possède les variables d’instances `PID` (l’identifiant du processus), `priorite` (la priorité du processus), `temps_utilisation` sur le CPU et le temps nécessaire à son exécution `temps_CPU`.

<div class="sl-steps" start="4" markdown>

1. Compléter le constructeur de la classe `Processus`&nbsp;:

    ```python
    class Processus:
        ...(self, ..., priorite, temps_CPU):
            ... priorite = priorite
            ... PID = ...
            self.temps_utilisation = 0
            self.temps_CPU = temps_CPU
    ```

    //// html | div.reponse
    ```python
    class Processus:
        def __init__(self, PID, priorite, temps_CPU):
            self.priorite = priorite
            self.PID = PID
            self.temps_utilisation = 0
            self.temps_CPU = temps_CPU
    ```
    ////

1. On considère les trois processus suivants&nbsp;:

    ```python
    P1 = Processus(PID=1,priorite=0,temps_CPU=10)
    P2 = Processus(PID=2,priorite=0,temps_CPU=7)
    P3 = Processus(PID=3,priorite=0,temps_CPU=5)
    ```

    On a donc `liste_files=[[P3, P2, P1], [], []]`.

    Compléter la simulation suivante, dans laquelle la variable `CPU` contient le processus en cours d’exécution&nbsp;:

    ```text
    Cycle 1: CPU=P1    liste_files=[[P3, P2], [], []]
    Cycle 2: CPU=P2    liste_files=[[P3],[P1],[]]
    Cycle 3: CPU=P3    liste_files=[[], [...],[]]
    Cycle 4: CPU=P3    liste_files=[[], [...], [...]]
    Cycle 5: CPU=...   liste_files=[[], [...], [...]]
    ```

    //// html | div.reponse
    Dans les files, la tête est à droite (on défile `P1` en premier) et on enfile à gauche.

    ```text
    Cycle 1: CPU=P1    liste_files=[[P3, P2], [], []]
    Cycle 2: CPU=P2    liste_files=[[P3], [P1], []]
    Cycle 3: CPU=P3    liste_files=[[], [P2, P1], []]
    Cycle 4: CPU=P3    liste_files=[[], [P2, P1], []]
    Cycle 5: CPU=P1    liste_files=[[], [P2], [P3]]
    ```

    * Cycle 3&nbsp;: `P2` (priorité 0) est interrompu car `P3`, de même priorité, attend&nbsp;; `P2` passe en priorité 1 derrière `P1`, et `P3` est élu.
    * Cycle 4&nbsp;: aucun processus de priorité 0 n’attend&nbsp;; `P3` continue et sa priorité passe à 1.
    * Cycle 5&nbsp;: `P1` et `P2` (priorité 1) attendent&nbsp;: `P3` passe en priorité 2 dans la troisième file et `P1`, en tête de la file de priorité 1, est élu.
    ////

</div>

Dans les questions 6 et 7, on dispose&nbsp;:

* d’un processus qui nécessite un temps d’utilisation de 1000 pour terminer&nbsp;;
* d’un nombre important de processus dont le temps d’utilisation pour terminer est de 4 où l’on suppose de plus que chaque processus terminé est remplacé par un nouveau processus similaire.

<div class="sl-steps" start="6" markdown>

1. Expliquer pourquoi le processus qui nécessite un long temps d’utilisation du CPU risque de ne jamais terminer avec le programme de gestion de l’ordre des processus ci-dessus (indiquer notamment la priorité du processus long au bout de quelques temps).

    //// html | div.reponse
    À chaque cycle passé sur le processeur, la valeur de priorité d’un processus augmente de 1. Un processus court atteint au plus une valeur de priorité de 4 avant de terminer, alors que le processus long, après quelques dizaines de cycles d’exécution, a une valeur de priorité de plusieurs dizaines&nbsp;: il est le moins prioritaire de tous. Comme de nouveaux processus courts arrivent sans cesse avec la priorité 0, il y a toujours un processus plus prioritaire en attente et le processus long n’est plus jamais élu&nbsp;: c’est une **famine**.
    ////

</div>

Pour régler ce phénomène, on décide d’ajouter la variable d’instance `temps_d_attente` au processus, et on définit une constante appelée `Max_Temps` qui correspond au temps maximum qu’un processus attend avant de remonter sa priorité. L’idée est qu’à chaque cycle, le `temps_d_attente` augmente. Ainsi, si sa valeur dépasse `Max_Temps`, alors sa priorité augmente.

<div class="sl-steps" start="7" markdown>

1. Expliquer pourquoi le processus qui nécessite un temps long d’utilisation du CPU ne risque plus de ne jamais terminer avec ce nouveau programme de gestion de l’ordre des processus.

    //// html | div.reponse
    Tant que le processus long attend, son temps d’attente augmente et sa priorité remonte régulièrement (vieillissement). Au bout d’un temps fini, il redevient aussi prioritaire que les processus courts (priorité 0) et finit par être élu&nbsp;: il obtient régulièrement du temps processeur. Comme il ne lui faut qu’un nombre fini (1000) de cycles d’utilisation, il finira par terminer.
    ////

1. Écrire une fonction `meilleur_priorite` qui renvoie `None` s’il n’y a plus de processus et la priorité de l’un des processus les plus prioritaires de la liste des files d’attente dans le cas contraire.

    ```python linenums="1"
    def meilleur_priorite(liste_files):
        ...
    ```

    Exemple&nbsp;:

    ```pycon
    # p1, p2 et p3 sont des instances de la classe 'Processus'
    >>> liste_files = [[], [p2], [p3, p1]]
    >>> meilleur_priorite(liste_files)
    1
    ```

    //// html | div.reponse
    La priorité est l’indice de la première file non vide&nbsp;:

    ```python linenums="1"
    def meilleur_priorite(liste_files):
        for i in range(len(liste_files)):
            if len(liste_files[i]) > 0:
                return i
        return None
    ```
    ////

1. Écrire une fonction `prioritaire` qui renvoie `None` si aucune des files d’attente de la liste ne contient un processus et qui renvoie l’un des processus parmi les plus prioritaires sinon (dans ce cas la fonction `prioritaire` supprimera le processus choisi de la file d’attente dans laquelle il se trouvait).

    ```python linenums="1"
    def prioritaire(liste_files):
        ...
    ```

    On pourra utiliser `liste.pop(i)` pour renvoyer l’élément de la liste à la position `i`, tout en le supprimant de la liste.

    //// html | div.reponse
    Comme dans la simulation, la tête de chaque file est le dernier élément de la liste&nbsp;:

    ```python linenums="1"
    def prioritaire(liste_files):
        i = meilleur_priorite(liste_files)
        if i is None:
            return None
        return liste_files[i].pop(len(liste_files[i]) - 1)
    ```
    ////

1. Écrire une fonction `gerer` qui récupère le processus en cours d’exécution `p` ainsi que la liste des files d’attente `liste_files` et qui implémente le programme donné en début d’énoncé pour gérer les processus.

    ```python linenums="1"
    def gerer(p, liste_files):
        ...
    ```

    //// html | div.reponse
    La fonction traite un cycle d’horloge et renvoie le processus en cours d’exécution à l’issue du cycle (`None` s’il n’y en a pas). Les processus sont enfilés en début de liste (`insert(0, ...)`).

    ```python linenums="1"
    def gerer(p, liste_files):
        if p is None:
            # aucun processus en cours : on élit le plus prioritaire (None si aucun)
            return prioritaire(liste_files)
        if p.temps_utilisation >= p.temps_CPU:
            # exécution terminée : on retire le processus du processeur
            return None
        p.temps_utilisation = p.temps_utilisation + 1
        meilleure = meilleur_priorite(liste_files)
        ancienne = p.priorite
        p.priorite = p.priorite + 1
        while len(liste_files) <= p.priorite:
            liste_files.append([])          # on crée la file si besoin
        if meilleure is not None and meilleure <= ancienne:
            # un processus de priorité supérieure ou égale attend
            liste_files[p.priorite].insert(0, p)
            return prioritaire(liste_files)
        return p
    ```
    ////

</div>


## Exercice 3 – Base de données d’un hôpital

*Cet exercice porte sur la programmation Python (dictionnaire, récursivité, spécification), la programmation orientée objet, les bases de données relationnelles, les requêtes SQL et les arbres binaires.*

Cet exercice est composé de 3 parties indépendantes.

### Partie A

Dans cette partie, on s’intéresse à la gestion de la base de données d’un hôpital. On pourra utiliser les mots-clés SQL suivants&nbsp;: `AND`, `FROM`, `INSERT`, `INTO`, `JOIN`, `ON`, `SELECT`, `SET`, `UPDATE`, `VALUES`, `WHERE`. On utilisera également la fonction d’agrégation `COUNT` qui renvoie le nombre d’enregistrements correspondant à une requête.

La table `Patient` possède les attributs suivants&nbsp;:

* `nom_patient` de type `TEXT` (clé primaire)&nbsp;;
* `prenom` de type `TEXT`&nbsp;;
* `numero_secu` de type `INT`&nbsp;;
* `age` de type `INT`.

<div class="center-table" markdown>

| nom_patient | prenom | numero_secu | age |
|:-:|:-:|:-:|:-:|
| Heartman | Alice | 207053523800187 | 17 |
| Douglas | Bob | 100017500155572 | 24 |
| Woods | Caroll | 258125930610747 | 65 |

</div>
/// caption
Patient
///

La table `Symptome` possède les attributs suivants&nbsp;:

* `nom_patient` de type `TEXT` (clé primaire et clé étrangère)&nbsp;;
* `toux` de type `TEXT`&nbsp;;
* `fievre` de type `TEXT`&nbsp;;
* `nausee` de type `TEXT`&nbsp;;
* `anosmie` de type `TEXT`.

<div class="center-table" markdown>

| nom_patient | toux | fievre | nausee | anosmie |
|:-:|:-:|:-:|:-:|:-:|
| Heartman | Oui | Non | Non | Oui |
| Douglas | Non | Oui | Oui | Non |
| Woods | Oui | Oui | Non | Non |

</div>
/// caption
Symptome
///

La table `Maladie` possède, entre autres, l’attribut `nom_maladie` de type `TEXT`, qui est la clé primaire. Les autres attributs de cette table ne sont pas représentés car ils ne sont pas utiles pour l’exercice.

<div class="center-table" markdown>

| nom_maladie |
|:-:|
| Covid-19 |
| Gastroentérite |

</div>
/// caption
Maladie
///

La table `Diagnostic` possède les attributs suivants&nbsp;:

* `nom_patient` de type `TEXT` (clé primaire et clé étrangère)&nbsp;;
* `nom_maladie` de type `TEXT` (clé étrangère).

<div class="center-table" markdown>

| nom_patient | nom_maladie |
|:-:|:-:|
| … | … |
| … | … |

</div>
/// caption
Diagnostic
///

<div class="sl-steps" markdown>

1. Écrire une requête SQL permettant d’obtenir les noms et prénoms des patients ayant strictement plus de 60 ans.

    //// html | div.reponse
    ```sql
    SELECT nom_patient, prenom
    FROM Patient
    WHERE age > 60;
    ```
    ////

1. Alice Heartman ne tousse plus. Écrire une requête SQL permettant de mettre à jour la base de données avec cette information.

    //// html | div.reponse
    ```sql
    UPDATE Symptome
    SET toux = 'Non'
    WHERE nom_patient = 'Heartman';
    ```
    ////

1. On souhaite effectuer des statistiques sur les symptômes des patients atteints de Covid-19. Écrire une requête SQL permettant de connaître le nombre de patients avec un diagnostic de Covid-19 qui toussent.

    //// html | div.reponse
    ```sql
    SELECT COUNT(*)
    FROM Diagnostic
    JOIN Symptome ON Diagnostic.nom_patient = Symptome.nom_patient
    WHERE Diagnostic.nom_maladie = 'Covid-19' AND Symptome.toux = 'Oui';
    ```
    ////

</div>

Un employé de l’hôpital saisit la requête suivante&nbsp;:

```sql
INSERT INTO Patients VALUES ('Douglas', 'Patrick', 168077230253829, 55)
```

<div class="sl-steps" start="4" markdown>

1. Expliquer pourquoi cette requête produit une erreur.

    //// html | div.reponse
    `nom_patient` est la clé primaire de la table `Patient`&nbsp;: ses valeurs doivent être uniques. Or un patient nommé `'Douglas'` (Bob Douglas) existe déjà&nbsp;; l’insertion viole la contrainte d’unicité de la clé primaire et est refusée. (De plus la requête nomme la table `Patients` au lieu de `Patient`.)
    ////

1. Proposer une modification du schéma relationnel qui permettrait de résoudre ce problème.

    //// html | div.reponse
    Il faut une clé primaire qui identifie réellement chaque patient&nbsp;: par exemple `numero_secu`, unique pour chaque personne, ou un nouvel attribut `id_patient` (entier unique). Les tables `Symptome` et `Diagnostic` doivent alors utiliser cet attribut (au lieu de `nom_patient`) comme clé étrangère vers `Patient`&nbsp;:

    * Patient(<u>id_patient</u>, nom_patient, prenom, numero_secu, age)
    * Symptome(<u>#id_patient</u>, toux, fievre, nausee, anosmie)
    * Diagnostic(<u>#id_patient</u>, #nom_maladie)
    ////

</div>

### Partie B

On s’intéresse maintenant à l’automatisation du diagnostic à partir des symptômes. Cette automatisation se fait à l’aide d’un arbre de décision binaire, tel que celui illustré sur la figure 1.

![](assets/25-NSIJ2JA1-3.1.svg){ .center-img }
/// caption
Figure 1. Exemple d’arbre de décision binaire
///

Chaque nœud interne de l’arbre est étiqueté par un symptôme, et chaque feuille est étiquetée par un diagnostic. Pour établir un diagnostic, on se place à la racine et on parcourt l’arbre de la manière suivante&nbsp;:

* si on arrive à une feuille, le diagnostic est l’étiquette de cette feuille&nbsp;;
* sinon, on regarde si l’étiquette du nœud est un des symptômes du patient. Si oui, on continue le parcours dans le sous-arbre droit, sinon, on continue le parcours dans le sous-arbre gauche.

L’arbre de la figure 1 donne un diagnostic pour la Covid-19. Par exemple, un patient qui ne tousse pas et n’a pas d’anosmie, mais a de la fièvre et des nausées est diagnostiqué négatif si on suit cet arbre de décision.

<div class="sl-steps" start="6" markdown>

1. Donner le diagnostic pour un patient qui tousse et qui a de la fièvre, mais n’a pas de nausée ni d’anosmie, d’après l’arbre de la figure 1.

    //// html | div.reponse
    toux&nbsp;: Oui → fievre&nbsp;: Oui → nausee&nbsp;: Non → anosmie&nbsp;: Non → feuille **+**&nbsp;: le diagnostic est **positif**.
    ////

</div>

On décide d’implémenter les arbres binaires à l’aide de la classe `Noeud` ci-dessous&nbsp;:

```python linenums="1"
class Noeud:
    def __init__(self, valeur, gauche = None, droit = None):
        """valeur correspond au symptome si le noeud est
        interne ou au diagnostic si le noeud est une feuille"""
        self.valeur = valeur
        self.gauche = gauche
        self.droit = droit

    def est_feuille(self):
        """renvoie vrai si le noeud est une feuille faux sinon"""
        return self.gauche == None and self.droit == None

    def symptome(self):
        assert not self.est_feuille()
        return self.valeur

    def diagnostic(self):
        assert self.est_feuille()
        return self.valeur
```

<div class="sl-steps" start="7" markdown>

1. Préciser la signification de l’assertion de la méthode `symptome`.

    //// html | div.reponse
    C’est une précondition&nbsp;: seul un nœud interne porte un symptôme. L’assertion vérifie que le nœud n’est pas une feuille&nbsp;; si on appelle `symptome` sur une feuille (qui porte un diagnostic), une `AssertionError` est levée.
    ////

1. Nommer un attribut et une méthode de la classe `Noeud`.

    //// html | div.reponse
    * Attributs&nbsp;: `valeur`, `gauche`, `droit`.
    * Méthodes&nbsp;: `est_feuille`, `symptome`, `diagnostic` (et le constructeur `__init__`).
    ////

</div>

On représente les symptômes d’un patient en Python par un dictionnaire dont les clés sont les symptômes possibles, et les valeurs sont `True` si le patient présente ce symptôme et `False` sinon. Par exemple, les symptômes du patient de la question 6 sont représentés par le dictionnaire suivant&nbsp;:

```python
patient = {'toux' : True, 'fievre' : True, 'nausee' : False,
           'anosmie' : False}
```

<div class="sl-steps" start="9" markdown>

1. Compléter la fonction `applique` suivante, définie récursivement, qui renvoie le diagnostic établi en utilisant un arbre de décision binaire implémenté à l’aide de la classe `Noeud` précédente.

    ```python
    def applique(arbre, patient):
        if arbre.est_feuille():
            ...
        else:
            if patient[arbre.symptome()]:
                ...
            else:
                ...
    ```

    //// html | div.reponse
    ```python
    def applique(arbre, patient):
        if arbre.est_feuille():
            return arbre.diagnostic()
        else:
            if patient[arbre.symptome()]:
                return applique(arbre.droit, patient)
            else:
                return applique(arbre.gauche, patient)
    ```
    ////

1. Donner la taille de l’arbre représenté en figure 1. On considère que la taille d’un arbre constitué d’une unique feuille est 1.

    //// html | div.reponse
    L’arbre est complet de hauteur 4&nbsp;: $1 + 2 + 4 + 8 = 15$ nœuds internes et $16$ feuilles, soit une taille de **31**.
    ////

</div>

On souhaite réduire la taille de cet arbre en utilisant l’observation suivante&nbsp;: un nœud dont les deux sous-arbres sont des feuilles correspondant au même diagnostic peut être remplacé par une feuille correspondant à ce diagnostic, comme illustré en figure 2.

![](assets/25-NSIJ2JA1-3.2.svg){ .center-img }
/// caption
Figure 2. Règle de réduction pour les arbres de décision binaire
///

<div class="sl-steps" start="11" markdown>

1. Appliquer cette règle à l’arbre de la figure 1 pour le réduire et dessiner le nouvel arbre.

    //// html | div.reponse
    On applique la règle en partant du bas&nbsp;:

    * les nœuds `anosmie` dont les deux feuilles sont identiques (−/−, +/+) deviennent des feuilles&nbsp;: seuls les deux nœuds `anosmie` (−, +) restent&nbsp;;
    * le nœud `nausee` de la branche toux&nbsp;Oui / fievre&nbsp;Oui a alors deux feuilles + : il devient la feuille +&nbsp;;
    * plus aucune autre réduction n’est possible.

    ![](assets/25-NSIJ2JA1-3.2C.svg){ .center-img }
    /// caption
    Arbre réduit (taille 17)
    ///
    ////

1. Compléter la méthode `reduire` qui permet d’appliquer cette règle récursivement pour réduire la taille d’un arbre de décision binaire.

    ```python linenums="1"
    def reduire(self):
        """fonction récursive qui réduit la taille d'un arbre de
        décision sans changer les décisions prises"""
        if self.est_feuille():
             return
        self.gauche.reduire()
        self. ...
        if self.gauche.est_feuille() and ... \
           and ... == ... :
           self.valeur = ...
           self.gauche = ...
           self.droite = ...
    ```

    //// html | div.reponse
    ```python linenums="1"
    def reduire(self):
        """fonction récursive qui réduit la taille d'un arbre de
        décision sans changer les décisions prises"""
        if self.est_feuille():
             return
        self.gauche.reduire()
        self.droit.reduire()
        if self.gauche.est_feuille() and self.droit.est_feuille() \
           and self.gauche.valeur == self.droit.valeur :
           self.valeur = self.gauche.valeur
           self.gauche = None
           self.droit = None
    ```

    On réduit d’abord les deux sous-arbres, ce qui permet aux réductions de remonter dans l’arbre. Attention&nbsp;: l’attribut s’appelle `droit`&nbsp;; la ligne 12 de l’énoncé (`self.droite`) créerait un nouvel attribut sans supprimer le sous-arbre droit, et le nœud ne deviendrait pas une feuille.
    ////

</div>

### Partie C

Dans cette partie, on s’intéresse à l’intégrité et à la sécurité des données.

Sur les 15 chiffres du numéro de sécurité sociale, 2 servent à détecter les erreurs&nbsp;: étant donné le nombre `n` formé des 13 premiers chiffres, le nombre `k` formé des 2 derniers chiffres, appelé la clé, est choisi pour que `n+k` soit un multiple de 97.

Par exemple, 207053523800187 est bien formé car&nbsp;:

$$2070535238001 + 87 = 97 \times 21345724104$$

On rappelle que les opérateurs `%` et `//` permettent en Python d’obtenir respectivement le reste et le quotient dans une division euclidienne. Par exemple&nbsp;: `13 % 3` renvoie `1` et `13//3` renvoie `4` (car $13 = 3 \times 4 + 1$). On peut donc vérifier qu’un nombre entier $n$ est un multiple de $p$ en testant si le reste de la division de $n$ par $p$ vaut zéro.

<div class="sl-steps" start="13" markdown>

1. Recopier et compléter la fonction `verifie` suivante qui renvoie un booléen indiquant si un numéro de sécurité sociale représenté par un entier (type `int`) est bien formé.

    ```python linenums="1"
    def verifie(num_secu):
        n = num_secu // 100
        k = num_secu % 100
        return ...
    ```

    //// html | div.reponse
    ```python linenums="4"
        return (n + k) % 97 == 0
    ```
    ////

1. Compléter la fonction `cle` qui permet de renvoyer la clé `k` d’un numéro de sécurité sociale en prenant pour paramètre le nombre `n` formé des 13 premiers chiffres du numéro de sécurité sociale.

    ```python linenums="1"
    def cle(n):
        ...
    ```

    //// html | div.reponse
    Il faut ajouter à `n` ce qui lui manque pour atteindre le multiple de 97 suivant&nbsp;:

    ```python linenums="1"
    def cle(n):
        return 97 - n % 97
    ```

    Vérification&nbsp;: `2070535238001 % 97` vaut 10, et $97 - 10 = 87$. La clé obtenue est comprise entre 1 et 97, donc s’écrit bien avec 2 chiffres.
    ////

</div>
