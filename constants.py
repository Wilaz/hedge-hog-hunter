import math

def move_curve(x, a):
    return math.log(a*x+1, 2)/math.log(a+1, 2)

def get_angle(a, b):
    return math.atan2(a[1] - b[1], a[0] - b[0])

def get_distance(a, b):
    return math.sqrt((a[1] - b[1])**2+(a[0] - b[0])**2)

def radian_to_8(radian):
    return int((radian/math.pi-.125)*4)%8

def get_font(screen_x):
    return ("courier", int(screen_x/15), "bold")


debug = False
target_framerate = 60
touhou = False

player_speed = 5
enemy_speed = 5
bullet_speed = 10
sprint_multiplier = 1.5

player_size = 10
cage_size = 32
bullet_size = 8
enemy_size = 16

enemy_range = .15
enemy_affinity = 0.05
enemy_count = 5
enemy_attack_chance = 100

enemy_tte = 8000
bullet_lifetime = 8000
message_time = 5

player_sprite = "./images/player.gif"
enemy_sprite = "./images/enemy.gif"
bullet_sprite = "./images/bullet-"
background = "./images/background.gif"
title = "./images/title.gif"

win_sound = "./sounds/win.wav"
lose_sound = "./sounds/lose.wav"

title_players = 5
message_time = 5
bg_width = 240
bg_height = 240