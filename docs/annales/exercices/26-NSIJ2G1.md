---
hide:
  - navigation
---

[:lucide-arrow-left: Retour aux sujets](../index.md#sujets-2026){ .retour }

# Sujet 2026 Centres étrangers Jour 2

/// html | div.pdf-links
[:lucide-file-down: Sujet complet](../pdfs/26-NSIJ2G1.pdf){ download="26-NSIJ2G1.pdf" }
[:lucide-file-down: Exercice 1](../pdfs/26-NSIJ2G1-1.pdf){ download="26-NSIJ2G1-1.pdf" }
[:lucide-file-down: Exercice 2](../pdfs/26-NSIJ2G1-2.pdf){ download="26-NSIJ2G1-2.pdf" }
[:lucide-file-down: Exercice 3](../pdfs/26-NSIJ2G1-3.pdf){ download="26-NSIJ2G1-3.pdf" }
///


## Exercice 1 – Compagnie de taxis

*Cet exercice porte sur la programmation orientée objet et la sécurité des communications.*

Une compagnie de taxis est gérée par une application qui a été programmée en langage Python. On s’intéresse à quelques classes programmées dont on donne toutes les propriétés initialisées par le constructeur et les méthodes qui seront utilisées dans cet exercice.

**La classe `Chauffeur`**

<div class="center-table" markdown>
| Attribut | Description | Type | Initialisation |
|:---|:---|:---:|:---|
| `nom` | Nom du chauffeur. | `str` | Premier paramètre passé au constructeur. |
| `prenom` | Prénom du chauffeur. | `str` | Deuxième paramètre passé au constructeur. |
| `neph` | Numéro d’enregistrement préfectoral harmonisé, composé de 12 chiffres. Numéro unique attribué à vie depuis 2013. | `str` | Troisième paramètre passé au constructeur. |
</div>

**La classe `Client`**

<div class="center-table" markdown>
| Attribut | Description | Type | Initialisation |
|:---|:---|:---:|:---|
| `nom` | Nom du client. | `str` | Premier paramètre passé au constructeur. |
| `prenom` | Prénom du client. | `str` | Deuxième paramètre passé au constructeur. |
| `adresse` | Adresse du client. | `str` | Troisième paramètre passé au constructeur. |
| `nb_personne` | Nombre de personnes accompagnant le client. | `int` | Quatrième paramètre passé au constructeur. |
</div>

**La classe `Taxi`**

<div class="center-table" markdown>
| Attribut | Description | Type | Initialisation |
|:---|:---|:---:|:---|
| `immatriculation` | Immatriculation du véhicule. | `str` | Premier paramètre passé au constructeur. |
| `type_vehicule` | Le type du véhicule&nbsp;: `'standard'`, `'monospace'`, `'minibus'`. | `str` | Deuxième paramètre passé au constructeur. |
| `energie` | Hybride, électrique ou thermique. | `str` | Troisième paramètre passé au constructeur. |
| `adaptation` | Adapté pour les personnes à mobilité réduite. | `bool` | Quatrième paramètre passé au constructeur. |
| `libre` | La voiture peut-elle prendre des clients&nbsp;? | `bool` | Initialisé à `#!py True` dans le constructeur. |
| `chauffeur` | Le chauffeur de la compagnie qui conduit le véhicule. | `Chauffeur` | Initialisé à `#!py None` dans le constructeur. |
</div>

<div class="center-table" markdown>
| Méthode | Description | Paramètres | Type renvoyé |
|:---|:---|:---|:---:|
| `est_libre` | Renvoie la valeur de la propriété `libre`. | Aucun | `bool` |
| `modifier_libre` | Modifie la propriété `libre`. | `statut` de type `bool` | Aucun |
| `choix_chauffeur` | Met à jour la propriété `chauffeur`. | `chauffeur` (de type `Chauffeur`) | Aucun |
</div>

**La classe `Course`**

<div class="center-table" markdown>
| Attribut | Description | Type | Initialisation |
|:---|:---|:---:|:---|
| `client` | Le client qui a commandé la course. | `Client` | Premier paramètre passé au constructeur. |
| `taxi` | Le véhicule qui prendra en charge le client et les accompagnants. | `Taxi` | Deuxième paramètre passé au constructeur. |
| `depart` | Adresse de départ au format&nbsp;: `'42 rue de l'informatique, Octet-sur-Mer, France'`. | `str` | Troisième paramètre passé au constructeur. |
| `destination` | Adresse de destination au même format. | `str` | Quatrième paramètre passé au constructeur. |
| `date_depart` | Date de départ au format `datetime(année, mois, jour, heure, minutes)`. | `datetime` | Initialisée à `#!py None` dans le constructeur. |
| `date_arrivee` | Date d’arrivée au format `datetime(année, mois, jour, heure, minutes)`. | `datetime` | Initialisée à `#!py None` dans le constructeur. |
</div>

<div class="center-table" markdown>
| Méthode | Description | Paramètres | Type renvoyé |
|:---|:---|:---|:---:|
| `distance` | Renvoie la distance du trajet en km. | Aucun | `float` |
| `temps` | Renvoie le temps du trajet en minutes. | Aucun | `float` |
</div>

On dispose des variables suivantes.

* Un dictionnaire `vehicules` qui a pour clés le type du véhicule et pour valeurs un dictionnaire regroupant les informations suivantes&nbsp;:
    * `capacite`&nbsp;: le nombre de passagers pris en charge en plus du conducteur&nbsp;;
    * `prix_km`&nbsp;: le prix du km appliqué par la compagnie en euros&nbsp;;
    * `prise_en_charge`&nbsp;: le coût fixe de la prise en charge en euros&nbsp;;
    * `tarif_horaire`&nbsp;: le tarif horaire appliqué en euros.

```python
vehicules = {
    'standard': {'capacite': 4, 'prix_km': 1.10, 'prise_en_charge': 3, 'tarif_horaire': 38},
    'monospace': {'capacite': 8, 'prix_km': 1.80, 'prise_en_charge': 9, 'tarif_horaire': 60},
    'minibus': {'capacite': 19, 'prix_km': 3.00, 'prise_en_charge': 50, 'tarif_horaire': 100}
    }
```

* Une liste `energie` contenant les éléments d’information sur l’énergie utilisée par les véhicules de la flotte de taxis de la compagnie.

```python
energie = ['hybride', 'électrique', 'thermique']
```

### Partie A

Chaque classe est définie dans un script Python qui porte le nom de la classe, `taxi.py` pour la classe `Taxi`, `client.py` pour la classe `Client`, etc., et les variables `vehicules` et `energie` sont déclarées dans un script Python nommé `donnees.py`. L’application est programmée dans un script Python nommé `application.py`.

Tous les fichiers sont dans le même répertoire.

<div class="sl-steps" markdown>

1. Donner les instructions à ajouter au script `application.py` pour que l’on puisse y utiliser les variables `vehicules` et `energie` du script `donnees.py` et les classes `Chauffeur`, `Taxi`, `Client` et `Course`.

    //// html | div.reponse
    ```python
    from donnees import vehicules, energie
    from chauffeur import Chauffeur
    from taxi import Taxi
    from client import Client
    from course import Course
    ```
    ////

2. Écrire une commande Python permettant d’instancier le chauffeur de taxi de prénom John et de nom Doe, dont le numéro neph est 140159320012.

    //// html | div.reponse
    ```python
    john = Chauffeur('Doe', 'John', '140159320012')
    ```

    Le numéro `neph` est de type `str`&nbsp;: on l’écrit entre guillemets.
    ////

</div>

Le chauffeur John Doe conduit le véhicule de type standard à énergie électrique d’immatriculation HG-818-AV, qui n’est pas adapté pour les personnes à mobilité réduite.

<div class="sl-steps" start="3" markdown>

3. Écrire les instructions qui permettent de créer le véhicule d’immatriculation HG-818-AV et de l’attribuer au chauffeur John Doe.

    //// html | div.reponse
    ```python
    taxi_john = Taxi('HG-818-AV', 'standard', 'électrique', False)
    taxi_john.choix_chauffeur(john)
    ```
    ////

</div>

La centrale de la compagnie de taxi envoie une demande au chauffeur John Doe pour qu’il prenne en charge la cliente Jeanne Doe qui est accompagnée de ses deux enfants.

Elle désire, de son domicile au 6 rue des ordinateurs à Paris, se rendre au 211 avenue Jean Jaurès à Paris (le parc de la Villette).

<div class="sl-steps" start="4" markdown>

4. Écrire une assertion qui, placée au début du constructeur de la classe `Course`, permet d’interdire la création de la course si le taxi n’est pas libre.

    //// html | div.reponse
    Le taxi est le deuxième paramètre du constructeur, nommé ici `taxi`&nbsp;:

    ```python
    assert taxi.est_libre(), "Le taxi n'est pas libre"
    ```
    ////

5. Ajouter une instruction à la classe `Course` afin que le taxi ne soit plus marqué comme libre lors de la création d’une course.

    //// html | div.reponse
    Dans le constructeur de `Course`&nbsp;:

    ```python
    self.taxi.modifier_libre(False)
    ```
    ////

6. Écrire la ou les instructions qui permettent de créer la course de la cliente Jeanne Doe.

    //// html | div.reponse
    ```python
    jeanne = Client('Doe', 'Jeanne', '6 rue des ordinateurs, Paris, France', 2)
    course = Course(jeanne, taxi_john,
                    '6 rue des ordinateurs, Paris, France',
                    '211 avenue Jean Jaurès, Paris, France')
    ```
    ////

</div>

À l’aide de la bibliothèque Python `datetime` on peut calculer la différence de temps en secondes entre deux dates à l’aide de la fonction du même nom `datetime`.

```pycon
>>> from datetime import datetime
>>> depart = datetime(2025, 7, 12, 9, 12)
>>> arrivee = datetime(2025, 7, 12, 17, 12)
>>> (arrivee - depart).total_seconds()
28800.0
```

C’est-à-dire qu’entre le 12 juillet 2025 à 9h12 et le 12 juillet 2025 à 17h12 il s’est écoulé 28800 secondes.

<div class="sl-steps" start="7" markdown>

7. Écrire un code Python pour la méthode `temps` de la classe `Course` qui renvoie le temps du trajet en minutes.

    //// html | div.reponse
    ```python
    def temps(self):
        return (self.date_arrivee - self.date_depart).total_seconds() / 60
    ```
    ////

</div>

On veut ajouter la méthode `tarif` à la classe `Course` qui permet de renvoyer le montant à payer en euros par le client pour la course réalisée. Le chauffeur John Doe va réaliser un trajet de 9,1 km en 19 minutes pour amener sa cliente Jeanne Doe à destination. Pour un véhicule standard la prise en charge est de 3 euros, le prix au km est de 1,10 euro et le tarif horaire est de 38 euros.

Le calcul du coût en euros de la course est le suivant&nbsp;:

$$3 + 1{,}10 \times 9{,}1 + 38 \times \frac{19}{60} \approx 25{,}04$$

<div class="sl-steps" start="8" markdown>

8. Recopier et compléter le code Python pour la méthode `tarif` de la classe `Course` suivant.

    ```python linenums="1"
    def tarif(self):
        type_vehicule = ...
        donnees_tarifaire = vehicules[type_vehicule]
        prise_en_charge = ...
        tarif_h = ...
        prix_km = ...
        tarif = ...
        tarif = tarif + prix_km*...
        tarif = tarif + tarif_h*.../60
        return tarif
    ```

    //// html | div.reponse
    ```python linenums="1"
    def tarif(self):
        type_vehicule = self.taxi.type_vehicule
        donnees_tarifaire = vehicules[type_vehicule]
        prise_en_charge = donnees_tarifaire['prise_en_charge']
        tarif_h = donnees_tarifaire['tarif_horaire']
        prix_km = donnees_tarifaire['prix_km']
        tarif = prise_en_charge
        tarif = tarif + prix_km*self.distance()
        tarif = tarif + tarif_h*self.temps()/60
        return tarif
    ```
    ////

</div>

### Partie B

L’application permet de gérer les échanges entre la centrale de la compagnie de taxi et les différents chauffeurs. Le système permet de communiquer de façon sécurisée avec les chauffeurs.

<div class="sl-steps" start="9" markdown>

9. Expliquer la différence de fonctionnement entre les chiffrements symétrique et asymétrique.

    //// html | div.reponse
    * **Symétrique**&nbsp;: une même clé secrète sert à chiffrer et à déchiffrer&nbsp;; les deux interlocuteurs doivent la posséder tous les deux.
    * **Asymétrique**&nbsp;: chaque interlocuteur possède une paire de clés. On chiffre avec la clé **publique** du destinataire, que tout le monde peut connaître, et seul le destinataire peut déchiffrer avec sa clé **privée**, qu’il ne partage jamais.
    ////

</div>

Pour initier une communication avec le chauffeur John Doe, l’application va générer aléatoirement une clé de session symétrique avec laquelle elle va chiffrer les messages à transmettre. Le chauffeur doit posséder cette clé pour déchiffrer les messages. L’application transmet la clé au chauffeur sans traitement particulier, avant d’envoyer les messages chiffrés.

<div class="sl-steps" start="10" markdown>

10. Expliquer le problème de sécurité qui peut intervenir en transmettant la clé de session directement au chauffeur.

    //// html | div.reponse
    La clé circule **en clair** sur le réseau&nbsp;: une personne qui intercepte les échanges (attaque de l’homme du milieu, écoute du réseau) récupère la clé et peut ensuite déchiffrer tous les messages, voire en fabriquer de faux.
    ////

</div>

Il est établi que le chiffrement symétrique est très rapide et efficace pour chiffrer de grandes quantités de données. La compagnie de taxi souhaite que les communications soient sécurisées, sans pour autant ralentir la transmission des échanges entre la centrale et les chauffeurs.

<div class="sl-steps" start="11" markdown>

11. Proposer une stratégie qui permettrait de transmettre cette clé de session symétrique de façon sécurisée en détaillant les étapes.

    //// html | div.reponse
    On combine les deux types de chiffrement (chiffrement hybride, comme dans TLS)&nbsp;:

    1. le chauffeur possède une paire de clés asymétriques et envoie sa clé publique à la centrale (idéalement authentifiée par un certificat)&nbsp;;
    2. la centrale génère la clé de session symétrique et la chiffre avec la clé publique du chauffeur&nbsp;;
    3. la centrale envoie la clé de session ainsi chiffrée&nbsp;: un espion ne peut pas la lire&nbsp;;
    4. le chauffeur la déchiffre avec sa clé privée&nbsp;;
    5. tous les messages suivants sont chiffrés avec la clé de session, par un algorithme symétrique rapide.
    ////

</div>

## Exercice 2 – Collection d’ordinateurs vintage

*Cet exercice porte sur les bases de données relationnelles, les requêtes SQL, les réseaux et les protocoles de routage.*

Dans cet exercice, on pourra utiliser les clauses du langage SQL pour&nbsp;:

* construire des requêtes d’interrogation à l’aide de `#!sql SELECT`, `#!sql FROM`, `#!sql WHERE` (avec les opérateurs logiques `#!sql AND`, `#!sql OR`), `#!sql JOIN ... ON`&nbsp;;
* construire des requêtes d’insertion et de mise à jour à l’aide de `#!sql UPDATE`, `#!sql INSERT`, `#!sql DELETE`&nbsp;;
* affiner les recherches à l’aide de `#!sql DISTINCT`, `#!sql ORDER BY`.

On rappelle aussi que la fonction `#!sql COUNT` permet de compter le nombre d’enregistrements extraits lors d’une requête. Par exemple, la requête&nbsp;:

```sql
SELECT COUNT(*) FROM ordinateur;
```

permet d’afficher le nombre d’ordinateurs présents dans la relation `#!sql ordinateur`.

Dans un schéma relationnel, on utilisera les conventions suivantes&nbsp;:

* la clé primaire d’une relation est soulignée&nbsp;;
* les attributs précédés de # sont les clés étrangères.

Ada est une passionnée d’informatique vintage. Elle collectionne de vieux ordinateurs des années 80 et 90, qu’elle restaure avec soin.

### Partie A

Pour gérer sa collection d’ordinateurs, Ada a conçu une petite base de données relationnelle qui contient la relation `#!sql ordinateur` dont le schéma relationnel, avec les domaines, est le suivant&nbsp;:

> ordinateur (<u>id_ordi</u>&nbsp;: INT, marque&nbsp;: TEXT, modele&nbsp;: TEXT, etat&nbsp;: TEXT)

Voici un extrait de la relation `#!sql ordinateur`.

<div class="center-table" markdown>
| id_ordi | marque | modele | etat |
|:---:|:---:|:---:|:---:|
| 5 | Atari | 1040 ST | Fonctionnel |
| 6 | Commodore | Commodore 64 | Réparation |
| 7 | Sinclair | ZX Spectrum | Fonctionnel |
| 8 | Commodore | Amiga 500 | Fonctionnel |
| 9 | Apple | Apple IIe | Réparation |
| 10 | Commodore | Vic 20 | Fonctionnel |
| 11 | Sinclair | ZX 81 | Panne |
| 12 | Atari | 800 XL | Fonctionnel |
</div>

<div class="sl-steps" markdown>

1. Écrire une requête SQL permettant d’afficher tous les modèles des ordinateurs en réparation présents dans la collection.

    //// html | div.reponse
    ```sql
    SELECT modele
    FROM ordinateur
    WHERE etat = 'Réparation';
    ```
    ////

</div>

Ada vient d’acquérir un nouvel ordinateur, un modèle MO5 de la marque Thomson en panne.

<div class="sl-steps" start="2" markdown>

2. Écrire une requête SQL permettant d’insérer ce nouvel ordinateur dans la base de données avec un `id_ordi` de 22.

    //// html | div.reponse
    ```sql
    INSERT INTO ordinateur
    VALUES (22, 'Thomson', 'MO5', 'Panne');
    ```
    ////

</div>

Ada a restauré l’Apple IIe (`id_ordi = 9`) qui est maintenant fonctionnel.

<div class="sl-steps" start="3" markdown>

3. Écrire une requête SQL permettant de mettre à jour son état dans la base de données.

    //// html | div.reponse
    ```sql
    UPDATE ordinateur
    SET etat = 'Fonctionnel'
    WHERE id_ordi = 9;
    ```
    ////

4. Donner le résultat de la requête suivante appliquée à l’extrait de table donné précédemment.

    ```sql
    SELECT COUNT(*) FROM ordinateur
    WHERE marque = 'Commodore' AND etat = 'Fonctionnel';
    ```

    //// html | div.reponse
    Deux ordinateurs Commodore sont fonctionnels (l’Amiga 500 et le Vic 20)&nbsp;: la requête renvoie **2**.
    ////

</div>

### Partie B

Ada souhaite maintenant intégrer sa collection de jeux vidéo vintage dans la base de données. Pour cela elle y ajoute une relation `#!sql jeu` (de clé primaire `id_jeu`) et une relation `#!sql plateforme` (de clé primaire `id_plat`). Elle ajoute aussi un attribut `id_plat` dans la relation `#!sql ordinateur`.

Voici un extrait des trois relations `#!sql ordinateur`, `#!sql jeu` et `#!sql plateforme`.

<div class="center-table" markdown>
| id_ordi | marque | modele | etat | id_plat |
|:---:|:---:|:---:|:---:|:---:|
| 5 | Atari | 1040 ST | Fonctionnel | 2 |
| 6 | Commodore | Commodore 64 | Réparation | 1 |
| 7 | Sinclair | ZX Spectrum | Fonctionnel | 5 |
| 8 | Commodore | Amiga 500 | Fonctionnel | 3 |
| 9 | Apple | Apple IIe | Fonctionnel | 4 |
| 10 | Commodore | Vic 20 | Fonctionnel | 6 |
| 11 | Sinclair | ZX 81 | Panne | 8 |
| 12 | Atari | 800 XL | Fonctionnel | 9 |
</div>
/// caption
Table `ordinateur`
///

<div class="center-table" markdown>
| id_jeu | titre | genre | etat | id_plat |
|:---:|:---:|:---:|:---:|:---:|
| 12 | Lemmings | Puzzle | Complet | 3 |
| 13 | Barbarian | Action | Sans notice | 1 |
| 14 | Populous | Stratégie | Complet | 2 |
| 15 | Knight Lore | Aventure | Loose | 5 |
| 16 | Dungeon Master | RPG | Complet | 2 |
</div>
/// caption
Table `jeu`
///

<div class="center-table" markdown>
| id_plat | nom | bits |
|:---:|:---:|:---:|
| 1 | C64 | 8 |
| 2 | Atari ST | 16 |
| 3 | Amiga | 16 |
| 4 | Apple II | 8 |
| 5 | Spectrum | 8 |
</div>
/// caption
Table `plateforme`
///

Dans les relations `#!sql ordinateur` et `#!sql jeu`, l’attribut `id_plat` est une clé étrangère qui fait référence à la clé primaire `id_plat` de la relation `#!sql plateforme`.

<div class="sl-steps" start="5" markdown>

5. Donner le schéma relationnel, avec les domaines, des relations `#!sql jeu` et `#!sql plateforme`.

    //// html | div.reponse
    > jeu (<u>id_jeu</u>&nbsp;: INT, titre&nbsp;: TEXT, genre&nbsp;: TEXT, etat&nbsp;: TEXT, #id_plat&nbsp;: INT)
    >
    > plateforme (<u>id_plat</u>&nbsp;: INT, nom&nbsp;: TEXT, bits&nbsp;: INT)
    ////

6. Écrire une requête SQL permettant d’afficher tous les titres des jeux compatibles avec la plateforme de nom Oric présents dans la collection.

    //// html | div.reponse
    ```sql
    SELECT jeu.titre
    FROM jeu
    JOIN plateforme ON jeu.id_plat = plateforme.id_plat
    WHERE plateforme.nom = 'Oric';
    ```
    ////

7. Écrire une requête SQL permettant d’afficher tous les titres des jeux compatibles avec le modèle d’ordinateur Amstrad 6128 présents dans la collection.

    //// html | div.reponse
    Un jeu est compatible avec un ordinateur s’ils ont la même plateforme&nbsp;:

    ```sql
    SELECT jeu.titre
    FROM jeu
    JOIN ordinateur ON jeu.id_plat = ordinateur.id_plat
    WHERE ordinateur.modele = 'Amstrad 6128';
    ```
    ////

</div>

### Partie C

Avec des amis, Ada a créé une plateforme appelée VintagePixel qui héberge plusieurs serveurs dédiés à des jeux rétro en ligne. Chaque serveur, situé sur un réseau local, est dédié à un type de jeu (serveur A pour les jeux d’arcade, serveur S pour les jeux de stratégie, serveur P pour les jeux de plateforme et serveur C pour les jeux de course). Les serveurs sont interconnectés via des routeurs pour permettre aux joueurs de s’y connecter et de jouer ensemble. Le schéma du réseau est donné ci-dessous.

![](assets/26-NSIJ2G1-2.1.svg){ .center-img }
/// caption
Figure 1. Schéma du réseau.
///

Les codes indiqués sur les liaisons entre routeurs correspondent aux types de liaisons&nbsp;:

* F pour une liaison fibre de bande passante 1 Gbit/s&nbsp;;
* FE pour une liaison Fast Ethernet de bande passante 100 Mbit/s&nbsp;;
* E pour une liaison Ethernet de bande passante 10 Mbit/s.

Alan et Grace, utilisateurs de la plateforme VintagePixel, sont connectés sur un même réseau local. L’adresse IP de l’ordinateur de Grace est `192.168.208.11` et le masque de sous-réseau du réseau local est `255.255.255.240`.

L’ordinateur d’Alan ne parvient pas à se connecter au réseau local.

<div class="sl-steps" start="8" markdown>

8. Donner la commande qu’Alan doit utiliser dans le terminal pour tester la connectivité entre son ordinateur et l’ordinateur de Grace.

    //// html | div.reponse
    ```console
    $ ping 192.168.208.11
    ```
    ////

</div>

Une fois le problème de connexion d’Alan réglé, Alan et Grace souhaitent inviter des amis à se connecter sur ce réseau local.

<div class="sl-steps" start="9" markdown>

9. Convertir le nombre 240 en binaire puis déterminer le nombre de machines qu’il est encore possible d’ajouter à ce réseau local.

    //// html | div.reponse
    $240 = 128 + 64 + 32 + 16 = (1111\,0000)_2$.

    Le masque comporte donc $8 \times 3 + 4 = 28$ bits à 1&nbsp;: il reste 4 bits pour la partie machine, soit $2^4 = 16$ adresses, dont 14 attribuables (on retire l’adresse du réseau et celle de diffusion). Les ordinateurs d’Alan et de Grace en occupent deux&nbsp;: on peut encore ajouter **12 machines** (11 si l’on compte aussi l’adresse de l’interface du routeur R8 qui sert de passerelle).
    ////

</div>

Dans un premier temps, on s’intéresse au protocole RIP, qui minimise le nombre de sauts entre routeurs. Le début de la table de routage simplifiée du routeur R8 est donné ci-dessous.

<div class="center-table" markdown>
| Destination | Routeur suivant | Nombre de sauts |
|:---:|:---:|:---:|
| R1 | … | … |
| R2 | … | … |
| R3 | … | … |
| R4 | … | … |
| R5 | R5 | 1 |
| R6 | R7 | 2 |
| R7 | R7 | 1 |
</div>

<div class="sl-steps" start="10" markdown>

10. Recopier et compléter les quatre premières lignes de la table de routage simplifiée du routeur R8.

    //// html | div.reponse
    /// html | div.center-table
    | Destination | Routeur suivant | Nombre de sauts |
    |:---:|:---:|:---:|
    | R1 | R7 | 3 |
    | R2 | R5 | 2 |
    | R3 | R4 | 3 |
    | R4 | R4 | 1 |
    ///

    D’autres routeurs suivants sont possibles avec le même nombre de sauts&nbsp;: R5 pour R1 (R8 → R5 → R6 → R1), R4 pour R2, R5 pour R3 (R8 → R5 → R2 → R3).
    ////

</div>

Alan veut envoyer un message à Ada.

<div class="sl-steps" start="11" markdown>

11. Donner un chemin pouvant être suivi par un paquet de données.

    //// html | div.reponse
    Ordinateur d’Alan → Switch → R8 → R7 → R6 → ordinateur d’Ada (ou R8 → R5 → R6).
    ////

</div>

On s’intéresse maintenant au protocole de routage OSPF. Ce dernier cherche à minimiser la somme des coûts des liaisons entre les routeurs empruntés par un paquet. Le coût des liaisons est ici de 1 pour une liaison fibre (F), de 10 pour une liaison Fast Ethernet (FE) et de 100 pour une liaison Ethernet (E).

Grace veut se connecter au serveur S pour jouer à son jeu de stratégie préféré.

<div class="sl-steps" start="12" markdown>

12. Déterminer le chemin suivi par un paquet de données pour aller du routeur R8 au routeur R3 et donner son coût en respectant le protocole OSPF.

    //// html | div.reponse
    R3 n’est relié qu’à R1 (FE, coût 10) et à R2 (E, coût 100). Comparons quelques chemins&nbsp;:

    * R8 → R5 → R2 → R3&nbsp;: $10 + 1 + 100 = 111$&nbsp;;
    * R8 → R4 → R2 → R3&nbsp;: $100 + 1 + 100 = 201$&nbsp;;
    * R8 → R7 → R6 → R1 → R3&nbsp;: $10 + 100 + 10 + 10 = 130$&nbsp;;
    * R8 → R5 → R6 → R1 → R3&nbsp;: $10 + 1 + 10 + 10 = 31$.

    Le chemin choisi est **R8 → R5 → R6 → R1 → R3**, de coût **31**.
    ////

</div>

## Exercice 3 – Assembleur et mémoire tampon

*Cet exercice porte sur l’architecture matérielle (dont le langage assembleur), les structures linéaires de données et la programmation orientée objet.*

Les deux parties peuvent être traitées indépendamment.

### Partie A

L’architecture moderne des ordinateurs est basée sur un modèle conçu en 1945 dans lequel la mémoire vive de l’ordinateur (la RAM) est utilisée pour stocker à la fois les instructions et les données demandées ou produites par les programmes.

<div class="sl-steps" markdown>

1. Donner le nom de l’inventeur de ce modèle, ayant donné son nom au modèle.

    //// html | div.reponse
    John **von Neumann** (architecture de von Neumann).
    ////

2. Sur la copie, associer un des termes parmi les propositions suivantes à chaque numéro sur le schéma ci-dessous représentant cette architecture&nbsp;: «&nbsp;Mémoire RAM&nbsp;», «&nbsp;Processeur&nbsp;», «&nbsp;Unité arithmétique et logique&nbsp;» et «&nbsp;Unité de contrôle&nbsp;».

    ![](assets/26-NSIJ2G1-3.1.svg){ .center-img }
    /// caption
    Figure 1. Modèle d’architecture moderne des ordinateurs.
    ///

    //// html | div.reponse
    1) Mémoire RAM&nbsp;; 2) Processeur&nbsp;; 3) Unité de contrôle&nbsp;; 4) Unité arithmétique et logique (elle contient l’accumulateur).
    ////

