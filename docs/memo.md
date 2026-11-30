---
title: Mémo Python
icon: lucide/sticky-note
hide:
  - navigation
  - toc
---

<div class="memo" markdown>

## Variables et types

Une **variable** stocke une valeur. Le **type** de cette valeur détermine les opérations possibles.

<div class="table-compacte" markdown>

| Type              | Signification        | Exemples                           |
| ----------------- | -------------------- | ---------------------------------- |
| `#!python int`    | Nombre entier        | `#!py 45` `#!py -255`              |
| `#!python float`  | Nombre à virgule     | `#!py 3.14` `#!py 45.0`            |
| `#!python str`    | Chaîne de caractères | `#!py 'Bonjour'` `#!py "42"`       |
| `#!python bool`   | Booléen              | `#!py True` `#!py False`           |

</div>

<div class="grid" markdown>
```python title="Affectation"
x = 10         # initialisation
x = x * 2 + 1  # évalue à droite, puis affecte : 21
x += 1         # x = x + 1  (aussi -= *= /=)
a, b = b, a    # échange les valeurs
```

```python title="Types et conversions"
type(3.0)    # float
int('42')    # 42
int(17.6)    # 17 (partie décimale supprimée)
str(12)      # '12'
```
</div>

## Entrées / sorties

`#!py print` affiche une ou plusieurs valeurs dans la console, `#!py input` attend une saisie au clavier et la renvoie.

```python
nom = input('Nom ? ')        # renvoie toujours un str
age = int(input('Âge ? '))   # convertir si besoin
print('age vaut', age)       # valeurs séparées par un espace
print(f'{nom} a {age} ans')  # f-string : insère les valeurs
```

## Opérateurs

Un **opérateur** combine des valeurs pour en calculer une nouvelle.

<div class="memo-tableaux table-compacte" markdown>

| Arithmétique |                                            | Exemple                                                   | Résultat                                         |
| ------------ | ------------------------------------------ | --------------------------------------------------------- | ------------------------------------------------ |
| `#!py +`     | Addition<br>Concaténation<br>Concaténation | `#!py 7 + 2`<br>`#!py 'ab' + 'cd'`<br>`#!py [1, 2] + [3]` | `#!py 9`<br>`#!py 'abcd'`<br>`#!py [1, 2, 3]`    |
| `#!py -`     | Soustraction                               | `#!py 7 - 2`                                              | `#!py 5`                                         |
| `#!py *`     | Multiplication<br>Répétition<br>Répétition | `#!py 7 * 2`<br>`#!py 'ab' * 3`<br>`#!py [0] * 3`         | `#!py 14`<br>`#!py 'ababab'`<br>`#!py [0, 0, 0]` |
| `#!py /`     | Division                                   | `#!py 7 / 2`                                              | `#!py 3.5`                                       |
| `#!py //`    | Division entière                           | `#!py 7 // 2`                                             | `#!py 3`                                         |
| `#!py %`     | Reste (modulo)                             | `#!py 7 % 2`                                              | `#!py 1`                                         |
| `#!py **`    | Puissance                                  | `#!py 7 ** 2`                                             | `#!py 49`                                        |

| Comparaison |        | Exemple            | Résultat     |
| ----------- | ------ | ------------------ | ------------ |
| `#!py ==`   | $=$    | `#!py 3 == 3`      | `#!py True`  |
| `#!py !=`   | $\neq$ | `#!py 3 != 3`      | `#!py False` |
| `#!py <`    | $<$    | `#!py 2 < 5`       | `#!py True`  |
| `#!py <=`   | $\leq$ | `#!py 5 <= 5`      | `#!py True`  |
| `#!py >`    | $>$    | `#!py 2 > 5`       | `#!py False` |
| `#!py >=`   | $\geq$ | `#!py 2 >= 5`      | `#!py False` |
| `#!py in`   | $\in$  | `#!py 3 in [1, 3]` | `#!py True`  |

