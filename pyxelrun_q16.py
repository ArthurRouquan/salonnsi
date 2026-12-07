import pyxel

LARGEUR = 60
HAUTEUR = 40
TAILLE_COULOIR = 15

joueur_y = 20
couloir_y = [10] * LARGEUR
perdu = False  # question 16


def update():
    global joueur_y, perdu
    if perdu:  # question 16 : partie perdue, plus rien ne bouge
        return

    if pyxel.btn(pyxel.KEY_DOWN) and joueur_y < HAUTEUR - 1:
        joueur_y += 1
    if pyxel.btn(pyxel.KEY_UP) and joueur_y > 0:
        joueur_y -= 1

    # questions 11 et 13 : le couloir défile, la nouvelle colonne est proche de la dernière
    couloir_y.pop(0)
    nouveau = couloir_y[-1] + pyxel.rndi(-1, 1)
    # question 14 : le couloir reste entièrement visible
    if nouveau < 0:
        nouveau = 0
    if nouveau > HAUTEUR - TAILLE_COULOIR:
        nouveau = HAUTEUR - TAILLE_COULOIR
    couloir_y.append(nouveau)

    # question 16 : collision avec un mur (le joueur est dans la colonne 10)
    if joueur_y < couloir_y[10] or joueur_y > couloir_y[10] + TAILLE_COULOIR - 1:
        perdu = True


def draw():
    pyxel.cls(4)
    for x in range(LARGEUR):
        pyxel.line(x, couloir_y[x], x, couloir_y[x] + TAILLE_COULOIR - 1, 0)
    pyxel.pset(10, joueur_y, 7)
    if perdu:
        pyxel.text(19, 17, "PERDU", 7)


pyxel.init(LARGEUR, HAUTEUR, title="Pixel Run", fps=60)
pyxel.run(update, draw)
