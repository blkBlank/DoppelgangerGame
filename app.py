import pyxel
import random

pyxel.init(128, 128, title="Nuit du c0de")

def charac_deplacement(x,y):
    if pyxel.btnr(pyxel.KEY_DOWN) or pyxel.btnr(pyxel.KEY_S,):
        if (y < 81 ):
            y = y + 32
    if pyxel.btnr(pyxel.KEY_UP) or pyxel.btnr(pyxel.KEY_Z):
        if (y > 0 ):
            y = y - 32
    if pyxel.btn(pyxel.KEY_RIGHT) or pyxel.btn(pyxel.KEY_D):
        if (x < 65 ):
            x = x + 2
    if pyxel.btn(pyxel.KEY_LEFT) or pyxel.btn(pyxel.KEY_Q):
        if (x > 0 ):
            x = x - 2
    return [x,y]
    
def ennemi_deplacement(x):
    x = x-1
    return x
        
def update():
    global charac_x, charac_y, charac_u, charac_v, ennemi_x, ennemi1, ennemi_y, score
    [charac_x, charac_y] = charac_deplacement(charac_x, charac_y)
    ennemi_x = ennemi_deplacement(ennemi_x)
    if pyxel.btnr(pyxel.KEY_0):
        charac_u = e1[0]
        charac_v = e1[1]
    if pyxel.btnr(pyxel.KEY_1):
        charac_u = e2[0]
        charac_v = e2[1]
    if pyxel.btnr(pyxel.KEY_2):
        charac_u = e3[0]
        charac_v = e3[1]
    if pyxel.btnr(pyxel.KEY_3):
        charac_u = e4[0]
        charac_v = e4[1]
    if pyxel.btnr(pyxel.KEY_4):
        charac_u = e5[0]
        charac_v = e5[1]
    if pyxel.btnr(pyxel.KEY_5):
        charac_u = e6[0]
        charac_v = e6[1]
    if pyxel.btnr(pyxel.KEY_6):
        charac_u = e7[0]
        charac_v = e7[1]
    if pyxel.btnr(pyxel.KEY_7):
        charac_u = e8[0]
        charac_v = e8[1]
    if pyxel.btnr(pyxel.KEY_8):
        charac_u = e9[0]
        charac_v = e9[1]
    if pyxel.btnr(pyxel.KEY_9):
        charac_u = e10[0]
        charac_v = e10[1]
   
    if -8 <= ennemi_x - charac_x < 16 and ennemi_y - charac_y == 0:
        if charac_u == ennemi1[0] and charac_v == ennemi1[1]:
            score = score + 3
        if charac_u != ennemi[0] and charac_v != ennemi1[1]:
            score = score - 2
        ennemi1 = ennemi[random.randint(0,9)]
        ennemi_x = 112
        ennemi_y = [0,32,64,96][random.randint(0,3)]
    
    if ennemi_x == -16:
        score = score - 2
        ennemi1 = ennemi[random.randint(0,9)]
        ennemi_x = 112
        ennemi_y = [0,32,64,96][random.randint(0,3)]
        
 
def draw():
    pyxel.cls(0)
    pyxel.bltm(0,0,0,0,0,256,256)
    pyxel.blt(charac_x, charac_y, 0, charac_u, charac_v,16 ,16, 4)
    pyxel.blt(ennemi_x, ennemi_y, 0, ennemi1[0], ennemi1[1], 16, 16, 4)
    pyxel.text(85, 118, 'score : ' + str(score), 7)
    
    
 
    
pyxel.load("3.pyxres")

charac_x = 0
charac_y = 0
charac_u = 0
charac_v = 8
ennemi_x = 112
ennemi_y = [0,32,64,96][random.randint(0,3)]
e1 = [0,8]
e2 = [16,8]
e3 = [32,72]
e4 = [16,40]
e5 = [16,104]
e6 = [80,8]
e7 = [16,104]
e8 = [0,56]
e9 = [80,56]
e10 = [112,104]
ennemi = [e1,e2,e3,e4,e5,e6,e7,e8,e9,e10]
ennemi1 = ennemi[random.randint(0,9)]
score = 0

pyxel.run(update,draw)