3. Expliquer ce que signifie le fait que la mémoire RAM soit «&nbsp;volatile&nbsp;».

    //// html | div.reponse
    Son contenu est **perdu lorsque l’alimentation électrique est coupée**&nbsp;: les données doivent être enregistrées sur un support non volatile (disque, SSD) pour être conservées.
    ////

4. Classer les types de mémoire suivants selon leur rapidité d’accès aux données, de la plus rapide à la plus lente&nbsp;: mémoire cache, disque dur, mémoire vive, registre.

    //// html | div.reponse
    Registre → mémoire cache → mémoire vive → disque dur.
    ////

</div>

Les instructions d’un programme Python ne peuvent pas être exécutées telles quelles par l’unité de contrôle, c’est pourquoi elles sont transformées en langage machine. Ainsi, un programme écrit en Python qui contient une centaine de lignes peut correspondre à quelques dizaines de milliers d’octets en *langage machine* à faire exécuter par l’unité de contrôle.

Pour pallier la difficulté d’écrire de très grandes suites d’octets, des langages très bas niveau (c’est-à-dire proches du langage machine) mais lisibles par les humains ont été conçus. C’est le cas du langage assembleur RISC-V sur 32 bits qui est étudié ici.

Dans un code écrit en assembleur, chaque ligne est soit une instruction qui permet de manipuler des variables appelées registres, soit une étiquette qui permet d’identifier une position dans le code. Par exemple, le code ci-dessous permet de mettre dans le registre `r5` l’addition entre la valeur du registre `r2` et la valeur 3 si la valeur du registre `r7` est strictement supérieure à la valeur du registre `r6`, puis ajoute 1 au registre `r5` dans tous les cas. (On suppose que l’unité de contrôle dispose de 8 registres notés `r1` à `r8`.)

