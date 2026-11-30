---
title: Structures linéaires
icon: lucide/layers
---

## Vocabulaire

* Une **structure de données** est une manière de stocker et d'organiser un ensemble de données (ou **éléments**, ou valeurs) pour les manipuler plus facilement. Par exemple, les tableaux dynamiques (`#!py list`), les dictionnaires (`#!py dict`) ou les graphes sont des structures de données.

* Une structure est dite **linéaire** quand ses éléments sont organisés les uns à la suite des autres. Une liste est une structure linéaire, un graphe n'est pas une structure linéaire.

* Une **interface** décrit un ensemble d'opérations (ou **primitives**) abstraites qu'une structure de données doit offrir, établissant ainsi une sorte de contrat avec l'utilisateur de cette structure. Peu importe la manière dont la structure est implémentée, son interface demeure inchangée.

## Pile (LIFO)

![](assets/pile.svg){ .center-img }

Une **pile** est une structure de données fondée sur le principe du «&nbsp;dernier entré, premier sorti&nbsp;» (en anglais «&nbsp;Last In, First Out&nbsp;», **LIFO**). C'est le principe même de la pile d'assiettes&nbsp;: c'est la dernière assiette posée sur la pile d'assiettes sales qui sera la première lavée.


## File (FIFO)

![](assets/file.svg){ .center-img }

Une **file** est une structure de données fondée sur le principe du «&nbsp;premier entré, premier sorti&nbsp;» (en anglais «&nbsp;First In, First Out&nbsp;», **FIFO**). Une file d'attente aux caisses d'un supermarché en est la parfaite analogie.

## Liste chaînée

![](assets/liste-chainee.svg){ .center-img }

Une **liste chaînée** est une structure de données linéaire composée de **chaînons** (ou nœuds). Chaque chaînon contient un élément et une référence vers le chaînon suivant. Une telle structure ne stockera alors que la référence du premier chaînon, appelé tête.

Contrairement à un tableau dynamique (`#!py list`), les éléments d'une liste chaînée ne sont pas stockés de manière contiguë dans la mémoire. Ainsi, l'insertion et la suppression d'un élément en tête se font en temps constant, mais en contrepartie, l'accès au $i$-ème élément d'une liste chaînée s'effectue en temps linéaire.

## Liste doublement chaînée

![](assets/liste-doublement-chainee.svg){ .center-img }

Une liste chaînée a un seul sens de parcours, on la parcourt toujours en partant de la tête. Pour remédier à ce problème, on peut inclure une référence au chaînon précédent dans chaque chaînon&nbsp;: on aboutit alors à une nouvelle structure de données linéaire appelée **liste doublement chaînée**.

## Comparaison des différents conteneurs

<div class="center-table" markdown>
| Opération                                   |           Liste chaînée¹          |     Liste doublement chaînée¹     |   Tableau dynamique `#!py list`   |
| ------------------------------------------- | :-------------------------------: | :-------------------------------: | :-------------------------------: |
| Accès à l'élément d'indice $i$              | <span class="cx ko">$O(n)$</span> | <span class="cx ko">$O(n)$</span> | <span class="cx ok">$O(1)$</span> |
| Insertion/suppression en tête               | <span class="cx ok">$O(1)$</span> | <span class="cx ok">$O(1)$</span> | <span class="cx ko">$O(n)$</span> |
| Insertion en fin                            | <span class="cx ok">$O(1)$</span> | <span class="cx ok">$O(1)$</span> | <span class="cx ok">$O(1)$</span> |
| Suppression en fin                          | <span class="cx ko">$O(n)$</span> | <span class="cx ok">$O(1)$</span> | <span class="cx ok">$O(1)$</span> |
| Adapté pour implémenter une **pile**&nbsp;? |       :material-check-bold:       |       :material-check-bold:       |       :material-check-bold:       |
| Adapté pour implémenter une **file**&nbsp;? |       :material-check-bold:       |       :material-check-bold:       |       :material-close-thick:      |
</div>

¹ En conservant une référence vers le dernier chaînon (comme dans la classe `#!py File` ci-dessous). Pour un tableau dynamique, l'insertion et la suppression en tête sont en $O(n)$ car tous les éléments doivent être décalés&nbsp;: c'est pourquoi `#!py list` n'est pas adapté pour une file.


## Implémentation en Python

=== "Pile"

    ```{.python .no-copy}
    class Pile:
        def __init__(self):
            self.data = []  # tableau comme conteneur

        def taille(self):
            return len(self.data)

        def est_vide(self):
            return self.taille() == 0

        def sommet(self):
            return self.data[-1]

        def empiler(self, e):
            self.data.append(e)  # O(1)

        def depiler(self):
            return self.data.pop(-1)  # O(1)
    ```

=== "File"

    ```{.python .no-copy}
    class Chainon:
        def __init__(self, element):
            self.element = element
            self.suivant = None


    class File:
        def __init__(self):
            self.tete = None
            self.queue = None  # dernier chaînon

        def est_vide(self):
            return self.tete is None

        def enfiler(self, element):
            if self.est_vide():
                self.tete = self.queue = Chainon(element)
            else:
                self.queue.suivant = Chainon(element)
                self.queue = self.queue.suivant

        def defiler(self):
            assert not self.est_vide()
            e = self.tete.element
            self.tete = self.tete.suivant
            if self.tete is None:
                self.queue = None
            return e

        def afficher(self):
            chainon = self.tete
            while chainon:
                print(chainon.element, end=' → ')
                chainon = chainon.suivant
            print('')
    ```

=== "Liste chaînée"

    ```{.python .no-copy}
    class Chainon:
        def __init__(self, element, chainon_suivant=None):
            self.element = element
            self.suivant = chainon_suivant


    class ListeChainee:
        def __init__(self):
            self.tete = None  # référence vers le premier chaînon

        def est_vide(self):
            return self.tete is None

        def inserer_devant(self, e):
            """ Insère un nouveau chaînon à la tête en O(1). """
            self.tete = Chainon(e, self.tete)

        def retirer_tete(self):
            """ Retire et renvoie la tête en O(1). """
            if self.est_vide():
                return None
            e = self.tete.element
            self.tete = self.tete.suivant #(1)!
            return e

        def taille(self):
            """ Renvoie la taille de la liste en O(n). """ #(2)!
            n = 0
            courant = self.tete
            while courant is not None:
                n += 1
                courant = courant.suivant
            return n
    ```

    1. Puisque le chaînon que l'on déconnecte ne sera plus accessible dans le
    programme, Python le supprimera de la mémoire par le biais du *garbage collector*.

    2. On peut ajouter un attribut `self.nb_elements` à la liste chaînée et le maintenir à jour à chaque ajout ou suppression de chaînon, ce qui permet de connaître la taille en $O(1)$.

    Cette implémentation de liste chaînée propose uniquement quelques primitives à titre d'exemple.


