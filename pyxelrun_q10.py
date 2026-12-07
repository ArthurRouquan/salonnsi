import pyxel

LARGEUR = 60
HAUTEUR = 40
TAILLE_COULOIR = 15  # question 8

joueur_y = 20

# question 8 : un couloir plat, une valeur par colonne
couloir_y = [10] * LARGEUR

# question 10 : quelques valeurs modifiées à la main pour vérifier l'affichage
couloir_y[20] = 11
couloir_y[21] = 12
couloir_y[22] = 13
couloir_y[23] = 12
couloir_y[40] = 5
couloir_y[41] = 0


def update():
    global joueur_y
    # questions 4 et 6 : haut / bas, sans sortir de l'écran
    if pyxel.btn(pyxel.KEY_DOWN) and joueur_y < HAUTEUR - 1:
        joueur_y += 1
    if pyxel.btn(pyxel.KEY_UP) and joueur_y > 0:
        joueur_y -= 1

    # couloir_y.pop(0)
    # couloir_y.append(10)


def draw():
    pyxel.cls(4)  # tout l'écran en couleur « mur »
    # question 9 : un trait vertical par colonne, du premier au dernier pixel du couloir
    for x in range(LARGEUR):
        pyxel.line(x, couloir_y[x], x, couloir_y[x] + TAILLE_COULOIR - 1, 0)
    pyxel.pset(10, joueur_y, 7)  # le joueur, dessiné en dernier


pyxel.init(LARGEUR, HAUTEUR, title="Pixel Run", fps=60)
pyxel.run(update, draw)