```nasm
    ble r7, r6, SUITE
    addi r5, r2, 3
SUITE:
    addi r5, r5, 1
```

Voici un extrait des instructions disponibles en RISC-V sur 32 bits&nbsp;:

* `addi rA, rB, v`&nbsp;: permet de placer dans le registre `rA` la somme de la valeur du registre `rB` et de la valeur `v`&nbsp;;
* `add rA, rB, rC`&nbsp;: permet de placer dans le registre `rA` la somme de la valeur du registre `rB` et de celle du registre `rC`&nbsp;;
* `sub rA, rB, rC`&nbsp;: permet de placer dans le registre `rA` la valeur du registre `rB` moins celle du registre `rC`&nbsp;;
* `beq rA, rB, label`&nbsp;: saute vers l’instruction après l’étiquette `label` si la valeur du registre `rA` est égale à la valeur du registre `rB`&nbsp;;
* `bne rA, rB, label`&nbsp;: saute vers l’instruction après l’étiquette `label` si la valeur du registre `rA` n’est pas égale à la valeur du registre `rB`&nbsp;;
* `bgt rA, rB, label`&nbsp;: saute vers l’instruction après l’étiquette `label` si la valeur du registre `rA` est strictement plus grande que la valeur du registre `rB`&nbsp;;
* `ble rA, rB, label`&nbsp;: saute vers l’instruction après l’étiquette `label` si la valeur du registre `rA` est plus petite ou égale à la valeur du registre `rB`.

