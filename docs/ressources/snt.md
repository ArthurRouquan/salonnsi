---
title: Seconde SNT
icon: lucide/sprout
---

# Seconde SNT

## TP

/// html | div.check-list
* :lucide-circle-check:{ .done } [TP – Premier pas en Python](https://capytale2.ac-paris.fr/web/c/557a-11939519/atr)
* :lucide-circle-check:{ .done } [Jeu – Exécubot](https://execubot.fr)
* :lucide-circle-check:{ .done } [TP – Répéter du code avec la boucle `#!py while`](https://capytale2.ac-paris.fr/web/c/c121-12730610/atr)
* :lucide-circle-check:{ .done } [TP – Le paradoxe du duc de Toscane](https://capytale2.ac-paris.fr/web/c/2500-13124590/atr)
* :lucide-circle-check:{ .done } [TP – Le jeu des allumettes](https://capytale2.ac-paris.fr/web/c/dc7c-13317308/atr) (deux séances)
* :lucide-circle:[TP – Livraison de Tasty Crousty™](https://capytale2.ac-paris.fr/web/c/db90-13707354/atr)
///

## Mémo Python

`#!py print` permet d'**afficher** des valeurs :

```python
print("Un cercle de rayon 7 a pour périmètre :")
print(2 * 7 * 3.14)  # 3.14 : un point, pas une virgule
```

```console
Un cercle de rayon 7 a pour périmètre :
43.96
```

---

Une **variable** permet de stocker une valeur :

```python
x = 42  # on met 42 dans une variable nommée x
x = 90  # on met 90 dans x (écrase la valeur précédente)
print(x * 2)  # x est remplacé par sa valeur courante (90)
```

```console
180
```

```python
age = 29
age = age + 1  # on calcule à droite (29 + 1) puis on range le résultat dans age
print("J'ai", age, "ans.")  # plusieurs valeurs séparées par des virgules
```

```console
J'ai 30 ans.
```

---

`#!py input` permet de **demander** une valeur à l'utilisateur (il tape au clavier puis appuie sur ++enter++) :

```python
prenom = input("Comment t'appelles-tu ? ")
age = int(input("Quel âge as-tu ? "))  # input renvoie du texte : int(...) le convertit en nombre
print("Bonjour", prenom, "! L'an prochain, tu auras", age + 1, "ans.")
```

```console
Comment t'appelles-tu ? Léa
Quel âge as-tu ? 15
Bonjour Léa ! L'an prochain, tu auras 16 ans.
```

---

`#!py if` permet d'exécuter un bloc de code (décalé) **si** la condition est vraie :

//// html | div.grid-aside.compact
/// html | div
```python
age = 20
if age >= 18:  # si ... alors :
    print("Tu es majeur.")
    print("Tu peux voter.")
print("Fin !")
```

```console
Tu es majeur.
Tu peux voter.
Fin !
```
///
/// html | div
| Python    | Maths      |
| :-------: | :--------: |
| `#!py <`  | $<$        |
| `#!py >`  | $>$        |
| `#!py <=` | $\leq$     |
| `#!py >=` | $\geq$     |
| `#!py ==` | $=$        |
| `#!py !=` | $\neq$     |
///
////

---

Les conditions peuvent se combiner avec `#!py or` (ou) et `#!py and` (et) :

```python
note = 14
if note >= 10 and note <= 20:  # les deux doivent être vraies
    print("Tu as la moyenne.")

jour = "samedi"
if jour == "samedi" or jour == "dimanche":  # au moins une doit être vraie
    print("C'est le week-end !")
```

```console
Tu as la moyenne.
C'est le week-end !
```

---

Une boucle `#!py while` permet de **répéter** un bloc de code (décalé) **tant que** la condition est vraie :

```python
compteur = 0
while compteur < 5:  # tant que ... on répète :
    print(compteur)
    compteur = compteur + 1
print("Fin !")
```

```console
0
1
2
3
4
Fin !
```

