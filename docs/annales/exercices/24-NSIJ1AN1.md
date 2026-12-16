---
hide:
  - navigation
---

[:lucide-arrow-left: Retour aux sujets](../index.md#sujets-2024){ .retour }

# Sujet 2024 Amérique du Nord Jour 1

/// html | div.pdf-links
[:lucide-file-down: Sujet complet](../pdfs/24-NSIJ1AN1.pdf){ download="24-NSIJ1AN1.pdf" }
[:lucide-file-down: Exercice 1](../pdfs/24-NSIJ1AN1-1.pdf){ download="24-NSIJ1AN1-1.pdf" }
[:lucide-file-down: Exercice 2](../pdfs/24-NSIJ1AN1-2.pdf){ download="24-NSIJ1AN1-2.pdf" }
[:lucide-file-down: Exercice 3](../pdfs/24-NSIJ1AN1-3.pdf){ download="24-NSIJ1AN1-3.pdf" }
///


## Exercice 1 – Ordonnancement et interblocage

*Cet exercice porte sur la programmation Python, la programmation orientée objet, les structures de données (file), l’ordonnancement et l’interblocage.*

On s’intéresse aux processus et à leur ordonnancement au sein d’un système d’exploitation. On considère ici qu’on utilise un monoprocesseur.

<div class="sl-steps" markdown>

1. Citer les trois états dans lesquels un processus peut se trouver.

    //// html | div.reponse
    * **Prêt**&nbsp;: le processus attend que le processeur lui soit attribué&nbsp;;
    * **élu**&nbsp;: le processus est en cours d’exécution sur le processeur&nbsp;;
    * **bloqué**&nbsp;: le processus attend une ressource (entrée-sortie, fichier, etc.).
    ////

</div>

On veut simuler cet ordonnancement avec des objets. Pour ce faire, on dispose déjà de la classe `Processus` dont voici la documentation&nbsp;:

```text
Classe Processus:

p = Processus(nom: str, duree: int)
    Crée un processus de nom <nom> et de durée <duree> (exprimée en
    cycles d'ordonnancement)

p.execute_un_cycle()
    Exécute le processus donné pendant un cycle.

p.est_fini()
    Renvoie True si le processus est terminé, False sinon.
```

Pour simplifier, on ne s’intéresse pas aux ressources qu’un processus pourrait acquérir ou libérer.

<div class="sl-steps" start="2" markdown>

1. Citer les deux seuls états possibles pour un processus dans ce contexte.

    //// html | div.reponse
    **Prêt** et **élu**&nbsp;: sans ressource à attendre, un processus ne peut jamais être bloqué.
    ////

</div>

Pour mettre en place l’ordonnancement, on décide d’utiliser une file, instance de la classe `File` ci-dessous.

```python linenums="1"
class File:
    def __init__(self):
        """ Crée une file vide """
        self.contenu = []

    def enfile(self, element):
        """ Enfile element dans la file """
        self.contenu.append(element)

    def defile(self):
        """ Renvoie le premier élément de la file et l'enlève de la file """
        return self.contenu.pop(0)

    def est_vide(self):
        """ Renvoie True si la file est vide, False sinon """
        return self.contenu == []
```

Lors de la phase de tests, on se rend compte que le code suivant produit une erreur&nbsp;:

```python linenums="1"
f = File()
print(f.defile())
```

<div class="sl-steps" start="3" markdown>

1. Rectifier sur votre copie le code de la classe `File` pour que la fonction `defile` renvoie `None` lorsque la file est vide.

    //// html | div.reponse
    `pop(0)` sur une liste vide lève une `IndexError`&nbsp;; on teste d’abord si la file est vide&nbsp;:

    ```python linenums="10"
        def defile(self):
            """ Renvoie le premier élément de la file et l'enlève de la file """
            if self.est_vide():
                return None
            return self.contenu.pop(0)
    ```
    ////

</div>

On se propose d’ordonnancer les processus avec une méthode du type *tourniquet* telle qu’à chaque cycle&nbsp;:

* si un nouveau processus est créé, il est mis dans la file d’attente&nbsp;;
* ensuite, on défile un processus de la file d’attente et on l’exécute pendant un cycle&nbsp;;
* si le processus exécuté n’est pas terminé, on le replace dans la file.

Par exemple, avec les processus suivants

<div class="center-table" markdown>

| processus | cycle de création | durée en cycles |
|:---------:|:-----------------:|:---------------:|
| A         | 2                 | 3               |
| B         | 1                 | 4               |
| C         | 4                 | 3               |
| D         | 0                 | 5               |

</div>
/// caption
Liste des processus
///

On obtient le chronogramme ci-dessous&nbsp;:

![](assets/24-NSIJ1AN1-1.1.svg){ .center-img }
/// caption
Figure 1. Chronogramme pour les processus A, B, C et D
///

Pour décrire les processus et le moment de leur création, on utilise le code suivant, dans lequel `depart_proc` associe à un cycle donné le processus qui sera créé à ce moment&nbsp;:

```python linenums="1"
p1 = Processus("p1", 4)
p2 = Processus("p2", 3)
p3 = Processus("p3", 5)
p4 = Processus("p4", 3)
depart_proc = {0: p1, 1: p3, 2: p2, 3: p4}
```

Il s’agit d’une modélisation de la situation précédente où un seul processus peut être créé lors d’un cycle donné.

<div class="sl-steps" start="4" markdown>

1. Recopier et compléter sur votre copie le chronogramme ci-dessous pour les processus `p1`, `p2`, `p3` et `p4`.

    ![](assets/24-NSIJ1AN1-1.2.svg){ .center-img }
    /// caption
    Figure 2. Chronogramme pour les processus p1, p2, p3 et p4
    ///

    //// html | div.reponse
    État de la file (tête à gauche) après l’éventuelle arrivée d’un processus, avant l’élection&nbsp;:

    * cycle 0&nbsp;: [p1] → p1 élu&nbsp;;
    * cycle 1&nbsp;: [p1, p3] → p1&nbsp;;
    * cycle 2&nbsp;: [p3, p1, p2] → p3&nbsp;;
    * cycle 3&nbsp;: [p1, p2, p3, p4] → p1&nbsp;;
    * puis la file tourne&nbsp;: p2, p3, p4, p1 (p1 terminé au cycle 7), p2, p3, p4, p2 (terminé), p3, p4 (terminé), p3 (terminé au cycle 14).

    ![](assets/24-NSIJ1AN1-1.2C.svg){ .center-img }
    ////

</div>

Pour mettre en place l’ordonnancement suivant cette méthode, on écrit la classe `Ordonnanceur` dont voici un code incomplet (l’attribut `temps` correspond au cycle en cours)&nbsp;:

```python linenums="1"
class Ordonnanceur:

    def __init__(self):
        self.temps = 0
        self.file = File()

    def ajoute_nouveau_processus(self, proc):
        '''Ajoute un nouveau processus dans la file de
          l'ordonnanceur. '''
        ...

    def tourniquet(self):
        '''Effectue une étape d'ordonnancement et renvoie le nom
          du processus élu.'''
        self.temps += 1
        if not self.file.est_vide():
            proc = ...
            ...
            if not proc.est_fini():
                ...
            return proc.nom
        else:
            return None
```

<div class="sl-steps" start="5" markdown>

1. Compléter le code ci-dessus.

    //// html | div.reponse
    ```python linenums="7" hl_lines="4 11 12 14"
        def ajoute_nouveau_processus(self, proc):
            '''Ajoute un nouveau processus dans la file de
              l'ordonnanceur. '''
            self.file.enfile(proc)

        def tourniquet(self):
            '''Effectue une étape d'ordonnancement et renvoie le nom
              du processus élu.'''
            self.temps += 1
            if not self.file.est_vide():
                proc = self.file.defile()
                proc.execute_un_cycle()
                if not proc.est_fini():
                    self.file.enfile(proc)
                return proc.nom
            else:
                return None
    ```
    ////

</div>

À chaque appel de la méthode `tourniquet`, celle-ci renvoie soit le nom du processus qui a été élu, soit `None` si elle n’a pas trouvé de processus en cours.

<div class="sl-steps" start="6" markdown>

1. Écrire un programme qui&nbsp;:

    * utilise les variables `p1`, `p2`, `p3`, `p4` et `depart_proc` définies précédemment&nbsp;;
    * crée un ordonnanceur&nbsp;;
    * ajoute un nouveau processus à l’ordonnanceur lorsque c’est le moment&nbsp;;
    * affiche le processus choisi par l’ordonnanceur&nbsp;;
    * s’arrête lorsqu’il n’y a plus de processus à exécuter.

    //// html | div.reponse
    On s’arrête lorsque la file est vide et qu’aucun processus ne doit plus être créé&nbsp;:

    ```python
    ordo = Ordonnanceur()
    dernier_depart = max(depart_proc)
    while not (ordo.file.est_vide() and ordo.temps > dernier_depart):
        if ordo.temps in depart_proc:
            ordo.ajoute_nouveau_processus(depart_proc[ordo.temps])
        print(ordo.tourniquet())
    ```

    `ordo.temps` vaut le numéro du cycle en cours avant l’appel à `tourniquet`, qui l’incrémente.
    ////

</div>

Dans la situation donnée en exemple (voir Figure 1), il s’avère qu’en fait les processus utilisent des ressources comme&nbsp;:

* un fichier commun aux processus&nbsp;;
* le clavier de l’ordinateur&nbsp;;
* le processeur graphique (GPU)&nbsp;;
* le port 25000 de la connexion Internet.

Voici le détail de ce que fait chaque processus&nbsp;:

<div class="center-table" markdown>

| A                 | B                   | C                 | D                   |
|:------------------|:--------------------|:------------------|:--------------------|
| acquérir le GPU   | acquérir le clavier | acquérir le port  | acquérir le fichier |
| faire des calculs | acquérir le fichier | faire des calculs | faire des calculs   |
| libérer le GPU    | libérer le clavier  | libérer le port   | acquérir le clavier |
|                   | libérer le fichier  |                   | libérer le clavier  |
|                   |                     |                   | libérer le fichier  |

</div>
/// caption
Liste des processus
///

<div class="sl-steps" start="7" markdown>

1. Montrer que l’ordre d’exécution donné en exemple aboutit à une situation d’interblocage.

    //// html | div.reponse
    On suppose qu’un cycle exécute une instruction. D’après la figure 1&nbsp;:

    * cycles 0 et 1&nbsp;: D acquiert le **fichier**, puis fait ses calculs&nbsp;;
    * cycle 2&nbsp;: B acquiert le **clavier**&nbsp;;
    * cycle 3&nbsp;: D demande le clavier, détenu par B&nbsp;: D est bloqué&nbsp;;
    * cycle 4&nbsp;: A acquiert le GPU&nbsp;;
    * cycle 5&nbsp;: B demande le fichier, détenu par D&nbsp;: B est bloqué.

    D attend le clavier, que B ne libérera qu’après avoir obtenu le fichier. B attend le fichier, que D ne libérera qu’après avoir obtenu le clavier. Chacun attend une ressource détenue par l’autre&nbsp;: c’est un **interblocage**, et ni B ni D ne pourra se terminer.
    ////

</div>

## Exercice 2 – Graphe d’un groupe d’amis

*Cet exercice porte sur les graphes.*

Dans cet exercice, on modélise un groupe de personnes à l’aide d’un graphe.

Le groupe est constitué de huit personnes (Anas, Emma, Gabriel, Jade, Lou, Milo, Nina et Yanis) qui possèdent entre elles les relations suivantes&nbsp;:

* Gabriel est ami avec Jade, Yanis, Nina et Milo&nbsp;;
* Jade est amie avec Gabriel, Yanis, Emma et Lou&nbsp;;
* Yanis est ami avec Gabriel, Jade, Emma, Nina, Milo et Anas&nbsp;;
* Emma est amie avec Jade, Yanis et Nina&nbsp;;
* Nina est amie avec Gabriel, Yanis et Emma&nbsp;;
* Milo est ami avec Gabriel, Yanis et Anas&nbsp;;
* Anas est ami avec Yanis et Milo&nbsp;;
* Lou est amie avec Jade.

### Partie A&nbsp;: Matrice d’adjacence

On choisit de représenter cette situation par un graphe dont les sommets sont les personnes et les arêtes représentent les liens d’amitié.

<div class="sl-steps" markdown>

1. Dessiner sur votre copie ce graphe en représentant chaque personne par la première lettre de son prénom entourée d’un cercle et où un lien d’amitié est représenté par un trait entre deux personnes.

    //// html | div.reponse
    ![](assets/24-NSIJ1AN1-2.1C.svg){ .center-img }
    ////

</div>

Une matrice d’adjacence est un tableau à deux entrées dans lequel on trouve en lignes et en colonnes les sommets du graphe.

Un lien d’amitié sera représenté par la valeur 1 à l’intersection de la ligne et de la colonne qui représentent les deux amis alors que l’absence de lien d’amitié sera représentée par un 0.

<div class="sl-steps" start="2" markdown>

1. Recopier et compléter l’implémentation de la déclaration de la matrice d’adjacence du graphe.

    ```python
    # sommets :     G, J, Y, E, N, M, A, L
    matrice_adj = [[0, 1, 1, 0, 1, 1, 0, 0], # G
                   [......................], # J
                   [......................], # Y
                   [......................], # E
                   [......................], # N
                   [......................], # M
                   [......................], # A
                   [......................]] # L
    ```

    //// html | div.reponse
    ```python
    # sommets :     G, J, Y, E, N, M, A, L
    matrice_adj = [[0, 1, 1, 0, 1, 1, 0, 0], # G
                   [1, 0, 1, 1, 0, 0, 0, 1], # J
                   [1, 1, 0, 1, 1, 1, 1, 0], # Y
                   [0, 1, 1, 0, 1, 0, 0, 0], # E
                   [1, 0, 1, 1, 0, 0, 0, 0], # N
                   [1, 0, 1, 0, 0, 0, 1, 0], # M
                   [0, 0, 1, 0, 0, 1, 0, 0], # A
                   [0, 1, 0, 0, 0, 0, 0, 0]] # L
    ```

    La matrice est symétrique, car l’amitié est réciproque.
    ////

</div>

On dispose de la liste suivante qui identifie les sommets du graphe&nbsp;:

```python
sommets = ['G', 'J', 'Y', 'E', 'N', 'M', 'A', 'L']
```

On dispose d’une fonction `position(l, s)` qui prend en paramètres une liste de sommets `l` et un nom de sommet `s` et qui renvoie la position du sommet `s` dans la liste `l` s’il est présent et `None` sinon.

<div class="sl-steps" start="3" markdown>

1. Indiquer quel seront les retours de l’exécution des instructions suivantes&nbsp;:

    ```pycon
    >>> position(sommets, 'G')
    >>> position(sommets, 'Z')
    ```

    //// html | div.reponse
    `position(sommets, 'G')` renvoie `0` (premier élément)&nbsp;; `position(sommets, 'Z')` renvoie `None` (la console n’affiche alors rien).
    ////

1. Recopier et compléter le code de la fonction `nb_amis(L, m, s)` qui prend en paramètres une liste de noms de sommets `L`, une matrice d’adjacence `m` d’un graphe et un nom de sommet `s` et qui renvoie le nombre d’amis du sommet `s` s’il est présent dans `L` et `None` sinon.

    ```python linenums="1"
    def nb_amis(L, m, s):
        pos_s = ...
        if pos_s == None:
            return ...
        amis = 0
        for i in range(len(m)):
            amis += ...
        return ...
    ```

    //// html | div.reponse
    ```python linenums="1" hl_lines="2 4 7 8"
    def nb_amis(L, m, s):
        pos_s = position(L, s)
        if pos_s == None:
            return None
        amis = 0
        for i in range(len(m)):
            amis += m[pos_s][i]
        return amis
    ```
    ////

1. Indiquer quel est le retour de l’exécution de la commande suivante&nbsp;:

    ```pycon
    >>> nb_amis(sommets, matrice_adj, 'G')
    ```

    //// html | div.reponse
    `4` (Jade, Yanis, Nina et Milo).
    ////

</div>

### Partie B&nbsp;: Dictionnaire de listes d’adjacence

<div class="sl-steps" start="6" markdown>

1. Dans un dictionnaire Python `{c : v}`, indiquer ce que représentent `c` et `v`.

    //// html | div.reponse
    `c` est une **clé** et `v` la **valeur** associée à cette clé. Ici, chaque clé est un sommet et sa valeur la liste de ses voisins.
    ////

</div>

On appelle `graphe` le dictionnaire de listes d’adjacence associé au graphe des amis. On rappelle que Gabriel est ami avec Jade, Yanis, Nina et Milo.

```python
graphe = {'G' : ['J', 'Y', 'N', 'M'],
          'J' : ...
          ...
         }
```

<div class="sl-steps" start="7" markdown>

1. Recopier et compléter le dictionnaire de listes d’adjacence `graphe` sur votre copie pour qu’il modélise complètement le groupe d’amis.

    //// html | div.reponse
    ```python
    graphe = {'G' : ['J', 'Y', 'N', 'M'],
              'J' : ['G', 'Y', 'E', 'L'],
              'Y' : ['G', 'J', 'E', 'N', 'M', 'A'],
              'E' : ['J', 'Y', 'N'],
              'N' : ['G', 'Y', 'E'],
              'M' : ['G', 'Y', 'A'],
              'A' : ['Y', 'M'],
              'L' : ['J']
             }
    ```
    ////

1. Écrire le code de la fonction `nb_amis(d, s)` qui prend en paramètres un dictionnaire d’adjacence `d` et un nom de sommet `s` et qui renvoie le nombre d’amis du nom de sommet `s`. On suppose que `s` est bien dans `d`.

    Par exemple&nbsp;:

    ```pycon
    >>> nb_amis(graphe, 'L')
    1
    ```

    //// html | div.reponse
    ```python
    def nb_amis(d, s):
        return len(d[s])
    ```
    ////

</div>

Milo s’est fâché avec Gabriel et Yanis tandis qu’Anas s’est fâché avec Yanis. Le dictionnaire d’adjacence du graphe qui modélise cette nouvelle situation est donné ci-dessous&nbsp;:

```python
graphe = {'G' : ['J', 'N'],
          'J' : ['G', 'Y', 'E', 'L'],
          'Y' : ['J', 'E', 'N'],
          'E' : ['J', 'Y', 'N'],
          'N' : ['G', 'Y', 'E'],
          'M' : ['A'],
          'A' : ['M'],
          'L' : ['J']
        }
```

Pour établir la liste du cercle d’amis d’un sommet, on utilise un parcours en profondeur du graphe à partir de ce sommet. On appelle cercle d’amis de Nom toute personne atteignable dans le graphe à partir de Nom.

<div class="sl-steps" start="9" markdown>

1. Donner la liste du cercle d’amis de Lou.

    //// html | div.reponse
    Depuis L, on atteint J, puis G, Y et E, puis N&nbsp;; M et A forment un groupe séparé. Le cercle d’amis de Lou est&nbsp;: L, J, G, N, Y, E (dans l’ordre du parcours en profondeur), c’est-à-dire tout le monde sauf Milo et Anas.
    ////

</div>

Un algorithme possible de parcours en profondeur de graphe est donné ci-dessous&nbsp;:

```text
visités = liste vide des sommets déjà visités

fonction parcours_en_profondeur(d, s)
    ajouter s à la liste visités
    pour tous les sommets voisins v de s :
        si v n'est pas dans la liste visités :
            parcours_en_profondeur(d, v)
    retourner la liste visités
```

<div class="sl-steps" start="10" markdown>

1. Recopier et compléter le code de la fonction `parcours_en_profondeur(d, s)` qui prend en paramètres un dictionnaire d’adjacence `d` et un sommet `s` et qui renvoie la liste des sommets issue du parcours en profondeur du graphe modélisé par `d` à partir du sommet `s`.

    ```python linenums="1"
    def parcours_en_profondeur(d, s, visites = []):
        ...
        for v in d[s]:
            ...
                parcours_en_profondeur(d, v)
        ...
    ```

    //// html | div.reponse
    ```python linenums="1" hl_lines="2 4 5 6"
    def parcours_en_profondeur(d, s, visites = []):
        visites.append(s)
        for v in d[s]:
            if v not in visites:
                parcours_en_profondeur(d, v, visites)
        return visites
    ```

    Il vaut mieux transmettre `visites` lors de l’appel récursif. Le code du sujet (`parcours_en_profondeur(d, v)`) fonctionne aussi, mais seulement parce que la valeur par défaut `[]` est une liste unique, partagée par tous les appels. Ce partage rend d’ailleurs un second appel incorrect, car il repartirait de la liste du premier&nbsp;; on peut préférer `visites=None`, avec `if visites is None: visites = []`.
    ////

</div>

## Exercice 3 – Flashcards

*Cet exercice porte sur la programmation Python, la modularité, les bases de données relationnelles et les requêtes SQL.*

Une *flashcard*, autrement appelée carte de mémorisation, est une carte papier sur laquelle se trouve au recto une question et au verso la réponse à cette question. On les utilise en lisant la question du recto puis en vérifiant notre réponse à celle du verso. Une étudiante souhaite réaliser des flashcards numériquement.

### Partie A

L’étudiante souhaite stocker les questions/réponses de ses flashcards dans un fichier au format csv. Ce format permet de stocker textuellement des données tabulaires. La première ligne du fichier contient les descripteurs&nbsp;: les noms des champs renseignés par la suite. Pour être en mesure de les identifier, chaque champ est séparé par un caractère appelé séparateur. C’est la virgule qui est le plus couramment utilisée, mais cela peut être d’autres caractères de ponctuation.

Le langage Python dispose d’un module natif nommé `csv` qui permet de traiter de tels fichiers. La méthode `DictReader` de ce module prend en argument un fichier csv et le séparateur utilisé. Elle permet d’extraire les données contenues dans le fichier. Voici un exemple de fonctionnement.

Fichier `exemple.csv`&nbsp;:

```text
champ1,champ2
a,7
b,8
c,9
```

Code Python&nbsp;:

```python
import csv
with open('exemple.csv','r') as fichier:
    donnees = list(csv.DictReader(fichier,delimiter=','))
print(donnees)
```

Affichage généré à l’exécution&nbsp;:

```text
[{'champ1': 'a', 'champ2': '7'},
 {'champ1': 'b', 'champ2': '8'},
 {'champ1': 'c', 'champ2': '9'}]
```

Voici un extrait du fichier `flashcards.csv` réalisé par l’étudiante&nbsp;:

```text
discipline;chapitre;question;réponse
histoire;crise de 1929;jeudi noir - date;24 octobre 1929
histoire;crise de 1929;jeudi noir - quoi;krach boursier
histoire;2GM;l’Axe;Allemagne, Italie, Japon
histoire;2GM;les Alliés;Chine, États-Unis, France, Royaume-Uni, URSS
histoire;2GM;Pearl Harbor - date;7 décembre 1941
philosophie;travail;Marx;aliénanation de l'ouvrier
philosophie;travail;Beauvoir;donne de la valeur à l'homme
philosophie;travail;Locke;permet de fonder le droit de propriété
philosophie;travail;Crawford;satisfaction et estime de soi
```

<div class="sl-steps" markdown>

1. Donner le séparateur choisi par l’étudiante pour son fichier `flashcards.csv`.

    //// html | div.reponse
    Le point-virgule `;`.
    ////

1. Justifier pourquoi l’étudiante a choisi ce séparateur.

    //// html | div.reponse
    Certaines réponses contiennent des virgules (par exemple «&nbsp;Allemagne, Italie, Japon&nbsp;»). Avec la virgule comme séparateur, ces réponses seraient découpées en plusieurs champs. Le point-virgule n’apparaît dans aucune donnée.
    ////

</div>

Voici le code écrit par l’étudiante pour utiliser ses flashcards.

```python linenums="1"
import csv
import time

def charger(nom_fichier):
    with ...
        donnees = ...
    return ...

def choix_discipline(donnees):
    disciplines = []
    for i in range(len(donnees)):
        disc = donnees[i]['discipline']
        if not disc in disciplines:
            disciplines.append(disc)
    for i in range(len(disciplines)):
        print(i + 1, disciplines[i])
    num_disc = int(input('numéro de la discipline ? '))
    return disciplines[num_disc - 1]

def choix_chapitre(donnees, disc):
    chapitres = []
    for i in range(len(donnees)):
        if flashcard[i]['discipline'] == disc:
            ch = flashcard[i]['chapitre']
            if not ch in chapitres:
                chapitres.append(ch)
    for i in range(len(chapitres)):
        print(i +1, chapitres[i])
    num_ch = int(input('numéro du chapitre ? '))
    return chapitres[num_ch - 1]

def entrainement(donnees, disc, ch):
    for i in range(len(donnees)):
        if donnees[i]['discipline'] == disc \
        and donnees[i]['chapitre'] == ch:
            print('QUESTION : ', donnees[i]['question'])
            time.sleep(5)
            print(donnees[i]['réponse'])
            time.sleep(1)

flashcard = ...
d = ...
c = ...
entrainement(...)
```

<div class="sl-steps" start="3" markdown>

1. Recopier et compléter le code de la fonction `charger(nom_fichier)` qui lit le fichier dont le nom est fourni en argument et qui renvoie les données lues sous la forme d’un dictionnaire comme dans l’exemple fourni précédemment.

    //// html | div.reponse
    ```python linenums="4"
    def charger(nom_fichier):
        with open(nom_fichier, 'r') as fichier:
            donnees = list(csv.DictReader(fichier, delimiter=';'))
        return donnees
    ```

    Comme dans l’exemple, on obtient en fait une **liste** de dictionnaires (un par ligne). On peut ajouter `encoding='utf-8'` à `open` pour les caractères accentués.
    ////

1. Le module `time` est importé à la ligne 2 de ce programme. Quelle est la méthode du module `time` utilisée dans ce code&nbsp;?

    //// html | div.reponse
    La fonction `sleep` (`time.sleep(5)` et `time.sleep(1)`), qui suspend l’exécution pendant le nombre de secondes indiqué.
    ////

1. Donner le type de la variable `donnees[i]` (par exemple ligne 12).

    //// html | div.reponse
    `donnees[i]` est un **dictionnaire** (`dict`), dont les clés sont les descripteurs `'discipline'`, `'chapitre'`, `'question'` et `'réponse'`.
    ////

1. Recopier et compléter les lignes 41 à 44.

    //// html | div.reponse
    ```python linenums="41"
    flashcard = charger('flashcards.csv')
    d = choix_discipline(flashcard)
    c = choix_chapitre(flashcard, d)
    entrainement(flashcard, d, c)
    ```

    Remarque&nbsp;: `choix_chapitre` utilise la variable globale `flashcard` au lieu de son paramètre `donnees` (lignes 23 et 24). Le programme ne fonctionne donc que si la variable globale s’appelle bien `flashcard`&nbsp;; il faudrait corriger ces lignes.
    ////

</div>

### Partie B

Pour améliorer sa mémorisation sur le long terme, l’étudiante décide de mettre en œuvre le concept des boites de Leitner. Dans cette méthode, il s’agit d’espacer dans le temps la révision des flashcards si l’étudiante répond correctement. Elle imagine donc une base de données qui lui permettra de conserver pour chaque question la date à laquelle elle doit de nouveau être posée. Elle décide que les questions seront réparties en 5 boites. Initialement, tous les questions seront placées dans la boite 1. Les questions de la boite 1 sont posées tous les jours, celles de la boite 2 tous les deux jours, celles de la boite 3 tous les quatre jours, celles de la boite 4 tous les huit jours et celles de la boite 5 tous les quinze jours. Si l’étudiante donne la bonne réponse à une question et que la question n’appartient pas à la boite 5, son numéro de boite est incrémenté (augmenté de 1). Si l’étudiante ne donne pas la bonne réponse, la question revient dans la boite 1.

Elle met en œuvre une base de données relationnelle contenant 4 tables `discipline`, `chapitre`, `boite` et `question`.

La table `discipline` contient la liste des disciplines étudiées. Elle a deux attributs&nbsp;:

* `id`, de type `INT`, l’identifiant de la discipline qui est une clé primaire pour cette table&nbsp;;
* `lib`, de type `TEXT`, le libellé de la discipline.

La table `chapitre` contient la liste des chapitres des disciplines étudiées. Elle a trois attributs&nbsp;:

* `id`, de type `INT`, l’identifiant du chapitre qui est une clé primaire pour cette table&nbsp;;
* `lib`, de type `TEXT`, le libellé du chapitre&nbsp;;
* `id_disc`, de type `INT`, l’identifiant de la discipline à laquelle appartient ce chapitre.

La table `boite` contient l’ensemble des cinq boites existantes. Elle a trois attributs&nbsp;:

* `id`, de type `INT`, l’identifiant numéro de la boite qui est une clé primaire pour cette table&nbsp;;
* `lib`, de type `TEXT`, le libellé de la boite&nbsp;;
* `frequence`, de type `INT`, indiquant le nombre de jours séparant deux interrogations d’une question appartenant à cette boite.

La table `flashcard` contient les questions-réponses. Elle a six attributs&nbsp;:

* `id`, de type `INT`, l’identifiant de la flashcard qui est une clé primaire pour cette table&nbsp;;
* `id_ch`, de type `INT`, l’identifiant du chapitre auquel appartient la flashcard&nbsp;;
* `id_boite`, de type `INT`, l’identifiant numéro de la boite de la flashcard&nbsp;;
* `question`, de type `TEXT`, le texte au recto de la flashcard&nbsp;;
* `reponse`, de type `TEXT`, le texte au verso de la flashcard&nbsp;;
* `date_interro`, de type `DATE`, la date de la prochaine interrogation pour cette question.

Initialement `date_interro` sera la date d’insertion de la question dans la base de données.

<div class="center-table" markdown>

| id | lib                   | frequence |
|:--:|:----------------------|:---------:|
| 1  | tous les jours        | 1         |
| 2  | tous les deux jours   | 2         |
| 3  | tous les quatre jours | 4         |
| 4  | tous les huit jours   | 8         |

</div>
/// caption
Table boite
///

<div class="sl-steps" start="7" markdown>

1. Écrire une requête SQL qui complète la table `boite` et insère la boite 5 de libellé `'tous les quinze jours'` et de fréquence 15.

    //// html | div.reponse
    ```sql
    INSERT INTO boite VALUES (5, 'tous les quinze jours', 15);
    ```
    ////

</div>

Une requête sur la table `flashcard` affiche l’enregistrement suivant&nbsp;:

```text
5, 2, 1, Pearl Harbor – date, 6 décembre 1941
```

<div class="sl-steps" start="8" markdown>

1. Écrire une requête SQL pour mettre à jour la date de Pearl Harbor renvoyée. La bonne date est le 7 décembre 1941.

    //// html | div.reponse
    C’est l’attribut `reponse` de la flashcard d’identifiant 5 qu’il faut corriger&nbsp;:

    ```sql
    UPDATE flashcard
    SET reponse = '7 décembre 1941'
    WHERE id = 5;
    ```
    ////

1. Écrire une requête SQL qui permet d’obtenir la liste des libellés des disciplines.

    //// html | div.reponse
    ```sql
    SELECT lib FROM discipline;
    ```
    ////

1. Écrire une requête SQL qui permet d’obtenir la liste des libellés des chapitres de la discipline `'histoire'`.

    //// html | div.reponse
    ```sql
    SELECT chapitre.lib
    FROM chapitre
    JOIN discipline ON chapitre.id_disc = discipline.id
    WHERE discipline.lib = 'histoire';
    ```
    ////

1. Écrire une requête SQL qui permet d’obtenir la liste des identifiants des flashcards de la discipline `'histoire'`.

    //// html | div.reponse
    ```sql
    SELECT flashcard.id
    FROM flashcard
    JOIN chapitre ON flashcard.id_ch = chapitre.id
    JOIN discipline ON chapitre.id_disc = discipline.id
    WHERE discipline.lib = 'histoire';
    ```
    ////

1. Écrire une requête SQL pour supprimer toutes les flashcards de la boite d’identifiant 3.

    //// html | div.reponse
    ```sql
    DELETE FROM flashcard WHERE id_boite = 3;
    ```

    (La quatrième table, appelée `question` dans la phrase d’introduction, est la table `flashcard`.)
    ////

</div>