<div class="sl-steps" start="5" markdown>

5. Écrire une instruction en assembleur permettant de mettre dans le registre `r2` le résultat de la soustraction entre la valeur du registre `r5` et celle du registre `r4`.

    //// html | div.reponse
    ```nasm
    sub r2, r5, r4
    ```
    ////

6. Expliquer ce que réalise l’instruction `add r1 r2 0`.

    //// html | div.reponse
    Elle place dans `r1` la valeur de `r2` plus 0&nbsp;: elle **copie** le contenu du registre `r2` dans le registre `r1` (`r2` n’est pas modifié). La troisième opérande étant une valeur et non un registre, l’instruction correcte serait `addi r1, r2, 0`.
    ////

7. Écrire une suite d’instructions en assembleur permettant d’échanger les contenus des registres `r1` et `r2`. On pourra utiliser le registre `r3` pour stocker temporairement des valeurs.

    //// html | div.reponse
    ```nasm
    addi r3, r1, 0    ; r3 <- r1
    addi r1, r2, 0    ; r1 <- r2
    addi r2, r3, 0    ; r2 <- ancienne valeur de r1
    ```
    ////

</div>

Au niveau matériel, les opérations sont effectuées dans l’unité arithmétique et logique qui contient des circuits logiques booléens combinatoires. On donne ci-dessous les portes logiques effectuant les opérations booléennes classiques.

