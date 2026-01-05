import turtle
import time
import colorsys
import constants

def win(root):
    start = time.time()
    end = start + constants.message_time
    turtle.up()
    turtle.hideturtle()

    while time.time() < end:
        tme = time.time()
        left = tme-end
        width, height = root.winfo_width(), root.winfo_height()
        turtle.goto(width/2, height/2)
        turtle.clear()

        turtle.color(colorsys.hsv_to_rgb((left/2)%constants.message_time, 1, 1))
        turtle.write("You Win! :3", move=False, align="center", font=constants.get_font(width))
        turtle.hideturtle()
        
        # tme = time.time()
        # left = tme-end
        # hidden = int(str(tme).split('.')[1][0]) > 7
        # if not hidden:
        #     width, height = root.winfo_width(), root.winfo_height()
        #     turtle.goto(width/2, height/2)
        #     turtle.clear()

        #     turtle.color(colorsys.hsv_to_rgb((left/2)%constants.message_time, 1, 1))
        #     turtle.write("You Win! :3", move=False, align="center", font=constants.get_font(width))
        #     turtle.hideturtle()
        # else:
        #     turtle.clear()

        turtle.update()
    turtle.clear()
    turtle.update()