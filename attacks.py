def init():
    global base_attacks, attacks_out, attacks_cooldown
    # range, time to stop in ticks, curve a value, cooldown in ticks, max
    base_attacks = {
        0: (150, 1000, 50, 1000, 5, "./images/cage"),
        1: (300, 1500, 50, 1500, 2, "./images/cage_lr")
    }

    attacks_out = [0, 0]
    attacks_cooldown = [0, 0]

def get_attack(key):
    global base_attacks
    return base_attacks[key]

def pickup(key):
    global attacks_out
    attacks_out[key] -= 1

def use(key, tick):
    global attacks_out, attacks_cooldown
    attacks_out[key] += 1
    attacks_cooldown[key] = tick
    

def has(key, tick):
    global base_attacks, attacks_out, attacks_cooldown
    if attacks_out[key] < base_attacks[key][4]:
        if attacks_cooldown[key] + base_attacks[key][3] < tick:
            return True

    return False

def get_ammo():
    return attacks_out