![](assets/26-NSIJ2G1-3.2.svg){ .center-img }
/// caption
Figure 2. Portes logiques.
///

Dans une table de vérité, $a$ et $b$ représentent chacun une valeur binaire d’entrée de la porte et $S$ représente la valeur binaire de sortie de la porte.

<div class="sl-steps" start="8" markdown>

8. Donner pour chaque lettre A, B, C et D sa valeur binaire dans la table de vérité du circuit combinatoire ci-après.

    ![](assets/26-NSIJ2G1-3.3.svg){ .center-img }
    /// caption
    Figure 3. Circuit logique.
    ///

    /// html | div.center-table
    | E1 | E2 | Re | Rs | S |
    |:---:|:---:|:---:|:---:|:---:|
    | 0 | 0 | 0 | 0 | 0 |
    | 0 | 0 | 1 | **A** | **B** |
    | 0 | 1 | 0 | 0 | 1 |
    | 0 | 1 | 1 | 1 | 0 |
    | 1 | 0 | 0 | 0 | 1 |
    | 1 | 0 | 1 | **C** | 0 |
    | 1 | 1 | 0 | 1 | 0 |
    | 1 | 1 | 1 | 1 | **D** |
    ///

    //// html | div.reponse
    D’après le circuit, $S = (E1 \oplus E2) \oplus Re$ et $Rs = (E1 \cdot E2) + \big((E1 \oplus E2) \cdot Re\big)$.

    * Ligne (0, 0, 1)&nbsp;: $E1 \oplus E2 = 0$, donc $S = 1$ et $Rs = 0 + 0 = 0$&nbsp;: **A = 0**, **B = 1**.
    * Ligne (1, 0, 1)&nbsp;: $E1 \oplus E2 = 1$ et $Re = 1$, donc $Rs = 1$&nbsp;: **C = 1**.
    * Ligne (1, 1, 1)&nbsp;: $E1 \oplus E2 = 0$, donc $S = 0 \oplus 1 = 1$&nbsp;: **D = 1**.
    ////

