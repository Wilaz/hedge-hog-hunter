import turtle
import math
import constants
import random
import attacks
import time


class Mainmenu:
    def __init__(self, screen, root):
        tkinter = turtle.TK
        self.root = root
        self.easy = tkinter.Button(root, text ="Easy", command = lambda : self.press(.8, root))
        self.normal = tkinter.Button(root, text ="Normal", command = lambda : self.press(1, root))
        self.hard = tkinter.Button(root, text ="Hard", command = lambda : self.press(1.2, root))
        self.exit_game = tkinter.Button(root, text ="Quit", command = self.delete)
        self.easy.pack()
        self.normal.pack()
        self.hard.pack()
        self.exit_game.pack()
        self.play = True
        self.hedgehogs = []
        for i in range(constants.title_players):
            rand = (0,0)
            while constants.get_distance(rand, (.5, .5)) > .4:
                rand = (random.random(), random.random())
        
            location = (rand[0] * root.winfo_width(), rand[1] * root.winfo_height())
            self.hedgehogs.append(Enemy(location, 1))

        self.frameCnt = 8
        self.ind = 0
        self.frames = [tkinter.PhotoImage(file=constants.title, format = 'gif -index %i' %(i)) for i in range(self.frameCnt)]

        self.title = tkinter.Label(root, image=self.frames[self.ind])
        self.title.place(relx = 0.5, rely = 0.5, anchor = 'center')

        self.tick()

        tkinter.mainloop()

    def press(self, chc, root):
        for hedgehog in self.hedgehogs:
            hedgehog.delete()
        self.choice = chc
        self.play = False
        self.easy.destroy()
        self.normal.destroy()
        self.hard.destroy()
        self.exit_game.destroy()
        self.title.destroy()
        root.quit()

    def delete(self):
        quit()

    def tick(self):
        if self.play:
            window_size = (self.root.winfo_width(), self.root.winfo_height())

            for hedgehog in self.hedgehogs:
                hedgehog.move_title(window_size)


            self.ind = int((time.time_ns()/1000000000)*5) % 8
            frame = self.frames[self.ind]
            if self.ind == self.frameCnt:
                self.ind = 0
            self.title.configure(image=frame)

            screen.update()
            screen.ontimer(self.tick, int(1000/constants.target_framerate))

class Enemy:
    def __init__(self, location, difficulty):
        self.difficulty = difficulty
        self.x, self.y = location[0], location[1]
        self.size = constants.enemy_size
        self.target_x, self.target_y = random.random(), random.random()
        self.scared = False
        self.scared_cooldown = 0
        self.tan_angle = 0
        self.sprite = turtle.Turtle()
        self.sprite.up()
        self.sprite.radians()
        self.sprite.shape(constants.enemy_sprite)
        if constants.touhou:
            self.difficulty = constants.enemy_attack_chance

    def move(self, screensize, player_location, tick):
        normalized_location = (
            self.x/screensize[0],
            self.y/screensize[1]
        )

        normalized_player = (
            player_location[0]/screensize[0],
            player_location[1]/screensize[1]
        )


        if tick - self.scared_cooldown > 0:
            if random.randint(0, int(constants.enemy_attack_chance / self.difficulty)) == 0:
                global bullets
                bullets.append(Bullet(constants.get_angle(player_location, (self.x, self.y)), (self.x, self.y), constants.bullet_speed, constants.bullet_lifetime, tick))

            if constants.get_distance(normalized_location, normalized_player) < constants.enemy_range:
                self.tan_angle = constants.get_angle(normalized_location, normalized_player)
                self.scared_cooldown = tick + 2000
                angle = self.tan_angle
                self.scared = True
                self.target_x, self.target_y = random.random(), random.random()
            else:
                if constants.get_distance(normalized_location, (self.target_x, self.target_y)) < constants.enemy_affinity:
                    self.scared = False
                    self.target_x, self.target_y = random.random(), random.random()
                
                angle = constants.get_angle((self.target_x, self.target_y), normalized_location)
        else:
            if constants.get_distance(normalized_location, normalized_player) < constants.enemy_range:
                self.tan_angle = constants.get_angle(normalized_location, normalized_player)
                self.scared_cooldown = tick + 2000
                self.target_x, self.target_y = random.random(), random.random()
            angle = self.tan_angle
            self.scared = True

        self.x += (constants.enemy_speed + int(self.scared*3)) * math.cos(angle)
        self.y += (constants.enemy_speed + int(self.scared*3)) * math.sin(angle)

        self.x = self.x % screensize[0]
        self.y = self.y % screensize[1]

        self.sprite.goto(self.x, self.y)

    def move_title(self, screensize):
        normalized_location = (
            self.x/screensize[0],
            self.y/screensize[1]
        )
        if constants.get_distance(normalized_location, (self.target_x, self.target_y)) < constants.enemy_affinity:
            self.target_x, self.target_y = random.random(), random.random()
        
        angle = constants.get_angle((self.target_x, self.target_y), normalized_location)

        self.x += (constants.enemy_speed + int(self.scared*3)) * math.cos(angle)
        self.y += (constants.enemy_speed + int(self.scared*3)) * math.sin(angle)

        self.x = self.x % screensize[0]
        self.y = self.y % screensize[1]

        self.sprite.goto(self.x, self.y)
    
    def cage(self, type):
        self.sprite.shape(type[:-4] + "_filled.gif")

    def uncage(self):
        self.sprite.shape(constants.enemy_sprite)


    def delete(self):
        global screen
        screen._turtles.remove(self.sprite)
        self.sprite.reset()
        del self