| Logique    |     | Exemple               | Résultat     |
| ---------- | --- | --------------------- | ------------ |
| `#!py and` | Et  | `#!py True and False` | `#!py False` |
| `#!py or`  | Ou  | `#!py True or False`  | `#!py True`  |
| `#!py not` | Non | `#!py not True`       | `#!py False` |

</div>

## Conditions

Une **structure conditionnelle** permet d'exécuter un bloc de code seulement si une condition (une expression qui vaut `#!py True` ou `#!py False`) est vraie.

<div class="grid" markdown>
```python title="Structure"
if note >= 14:
    print('Bien')
elif note >= 12:   # testé seulement si le if est faux
    print('Assez Bien')
else:              # si aucune condition n'est vraie
    print('Recalé')
```

```python title="Bonnes écritures"
if x == 1 or x == 2:  # et non x == 1 or 2
if 0 <= x < 10:       # encadrement
if n % 2 == 0:        # n est pair
if booleen:           # plutôt que booleen == True
```
</div>

## Boucle `#!py for`

Une boucle `#!py for` répète un bloc pour chaque élément d'un itérable : `#!py range`, chaîne, liste, tuple, dictionnaire…

<div class="grid" markdown>
```python title="Avec range"
for i in range(5):          # 0 1 2 3 4
for i in range(2, 6):       # 2 3 4 5
for i in range(0, 10, 3):   # 0 3 6 9
for i in range(10, 0, -2):  # 10 8 6 4 2
```

```python title="Parcourir un itérable"
for c in 'chat':            # 'c' 'h' 'a' 't'
for v in [4, 8, 1]:         # 4 8 1
for v in (17, 21):          # 17 21
for c in {'a': 1, 'b': 2}:  # 'a' 'b' (les clés)
```
</div>

## Boucle `#!py while`

Une boucle `#!py while` répète un bloc tant qu'une condition est vraie.
Le bloc doit faire évoluer la condition, sinon la boucle ne s'arrête jamais.

<div class="grid" markdown>
```python title="Diviser tant que possible"
n = 100
while n > 1:
    n = n // 2
print(n)  # 1
```

```python title="Redemander jusqu'à la bonne réponse"
rep = ''
while rep != 'oui':
    rep = input('Continuer ? ')
```
</div>

## Fonctions

Une **fonction** est un bloc de code nommé qu'on peut **appeler** autant de fois que nécessaire : à chaque appel, elle reçoit des valeurs pour ses paramètres et renvoie un résultat.

```python
def aire(largeur, hauteur):   # largeur et hauteur : paramètres
    """Renvoie l'aire du rectangle."""
    return largeur * hauteur  # renvoie le résultat

a = aire(4, 3)                # appel de la fonction : a vaut 12
assert aire(2, 5) == 10       # vérifie : AssertionError si faux
```

* `#!py return` renvoie une valeur et **termine** la fonction ; sans `#!py return`, elle renvoie `#!py None`.
* Les variables créées dans une fonction sont **locales** : elles n'existent pas en dehors.

## Structures de données

Une **structure de données** est un conteneur qui regroupe plusieurs valeurs.

<div class="full-width-table table-compacte" markdown>