9. En observant le tableau complété à la question précédente, expliquer ce que fait le circuit étudié.

    //// html | div.reponse
    C’est un **additionneur complet sur 1 bit**&nbsp;: il additionne les bits E1 et E2 et la retenue entrante Re. $S$ est le bit de somme et $Rs$ la retenue sortante. Par exemple, pour $1 + 1 + 1 = 3 = (11)_2$, on obtient $Rs = 1$ et $S = 1$. En chaînant de tels circuits, on additionne des nombres de plusieurs bits.
    ////

</div>

### Partie B

Une structure souvent utilisée dans les mémoires des systèmes modernes est la *mémoire tampon*. Il s’agit d’une zone de la mémoire réelle utilisée pour entreposer temporairement des données, par exemple par deux processus ne travaillant pas au même rythme et ayant pourtant besoin d’être synchronisés.

Cette mémoire tampon fonctionne comme une file, ainsi les données sont stockées dans l’ordre chronologique de leur enregistrement et sont sorties de la mémoire tampon dans le même ordre.

<div class="sl-steps" start="10" markdown>

10. Entre FIFO et LIFO, donner le terme correspondant le mieux à la structure de file.

    //// html | div.reponse
    **FIFO** (*First In, First Out*)&nbsp;: le premier élément entré est le premier sorti.
    ////

