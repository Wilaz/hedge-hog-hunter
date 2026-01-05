# .875 : .125
# 2:1:2

LINE_UP = '\033[1A'
LINE_CLEAR = '\x1b[2K'

def printout(hp, sprint, ammo, attack, tick, times, tick_time):
    message = ""
    
    for i in times:
        message += str(round((i - tick_time) * 100000)/100) + ", "

    print('HP: {hp}, sprint: {sprint}, ammo: {ammo}, current attack: {attack}'.format(hp=hp, sprint=sprint, ammo=ammo, attack=attack), flush=True)
    print(message, flush=True)

    for i in range(2):
        print(LINE_UP, end=LINE_CLEAR)