|                  | Chaîne `#!py str`              | Liste `#!py list`                                                                         | Tuple `#!py tuple`             | Dictionnaire `#!py dict`                                                 |
| ---------------- | ------------------------------ | ----------------------------------------------------------------------------------------- | ------------------------------ | ------------------------------------------------------------------------ |
| **Créer**        | `#!py ch = 'chat'`             | `#!py t = [42, 67, 88]`                                                                   | `#!py tu = (17, 21, 9)`        | `#!py d = {'a': 42, 'b': 7}`                                             |
| **Créer vide**   | `#!py ch = ''`                 | `#!py t = []`                                                                             | `#!py tu = ()`                 | `#!py d = {}`                                                            |
| **Accéder**      | `#!py ch[0]  # 'c'`            | `#!py t[1]  # 67`                                                                         | `#!py tu[0]  # 17`             | `#!py d['a']  # 42`                                                      |
| **Modifier**     | <span class="vide">—</span>    | `#!py t[0] = 99`                                                                          | <span class="vide">—</span>    | `#!py d['a'] = 99`                                                       |
| **Ajouter**      | <span class="vide">—</span>    | `#!py t.append(5)  # à la fin`                                                            | <span class="vide">—</span>    | `#!py d['z'] = 0  # nouvelle clé`                                        |
| **Retirer**      | <span class="vide">—</span>    | `#!py t.pop(0)  # par indice`<br>`#!py t.remove(67)  # par valeur` | <span class="vide">—</span> | `#!py d.pop('a')  # par clé`                                             |
| **Taille**       | `#!py len(ch)  # 4`            | `#!py len(t)  # 3`                                                                        | `#!py len(tu)  # 3`            | `#!py len(d)  # 2`                                                       |
| **Appartenance** | `#!py 'h' in ch  # True`       | `#!py 67 in t  # True`                                                                    | `#!py 9 in tu  # True`         | `#!py 'a' in d  # True (cherche parmi les clés)`                         |
| **Parcourir**    | `#!py for c in ch:`<br>`#!py for i in range(len(ch)):` | `#!py for v in t:`<br>`#!py for i in range(len(t)):`              | `#!py for v in tu:`<br>`#!py for i in range(len(tu)):` | `#!py for c in d:  # les clés`<br>`#!py for c, v in d.items():  # clé, valeur` |

</div>

* Les chaînes et les tuples ne sont pas modifiables : pour les changer, il faut en créer de nouveaux.
* Indices de `#!py 0` à `#!py len(t) - 1` (au-delà : `#!py IndexError`). `#!py t[-1]` est le dernier élément.
* `#!py t2 = t` ne copie pas la liste : les deux noms désignent la même liste. Copie : `#!py t2 = t.copy()`.

<div class="grid" markdown>
```python title="Tranches"
t = [10, 20, 30, 40, 50]
t[1:3]   # [20, 30] (fin exclue)
t[:2]    # [10, 20]
t[2:]    # [30, 40, 50]
```

```python title="Tableau à deux dimensions"
g = [[1, 2, 3], [4, 5, 6]]  # 2 lignes, 3 colonnes
g[1]                        # [4, 5, 6] : ligne 1
g[1][2]                     # 6 : ligne 1, colonne 2
len(g), len(g[0])           # (2, 3) : nb de lignes, de colonnes
```
</div>

Une **liste en compréhension** construit une liste en une seule ligne : c'est un simple raccourci d'écriture pour une boucle avec `#!py append`.

<div class="grid" markdown>
```python title="Avec une boucle"
carres = []
for x in range(5):
    if x % 2 == 0:
        carres.append(x ** 2)
# carres vaut [0, 4, 16]
```

```python title="En compréhension"
carres = [x ** 2 for x in range(5) if x % 2 == 0]
# carres vaut [0, 4, 16]
```
</div>

## Fonctions utiles et modules

Un **module** regroupe des fonctions prêtes à l'emploi, qu'on importe avec `#!py import`.

<div class="grid" markdown>
```python title="Fonctions et méthodes utiles"
len(t)  min(t)  max(t)  sum(t)
abs(-5)            # 5
round(3.14159, 2)  # 3.14
sorted(t)          # nouvelle liste triée
t.sort()           # trie t lui-même (renvoie None)
'a,b'.split(',')   # ['a', 'b']
'chat'.upper()     # 'CHAT'
```

```python title="Modules"
from random import randint
randint(1, 6)  # entier entre 1 et 6 inclus

from math import sqrt, pi
sqrt(16)       # 4.0
pi             # 3.141592653589793
```
</div>

</div>
