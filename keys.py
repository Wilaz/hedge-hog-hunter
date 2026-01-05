import math
import constants

class WatchedButton:
    def __init__(self, key):
        global screen
        root.bind("<ButtonPress-" + str(key) + ">", self.press)
        root.bind("<ButtonRelease-" + str(key) + ">", self.release)
        self.down = False

    def press(self, location):
        self.down = True

    def release(self, location):
        self.down = False


class WatchedKey:
    def __init__(self, key):
        global screen
        self.down = False
        screen.onkeypress(self.press, key)
        screen.onkeyrelease(self.release, key)

    def press(self):
        self.down = True

    def release(self):
        self.down = False

def init(g_screen, g_root):
    global screen, root, w, a, s, d, sprint, mouse, lmb, attack, selected_attack
    root, screen = g_root, g_screen

    selected_attack = 0

    w, a, s ,d = WatchedKey('w'), WatchedKey('a'), WatchedKey('s'), WatchedKey('d')

    sprint = WatchedKey("x")

    lmb = WatchedButton(1)

    screen.onkeypress(lambda : set_attack(0), '1')
    screen.onkeypress(lambda : set_attack(1), '2')


def get_movment():

    key_x = d.down - a.down
    key_y = w.down - s.down
    
    magnitude = False if key_x == 0 and key_y == 0 else True

    angle = math.atan2(key_y, key_x)

    return (angle, magnitude)


def compare_to_mouse(location):
    global screen, root

    canvas = screen.getcanvas()

    normalized_location = (
        location[0]/root.winfo_width(),
        location[1]/root.winfo_height()
    )
    
    normalized_mouse = (
        (canvas.winfo_pointerx() - root.winfo_x()) / root.winfo_width(),
        abs( ((canvas.winfo_pointery() - root.winfo_y()) / root.winfo_height()) - 1 )
    )

    return (constants.get_angle(normalized_mouse, normalized_location))

def attack():
    return lmb.down

def set_attack(key):
    global selected_attack
    selected_attack = key

def get_attack():
    global selected_attack
    return selected_attack

def sprinting():
    global sprint
    return sprint.down