</div>

La file représentant la mémoire tampon est un tableau circulaire, c’est-à-dire que lorsque l’on souhaite ajouter un élément après la dernière case du tableau, on le place dans la première case du tableau.

![](assets/26-NSIJ2G1-3.4.svg){ .center-img }
/// caption
Figure 4. Exemple de manipulation d’une mémoire tampon de capacité 5.
///

On remarque que le retrait d’un élément de la mémoire tampon consiste simplement au décalage de l’indice de début, sans retirer réellement l’élément du tableau. On suppose que la capacité maximale d’une file n’est jamais atteinte, c’est-à-dire que les indices de début et de fin ne sont égaux que lorsque la file est vide.

La classe `Tampon` ci-dessous implémente une mémoire tampon à l’aide d’une liste Python. La longueur de cette liste est fixée définitivement à l’initialisation à l’aide du paramètre `capacite` du constructeur.

```python linenums="1"
class Tampon:
    def __init__(self, capacite):
        self.capacite = capacite
        self.contenu = [None for i in range(capacite)]
        self.debut = 0 # Indice de la tête de file
        self.fin = 0   # Indice de la queue de file exclu

    def ajouter_element(self, element):
        self.contenu[self.fin] = element
        self.fin = self.fin + 1
        if self.fin == self.capacite:
            self.fin = 0

    def retirer_element(self):
        ...

    def est_vide(self):
        return ...
```

