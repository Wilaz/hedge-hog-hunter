import turtle
import time
import constants

def gameover(root):
    turtle.up()
    turtle.color("red")
    turtle.hideturtle()
    hidden = False

    for i in range(constants.message_time*4):
        if not hidden:
            width, height = root.winfo_width(), root.winfo_height()
            turtle.goto(width/2, height/2)
            turtle.write("you dun lost", move=False, align="center", font=constants.get_font(width))
            turtle.hideturtle()
        else:
            turtle.clear()

        hidden = not hidden
        turtle.update()
        time.sleep(.250)