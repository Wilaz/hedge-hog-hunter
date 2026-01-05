import turtle
import constants

def init(screen):
    global ui
    ui = turtle.Turtle()
    ui.hideturtle()
    ui.penup()
    ui.color("white")
    
def update(hp, ammo, attack, window_size):
    global ui
    ui.clear()


    text = 'HP: {hp}, ammo: {ammo}, current attack: {attack}'.format(hp=hp, ammo=ammo, attack=attack)
    font = constants.get_font(window_size[0]/5)

    ui.goto(window_size[0]/2, window_size[1]/6)

    ui.write(text, align="center", font=font)

def hide():
    global ui
    ui.clear()