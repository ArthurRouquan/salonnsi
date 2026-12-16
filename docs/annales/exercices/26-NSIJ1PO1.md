---
hide:
  - navigation
---

[:lucide-arrow-left: Retour aux sujets](../index.md#sujets-2026){ .retour }

# Sujet 2026 Polynésie Jour 1

/// html | div.pdf-links
[:lucide-file-down: Sujet complet](../pdfs/26-NSIJ1PO1.pdf){ download="26-NSIJ1PO1.pdf" }
[:lucide-file-down: Exercice 1](../pdfs/26-NSIJ1PO1-1.pdf){ download="26-NSIJ1PO1-1.pdf" }
[:lucide-file-down: Exercice 2](../pdfs/26-NSIJ1PO1-2.pdf){ download="26-NSIJ1PO1-2.pdf" }
[:lucide-file-down: Exercice 3](../pdfs/26-NSIJ1PO1-3.pdf){ download="26-NSIJ1PO1-3.pdf" }
///


## Exercice 1 – Suite de Fibonacci

*Cet exercice porte sur la notion de complexité.*

On définit une suite d’entiers $U_n$ de la façon suivante&nbsp;:

$$U_0 = 0, \quad U_1 = 1, \quad U_n = U_{n-1} + U_{n-2} \text{ pour tout } n \geq 2.$$

Les premières valeurs de cette suite sont donc les suivantes&nbsp;: $U_0 = 0$, $U_1 = 1$, $U_2 = 1$, $U_3 = 2$, $U_4 = 3$, $U_5 = 5$.

On donne la fonction suivante permettant de calculer les termes de cette suite&nbsp;:

<div class="sl-steps" markdown>

1. Compléter la fonction récursive `suite` qui prend en paramètre un entier `n` et renvoie la valeur de $U_n$.

    ```python linenums="1"
    def suite(n):
        if n < 2:
            valeur = ...
        else:
            valeur = suite(n - 1) + suite(...)
        return ...
    ```

    //// html | div.reponse
    ```python linenums="1"
    def suite(n):
        if n < 2:
            valeur = n
        else:
            valeur = suite(n - 1) + suite(n - 2)
        return valeur
    ```

    Pour $n < 2$, on a bien $U_0 = 0$ et $U_1 = 1$.
    ////

</div>

On appelle $p$ la fonction donnant le nombre d’additions à effectuer pour calculer le terme d’indice $n$ de la suite $U_n$ avec la fonction proposée ci-dessus. On peut montrer que cette fonction est la suivante&nbsp;:

$$\begin{cases} p(0) = 0 \\ p(1) = 0 \\ p(n) = 1 + p(n-1) + p(n-2) \text{ pour tout } n \geq 2 \end{cases}$$

<div class="sl-steps" start="2" markdown>

2. Écrire une fonction `nb_additions_suite` prenant en paramètre un entier $n$ et renvoyant la valeur de $p(n)$ où $p$ est la fonction définie ci-dessus.

    //// html | div.reponse
    ```python
    def nb_additions_suite(n):
        if n < 2:
            return 0
        return 1 + nb_additions_suite(n - 1) + nb_additions_suite(n - 2)
    ```
    ////

3. Calculer les valeurs $p(2)$, $p(4)$ et $p(7)$.

    //// html | div.reponse
    De proche en proche&nbsp;:

    * $p(2) = 1 + 0 + 0 = \mathbf{1}$&nbsp;;
    * $p(3) = 1 + 1 + 0 = 2$&nbsp;;
    * $p(4) = 1 + 2 + 1 = \mathbf{4}$&nbsp;;
    * $p(5) = 1 + 4 + 2 = 7$&nbsp;;
    * $p(6) = 1 + 7 + 4 = 12$&nbsp;;
    * $p(7) = 1 + 12 + 7 = \mathbf{20}$.
    ////

</div>

On propose une nouvelle fonction pour calculer les termes de la suite $U_n$&nbsp;:

```python linenums="1"
def suite2(n, valeurs_calculees = [0, 1]):
    if n < len(valeurs_calculees):
        valeur = valeurs_calculees[n]
    else:
        valeurs_calculees.append(suite2(n - 1, valeurs_calculees)
                                 + suite2(n - 2, valeurs_calculees))
    return valeurs_calculees[n]
```

<div class="sl-steps" start="4" markdown>

4. Recopier et compléter le tableau ci-dessous avec le nombre d’additions effectuées par la fonction `suite2` pour les calculs des premiers termes de la suite $U_n$.

    /// html | div.center-table
    | n | nombre d’additions |
    |:---:|:---:|
    | 2 | 1 |
    | 3 | 2 |
    | 4 | 3 |
    | 5 | |
    | 6 | |
    | 7 | |
    ///

    //// html | div.reponse
    Chaque terme $U_2, U_3, \dots, U_n$ n’est calculé qu’une seule fois, avec une addition&nbsp;: il y a $n - 1$ additions.

    /// html | div.center-table
    | n | nombre d’additions |
    |:---:|:---:|
    | 2 | 1 |
    | 3 | 2 |
    | 4 | 3 |
    | 5 | 4 |
    | 6 | 5 |
    | 7 | 6 |
    ///

    (Ces valeurs supposent un calcul en partant de la liste `[0, 1]`. En Python, la valeur par défaut `[0, 1]` est partagée entre les appels&nbsp;: lors d’appels successifs, les termes déjà calculés sont réutilisés et il y a encore moins d’additions.)
    ////

</div>

On appelle $q$ la fonction donnant le nombre d’additions à effectuer pour calculer le terme d’indice $n$ de la suite $U_n$ avec la fonction `suite2`.

<div class="sl-steps" start="5" markdown>

5. Expliquer pourquoi `suite2` est plus efficace que `suite` et donner le nom du procédé algorithmique utilisé pour obtenir cette efficacité.

    //// html | div.reponse
    La fonction `suite` recalcule de très nombreuses fois les mêmes termes&nbsp;: $p(n)$ croît de façon exponentielle (comme la suite elle-même). La fonction `suite2` stocke chaque terme calculé dans la liste `valeurs_calculees` et le réutilise ensuite&nbsp;: chaque terme n’est calculé qu’une fois et $q(n) = n - 1$, un coût linéaire.

    Ce procédé s’appelle la **mémoïsation**, utilisée en **programmation dynamique**.
    ////

6. Proposer une version itérative, non récursive, `suite3` du calcul des termes de la suite $U_n$.

    //// html | div.reponse
    ```python
    def suite3(n):
        a, b = 0, 1        # a = U_i et b = U_(i+1), pour i = 0
        for i in range(n):
            a, b = b, a + b
        return a
    ```
    ////

7. Expliquer pourquoi la version itérative est préférable à la version récursive pour obtenir un terme quelconque de la suite de $U_n$.

    //// html | div.reponse
    * La version récursive empile un appel par terme&nbsp;: pour un grand $n$ (environ 1000 en Python), on dépasse la taille maximale de la pile d’appels (`RecursionError`).
    * La version itérative fait aussi $n - 1$ additions, mais sans coût d’appels de fonctions et avec une mémoire constante (deux variables), alors que `suite2` conserve tous les termes.
    ////

</div>

## Exercice 2 – Annuaire téléphonique

*Cet exercice porte sur la programmation Python, la Programmation Orientée Objet, les arbres binaires de recherche, les dictionnaires et les traitements sur le fichier CSV.*

Dans le cadre d’un projet informatique, des étudiants sont chargés de développer une application console de gestion d’annuaire téléphonique. L’enseignant fournit un fichier contenant des contacts fictifs, chaque contact étant associé à un prénom (clé) et un numéro de téléphone (valeur). Le fichier des contacts est stocké dans la variable ci-dessous.

```python linenums="1"
contacts_fictifs = [
    {'Olivier': '01 23 45 67 89'},
    {'Benjamin': '06 12 34 56 78'},
    {'Sophie': '02 34 56 78 90'},
    {'Antoine': '09 87 65 43 21'},
    {'Eric': '03 45 67 89 01'},
    {'Roxanne': '07 45 67 89 01'},
    {'Victor': '03 56 78 90 12'},
    {'Emilie': '04 23 45 67 89'},
    {'Yann': '01 54 32 10 98'},
    {'Zoé': '05 23 45 67 89'}
]
```

Cette application permet d’ajouter, de rechercher des contacts par nom et d’afficher tous les contacts dans l’ordre alphabétique.

### Partie A

Un arbre binaire de recherche est utilisé pour stocker et gérer efficacement ces contacts.

Dans cet exercice, les arbres binaires de recherche ne peuvent pas comporter plusieurs fois la même clé.

Pour un arbre binaire de recherche limité à un nœud, on considère sa hauteur comme étant 1.

On considère l’arbre binaire de recherche suivant&nbsp;:

![](assets/26-NSIJ1PO1-2.1.svg){ .center-img }

<div class="sl-steps" markdown>

1. Donner la structure de données de la variable `contacts_fictifs`.

    //// html | div.reponse
    C’est une **liste** (tableau) de **dictionnaires**, chaque dictionnaire contenant une seule association prénom → numéro.
    ////

2. Justifier que l’arbre binaire ci-dessus est bien un arbre binaire de recherche pour l’ordre alphabétique.

    //// html | div.reponse
    Pour chaque nœud, toutes les clés de son sous-arbre gauche sont alphabétiquement avant la sienne et toutes celles de son sous-arbre droit après. Par exemple&nbsp;:

    * à gauche d’Olivier&nbsp;: Benjamin, Antoine, Eric, Emilie (avant O)&nbsp;; à droite&nbsp;: Sophie, Roxanne, Victor, Yann, Zoé (après O)&nbsp;;
    * Antoine < Benjamin < Emilie < Eric (Emilie est à gauche d’Eric car «&nbsp;Em&nbsp;» < «&nbsp;Er&nbsp;»)&nbsp;;
    * Roxanne < Sophie < Victor < Yann < Zoé.
    ////

3. Indiquer la racine de cet arbre, puis donner l’ensemble des feuilles de cet arbre.

    //// html | div.reponse
    La racine est Olivier. Les feuilles sont Antoine, Emilie, Roxanne et Zoé.
    ////

4. Donner la hauteur et la taille de l’arbre.

    //// html | div.reponse
    Hauteur&nbsp;: **5** (branche Olivier – Sophie – Victor – Yann – Zoé). Taille&nbsp;: **10** nœuds.
    ////

5. Citer l’avantage d’utiliser un arbre de recherche par rapport au type de données de la variable `contacts_fictifs`.

    //// html | div.reponse
    Dans la liste, rechercher un contact impose de parcourir les éléments un par un (coût linéaire en le nombre de contacts). Dans un arbre binaire de recherche, on descend une seule branche&nbsp;: le coût est proportionnel à la hauteur, de l’ordre de $\log_2 n$ si l’arbre est équilibré. De plus, l’ordre alphabétique s’obtient directement par un parcours.
    ////

6. Donner le sous arbre-droit du nœud Benjamin.

    //// html | div.reponse
    C’est l’arbre de racine Eric, qui a pour seul fils (gauche) Emilie.
    ////

</div>

On considère les classes suivantes&nbsp;:

```python linenums="1"
class Contact:
    def __init__(self, v_prenom, v_num_tel):
        self.prenom = v_prenom
        self.num_tel = v_num_tel

class Noeud:
    def __init__(self, v_contact, v_gauche=None, v_droite=None):
        self.contact = v_contact
        self.gauche = v_gauche
        self.droite = v_droite
```

<div class="sl-steps" start="7" markdown>

7. Parmi les trois instructions (A), (B) et (C) suivantes, écrire sur la copie la lettre correspondant à celle qui construit et stocke dans la variable `abr` le sous-arbre qui a pour racine Benjamin.

    Instruction A&nbsp;:

    ```pycon
    >>> abr = Noeud(Contact('Benjamin', '06 12 34 56 78'),
    Noeud(Contact('Antoine', '09 87 65 43 21')),
    Noeud(Contact('Emilie', '04 23 45 67 89'), Noeud(Contact('Eric', '03 45 67 89 01'))))
    ```

    Instruction B&nbsp;:

    ```pycon
    >>> abr = Noeud(Contact('Benjamin', '06 12 34 56 78'),
    Noeud(Contact('Antoine', '09 87 65 43 21')),
    Noeud(Contact('Eric', '03 45 67 89 01'), Noeud(Contact('Emilie', '04 23 45 67 89'))))
    ```

    Instruction C&nbsp;:

    ```pycon
    >>> abr = Noeud(Noeud(Contact('Benjamin', '06 12 34 56 78'),('Antoine', '09 87 65 43 21')),
    Noeud(Contact('Eric', '03 45 67 89 01'), ('Emilie', '04 23 45 67 89')))
    ```

    //// html | div.reponse
    **Instruction B**&nbsp;: Benjamin a pour fils gauche Antoine et pour fils droit Eric, dont le fils gauche est Emilie. L’instruction A inverse Eric et Emilie, et l’instruction C mélange nœuds, contacts et tuples.
    ////

</div>

On considère la classe suivante&nbsp;:

```python linenums="1"
class ContactManager:
    def __init__(self):
        self.root = None

    def inserer_contact(self, contact):
        self.root = self.inserer_recursive(self.root, contact)

    def inserer_recursive(self, noeud, contact):
        if noeud is None:
            return Noeud(contact)
        if contact.prenom < noeud.contact.prenom:
            noeud.gauche = self.inserer_recursive(noeud.gauche, contact)
        else:
            ...
        return noeud

    def trouver_contact(self, prenom):
        return self.trouver_recursive(self.root, prenom)

    def trouver_recursive(self, noeud, prenom):
        if noeud is None:
            return None
        ...
            return noeud.contact.num_tel
        elif prenom < noeud.contact.prenom:
            ...
        else:
            return self.trouver_recursive(noeud.droite, prenom)
```

<div class="sl-steps" start="8" markdown>

8. Donner les instructions à placer dans lignes 14, 23 et 26 pour compléter les méthodes `inserer_recursive` et `trouver_recursive`.

    //// html | div.reponse
    ```python linenums="14"
                noeud.droite = self.inserer_recursive(noeud.droite, contact)
    ```

    ```python linenums="23"
            if prenom == noeud.contact.prenom:
    ```

    ```python linenums="26"
                return self.trouver_recursive(noeud.gauche, prenom)
    ```
    ////

</div>

Dans le programme principal, on considère les instructions suivantes&nbsp;:

```python linenums="1"
# Création du gestionnaire de contacts
contact_manager = ContactManager()

# Insertion des contacts
contact_manager.inserer_contact(Contact('Olivier', '01 23 45 67 89'))
contact_manager.inserer_contact(Contact('Benjamin', '06 12 34 56 78'))
contact_manager.inserer_contact(Contact('Sophie', '02 34 56 78 90'))
contact_manager.inserer_contact(Contact('Antoine', '09 87 65 43 21'))
contact_manager.inserer_contact(Contact('Eric', '03 45 67 89 01'))
contact_manager.inserer_contact(Contact('Roxanne', '07 45 67 89 01'))
contact_manager.inserer_contact(Contact('Victor', '03 56 78 90 12'))
contact_manager.inserer_contact(Contact('Emilie', '04 23 45 67 89'))
contact_manager.inserer_contact(Contact('Yann', '01 54 32 10 98'))
contact_manager.inserer_contact(Contact('Zoé', '05 23 45 67 89'))
```

<div class="sl-steps" start="9" markdown>

9. En utilisant la variable `contact_manager` définie à la ligne 2, et en particulier sa méthode `trouver_contact` (de la classe `ContactManager`), écrire en langage Python une fonction `recherche_contact` qui prend en paramètre `prenom_recherche` une chaîne de caractère à rechercher et qui affichera dans la console les résultats suivants en fonction des cas&nbsp;:

    ```pycon
    >>> recherche_contact("Roxanne")
    Prénom recherché : Roxanne
    Roxanne : 07 45 67 89 01
    >>> recherche_contact("Adrien")
    Prénom recherché : Adrien
    Contact 'Adrien' introuvable
    ```

    //// html | div.reponse
    ```python
    def recherche_contact(prenom_recherche):
        print("Prénom recherché :", prenom_recherche)
        num_tel = contact_manager.trouver_contact(prenom_recherche)
        if num_tel is None:
            print("Contact '" + prenom_recherche + "' introuvable")
        else:
            print(prenom_recherche, ":", num_tel)
    ```
    ////

</div>

Dans le programme principal, on considère les instructions suivantes&nbsp;:

```python linenums="1"
print("Liste des contacts triés :")
affichage_contacts_trie(contact_manager.root)
```

On souhaite afficher dans la console, la liste des contacts dans l’ordre alphabétique sous la forme suivante&nbsp;:

```text
Liste des contacts triés :
Antoine : 09 87 65 43 21
Benjamin : 06 12 34 56 78
Emilie : 04 23 45 67 89
Eric : 03 45 67 89 01
Olivier : 01 23 45 67 89
Roxanne : 07 45 67 89 01
Sophie : 02 34 56 78 90
Victor : 03 56 78 90 12
Yann : 01 54 32 10 98
Zoé : 05 23 45 67 89
```

<div class="sl-steps" start="10" markdown>

10. Indiquer, en le justifiant, le type de parcours à utiliser pour afficher la liste des prénoms dans l’ordre alphabétique (parcours en largeur, parcours en profondeur dans l’ordre préfixe, parcours en profondeur dans l’ordre infixe, parcours en profondeur dans l’ordre postfixe).

    //// html | div.reponse
    Le **parcours en profondeur dans l’ordre infixe**&nbsp;: on affiche d’abord le sous-arbre gauche (les prénoms plus petits), puis le nœud, puis le sous-arbre droit (les prénoms plus grands). Dans un arbre binaire de recherche, ce parcours donne les clés dans l’ordre croissant.
    ////

11. Écrire les instructions des lignes 4 et 5 de la fonction récursive `affichage_contacts_trie` afin d’obtenir ce résultat.

    ```python linenums="1"
    def affichage_contacts_trie(noeud):
        """Afficher les contacts triés par nom"""
        if noeud is not None:
            ...
            ...
            affichage_contacts_trie(noeud.droite)
    ```

    //// html | div.reponse
    ```python linenums="4"
            affichage_contacts_trie(noeud.gauche)
            print(noeud.contact.prenom, ":", noeud.contact.num_tel)
    ```
    ////

</div>

## Exercice 3 – Chatbot

*Cet exercice porte sur le paradigme «&nbsp;Programmation orientée objet&nbsp;», les bases de données et les arbres binaires de recherche.*

**Introduction&nbsp;:** au cœur du développement technologique, les interfaces conversationnelles, ou chatbots, jouent un rôle de plus en plus important dans l’interaction avec les utilisateurs. La start-up OpenChat souhaite développer un chatbot qui utilise une base de données pour stocker des questions et les réponses associées.

### Partie 1&nbsp;: structures de données

On souhaite créer une classe `Chatbot` ayant un attribut `base_donnees` initialisé comme un dictionnaire vide.

On utilisera ensuite l’attribut `base_donnees` qui permettra de stocker les questions en tant que clés du dictionnaire et les réponses à ces questions en tant que valeurs associées à ses clés.

On définit également deux méthodes permettant de faire fonctionner le chatbot.

* Une méthode `ajouter_question_reponse` permet l’ajout dans le dictionnaire `base_donnees` de la valeur `reponse` associée à la clé `question`.
* Une méthode `repondre` renvoie la réponse associée à une question.

<div class="sl-steps" markdown>

1. Recopier et compléter les lignes 3 et 6 dans le constructeur de la classe `Chatbot` et dans la méthode `ajouter_question_reponse`.

    ```python linenums="1"
    class Chatbot:
        def __init__(self):
            self.base_donnees = ... # à compléter

        def ajouter_question_reponse(self, question, reponse):
            self.base_donnees[question] = ... # à compléter

        def repondre(self, question):
            return self.base_donnees[question]
    ```

    //// html | div.reponse
    ```python linenums="3"
            self.base_donnees = {}
    ```

    ```python linenums="6"
            self.base_donnees[question] = reponse
    ```
    ////

</div>

Nous allons maintenant illustrer quelques interactions possibles entre un utilisateur et le chatbot, en se basant sur la classe précédemment définie.

<div class="sl-steps" start="2" markdown>

2. Écrire les lignes de code permettant d’instancier un objet `Bot1` de la classe `Chatbot` et d’ajouter à son dictionnaire l’interaction&nbsp;:

    Question&nbsp;: «&nbsp;Bonjour, comment vas-tu&nbsp;?&nbsp;» Réponse&nbsp;: «&nbsp;Bonjour, je vais bien, merci.&nbsp;»

    //// html | div.reponse
    ```python
    Bot1 = Chatbot()
    Bot1.ajouter_question_reponse("Bonjour, comment vas-tu ?",
                                  "Bonjour, je vais bien, merci.")
    ```
    ////

3. Écrire les lignes de code permettant d’obtenir la réponse à la question «&nbsp;Bonjour, comment vas-tu&nbsp;?&nbsp;»

    //// html | div.reponse
    ```python
    Bot1.repondre("Bonjour, comment vas-tu ?")
    ```

    Cette expression vaut `#!py "Bonjour, je vais bien, merci."` (on peut l’afficher avec `print`).
    ////

</div>

### Partie 2&nbsp;: interaction avec la base de données

Cette partie porte sur les bases de données. On pourra utiliser les mots clés SQL suivants&nbsp;: `#!sql AND`, `#!sql FROM`, `#!sql INSERT`, `#!sql INTO`, `#!sql JOIN`, `#!sql OR`, `#!sql ON`, `#!sql SELECT`, `#!sql SET`, `#!sql UPDATE`, `#!sql VALUES`, `#!sql WHERE`.

On considère une table `questions_reponses` avec les colonnes `id`, `question`, `reponse` et `mot_cle`.

<div class="sl-steps" start="4" markdown>

4. Associer à chaque mot clé sa définition&nbsp;:

    * mots clés&nbsp;: `#!sql SELECT`, `#!sql INSERT`, `#!sql UPDATE`&nbsp;;
    * définitions&nbsp;: ajouter une donnée, extraire des données, mettre à jour une table.

    //// html | div.reponse
    * `#!sql SELECT`&nbsp;: extraire des données&nbsp;;
    * `#!sql INSERT`&nbsp;: ajouter une donnée&nbsp;;
    * `#!sql UPDATE`&nbsp;: mettre à jour une table.
    ////

5. Définir ce qu’est une clé primaire.

    //// html | div.reponse
    Une clé primaire est un attribut (ou un ensemble d’attributs) dont la valeur identifie de manière unique chaque enregistrement de la table&nbsp;: deux lignes ne peuvent pas avoir la même valeur de clé primaire.
    ////

6. Indiquer quel attribut (éventuellement plusieurs) serait le plus adapté pour être une clé primaire dans la table `questions_reponses` et justifier votre choix.

    //// html | div.reponse
    L’attribut `id`&nbsp;: c’est un identifiant, unique par construction, et un entier court. Plusieurs questions peuvent partager le même `mot_cle` ou la même `reponse`, et la question est un long texte (qui pourrait être reformulée ou dupliquée)&nbsp;: aucun de ces attributs ne convient.
    ////

7. Écrire une requête permettant de récupérer toutes les questions comportant comme mot-clé «&nbsp;python&nbsp;».

    //// html | div.reponse
    ```sql
    SELECT question FROM questions_reponses WHERE mot_cle = 'python';
    ```
    ////

8. Écrire une requête pour insérer la nouvelle question-réponse «&nbsp;Date de la bataille de Marignan&nbsp;?&nbsp;», «&nbsp;1515&nbsp;» associé au mot clef «&nbsp;Histoire&nbsp;». On prendra comme identifiant Id=15.

    //// html | div.reponse
    ```sql
    INSERT INTO questions_reponses (id, question, reponse, mot_cle)
    VALUES (15, 'Date de la bataille de Marignan ?', '1515', 'Histoire');
    ```
    ////

9. Écrire la requête pour mettre à jour la réponse à la question d’Id = 12 qui devient «&nbsp;Oui&nbsp;».

    //// html | div.reponse
    ```sql
    UPDATE questions_reponses SET reponse = 'Oui' WHERE id = 12;
    ```
    ////

</div>

### Partie 3&nbsp;: représentation de la recherche avec les arbres

On considère cet exemple d’un Arbre Binaire de Recherche (ABR) basé sur le mot-clé des questions&nbsp;:

![](assets/26-NSIJ1PO1-3.1.svg){ .center-img }

<div class="sl-steps" start="10" markdown>

10. Indiquer quel type de parcours donnerait, dans cet ordre&nbsp;: IA, bot, programmation, algo, chatbot, informatique, python.

    //// html | div.reponse
    Le **parcours en largeur** (niveau par niveau, de gauche à droite).
    ////

11. Indiquer dans quel ordre apparaîtraient les mots-clés avec un parcours en profondeur infixe sur l’ABR illustré.

    //// html | div.reponse
    algo, bot, chatbot, IA, informatique, programmation, python.
    ////

12. Indiquer dans quel ordre apparaîtraient les mots-clés pour un parcours en profondeur postfixe (ou suffixe).

    //// html | div.reponse
    algo, chatbot, bot, informatique, python, programmation, IA.
    ////

13. Indiquer quel parcours permettrait d’obtenir les mots-clés dans l’ordre alphabétique.

    //// html | div.reponse
    Le parcours en profondeur **infixe**, comme le montre la question 11.
    ////

14. Compléter la méthode de recherche dans l’ABR&nbsp;:

    ```python linenums="1"
    class Noeud:

        def __init__(self, cle):
            self.cle = cle
            self.gauche = None
            self.droit = None

        def recherche(arbre, cle):
            if arbre is None or arbre.cle == ... : # à compléter
                return arbre
            if cle < arbre.cle:
                return recherche(arbre. ..., cle) # à compléter
            else:
                return recherche(arbre. ..., cle) # à compléter
    ```

    //// html | div.reponse
    ```python linenums="9"
            if arbre is None or arbre.cle == cle:
                return arbre
            if cle < arbre.cle:
                return recherche(arbre.gauche, cle)
            else:
                return recherche(arbre.droit, cle)
    ```

    Pour que les appels `recherche(...)` fonctionnent tels quels, `recherche` doit en fait être définie comme une fonction en dehors de la classe (ou bien on écrit `arbre.gauche.recherche(cle)`, en vérifiant d’abord que le fils existe).
    ////

</div>