<div class="sl-steps" start="11" markdown>

11. Donner la valeur de l’attribut `contenu` de l’objet `memoire` à l’issue de l’appel suivant&nbsp;:

    ```python
    memoire = Tampon(5)
    ```

    //// html | div.reponse
    `#!py [None, None, None, None, None]`
    ////

</div>

On considère avoir à disposition une mémoire tampon dont l’état est représenté ci-dessous.

![](assets/26-NSIJ2G1-3.5.svg){ .center-img }
/// caption
Figure 5. État de la mémoire tampon à considérer pour la question suivante.
///

<div class="sl-steps" start="12" markdown>

12. Donner l’état de cette mémoire tampon, avec l’éventuel élément renvoyé, après chacune des opérations successives suivantes&nbsp;:

    * a) retrait d’un élément&nbsp;;
    * b) ajout de l’élément 10&nbsp;;
    * c) retrait d’un élément&nbsp;;
    * d) retrait d’un élément&nbsp;;
    * e) ajout de l’élément 3&nbsp;;
    * f) retrait d’un élément&nbsp;;
    * g) retrait d’un élément.

    //// html | div.reponse
    /// html | div.center-table
    | Opération | `contenu` | `debut` | `fin` | Renvoyé |
    |:---|:---:|:---:|:---:|:---:|
    | État initial | `[4, 6, 9, None, None]` | 0 | 3 | |
    | a) retrait | `[4, 6, 9, None, None]` | 1 | 3 | 4 |
    | b) ajout de 10 | `[4, 6, 9, 10, None]` | 1 | 4 | |
    | c) retrait | `[4, 6, 9, 10, None]` | 2 | 4 | 6 |
    | d) retrait | `[4, 6, 9, 10, None]` | 3 | 4 | 9 |
    | e) ajout de 3 | `[4, 6, 9, 10, 3]` | 3 | 0 | |
    | f) retrait | `[4, 6, 9, 10, 3]` | 4 | 0 | 10 |
    | g) retrait | `[4, 6, 9, 10, 3]` | 0 | 0 | 3 |
    ///

    À la fin, `debut` et `fin` sont égaux&nbsp;: la file est vide (même si le tableau contient encore les anciennes valeurs).
    ////

13. Donner la valeur de l’attribut `contenu` de la mémoire tampon `memoire` après l’exécution du programme suivant.

    ```python
    memoire = Tampon(5)
    memoire.ajouter_element('n')
    memoire.ajouter_element('s')
    memoire.ajouter_element('i')
    memoire.retirer_element()
    memoire.ajouter_element('n')
    memoire.ajouter_element('f')
    memoire.retirer_element()
    memoire.ajouter_element('o')
    ```

    //// html | div.reponse
    Après les cinq ajouts `'n'`, `'s'`, `'i'`, `'n'`, `'f'`, le tableau est plein et `fin` revient à 0. Les retraits ne font que décaler `debut`. Le dernier ajout écrase la case 0&nbsp;:

    `#!py ['o', 's', 'i', 'n', 'f']`
    ////

14. Recopier et compléter la méthode `est_vide` de la classe `Tampon`.

    //// html | div.reponse
    ```python
    def est_vide(self):
        return self.debut == self.fin
    ```
    ////

15. Écrire le code de la méthode `retirer_element` de la classe `Tampon` qui renvoie l’élément en tête de file et le retire de la file. On suppose que la file est non vide. On rappelle que l’élément n’est pas réellement retiré de la liste, seul l’indice de début est décalé.

    //// html | div.reponse
    ```python
    def retirer_element(self):
        element = self.contenu[self.debut]
        self.debut = self.debut + 1
        if self.debut == self.capacite:
            self.debut = 0
        return element
    ```
    ////

</div>
