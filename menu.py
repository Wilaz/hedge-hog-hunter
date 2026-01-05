import main
import classes
import keys
import constants
import attacks


attacks.init()

screen = classes.screen_setup()

root = screen.cv.winfo_toplevel()


keys.init(screen, root)

# root.bind("<Configure>", lambda x : classes.update_bg())

while True:

    screen.bgpic(constants.background)
    mainmenu = classes.Mainmenu(screen, root)
    choice = mainmenu.choice
    del mainmenu
    main.init(screen, root, choice)