class Bullet:
    def __init__(self, angle, location, speed, lifetime, tick):
        self.angle, self.x, self.y, self.speed, self.lifetime, self.tick = angle, location[0], location[1], speed, lifetime, tick

        self.size = constants.bullet_size

        self.sprite = turtle.Turtle()
        self.sprite.up()
        self.sprite.radians()

        self.sprite.shape(constants.bullet_sprite + str(constants.radian_to_8(angle)) + ".gif")


    def move(self, screensize):
        self.x += self.speed * math.cos(self.angle)
        self.y += self.speed * math.sin(self.angle)

        self.x = self.x % screensize[0]
        self.y = self.y % screensize[1]

        self.sprite.goto(self.x, self.y)

    def expired(self, current_tick):
        time = max(min((current_tick - self.tick)/self.lifetime, 1), 0)

        if time == 1:
            self.delete()
            return True
        else:
            return False

    def delete(self):
        global screen
        screen._turtles.remove(self.sprite)
        self.sprite.reset()
        del self

class Cage:
    def __init__(self, angle, location, attack, tick, key):
        self.angle, self.x, self.y, self.tick, self.key = angle, location[0], location[1], tick, key

        self.distance, self.ticks_to_stop, self.a = attack[0], attack[1], attack[2]

        self.size = constants.cage_size

        self.sprite = turtle.Turtle()
        self.sprite.up()
        self.sprite.radians()
        self.sprite.shape(attack[5] + ".gif")
        self.sprite.tiltangle(self.angle)

    def move(self, screensize, current_tick):
        time = max(min((current_tick - self.tick)/self.ticks_to_stop, 1), 0)
        magnitude = self.distance * constants.move_curve(time, self.a)

        self.x = self.x % screensize[0]
        self.y = self.y % screensize[1]

        target_x = magnitude * math.cos(self.angle)
        target_y = magnitude * math.sin(self.angle)

        self.sprite.goto((self.x + target_x) % screensize[0], (self.y + target_y) % screensize[1])

    def delete(self):
        global screen
        screen._turtles.remove(self.sprite)
        self.sprite.reset()
        del self


class Player():
    def __init__(self, x, y, tick):
        self.x = x
        self.y = y
        self.tick = tick
        self.sprite = turtle.Turtle()
        self.sprite.up()
        self.sprite.radians()
        self.sprint_left = 1
        self.sprite.shape(constants.player_sprite)
        self.hp = 100

    def move(self, move, sprint, angle, screensize):
        if sprint:
            magnitude = constants.player_speed * constants.sprint_multiplier
        else:
            magnitude = constants.player_speed

        if move[1]:

            self.x += magnitude * math.cos(move[0])
            self.y += magnitude * math.sin(move[0])

        self.x = self.x % screensize[0]
        self.y = self.y % screensize[1]

        self.sprite.goto(self.x, self.y)

    def delete(self):
        global screen
        screen._turtles.remove(self.sprite)
        self.sprite.reset()
        del self




def clear_bullets():
    global bullets
    bullets = []

# def update_bg():
#     global screen, background, bg
#     num_tiles_x = screen.cv.winfo_width() // constants.bg_width
#     num_tiles_y = screen.cv.winfo_height() // constants.bg_height

#     for i in bg:
#         i.pack_forget()


#     # Draw the image multiple times across the window
#     for x in range(num_tiles_x+1):
#         for y in range(num_tiles_y+1):
#             bg.append(turtle.TK.Label(image=background))
#             bg[(((num_tiles_x+2)*x)+y)].place(x = x * constants.bg_width + 109, y = y * constants.bg_height + 109)

def add_shapes(screen):
    screen.addshape(constants.enemy_sprite)
    screen.addshape(constants.player_sprite)
    for attack in attacks.base_attacks.values():
        screen.addshape(attack[5] + ".gif")
        screen.addshape(attack[5] + "_filled.gif")

    for i in range(8):
        screen.addshape(constants.bullet_sprite + str(i) + ".gif")

def screen_setup():
    global screen

    clear_bullets()

    screen = turtle.Screen()
    turtle.bgpic(constants.background)
    screen.tracer(0)
    screen.listen()
    screen.setworldcoordinates(-1, -1, screen.window_width() - 1, screen.window_height() - 1)

    add_shapes(screen)

    return screen