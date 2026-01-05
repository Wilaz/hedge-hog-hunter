import classes
import keys
import turtle
import constants
import attacks
import debug
import gameover
import random
import win
import time
import ui

def init(s, r, diff):
    global current_tick, root, cages, bullets, screen, root, player, enemies, caged, difficulty
    screen, root, difficulty = s, r, diff
    cages, bullets, enemies, caged, classes.bullets = [], [], [], [], []
    current_tick = 0
    screen.clear()
    screen.tracer(0)
    attacks.init()
    keys.init(screen, root)
    ui.init(screen)

    for i in range(int(constants.enemy_count*difficulty)):
        rand = (0,0)
        while constants.get_distance(rand, (.5, .5)) > .4:
            rand = (random.random(), random.random())
        
        location = (rand[0] * root.winfo_width(), rand[1] * root.winfo_height())
        enemies.append(classes.Enemy(location, difficulty))

    player = classes.Player(root.winfo_width()/2, root.winfo_height()/2, current_tick)

    turtle.bgpic(constants.background)

    tick()
    screen.mainloop()


def tick():
    global current_tick, root, cages, bullets, player, screen, enemies, caged, difficulty
    tick_time = time.time()
    times = []

    current_tick += int(1*constants.target_framerate)

    window_size = (root.winfo_width(), root.winfo_height())
    player_location = (player.x, player.y)


    times.append(time.time()) # 0

    attack = keys.get_attack()

    times.append(time.time()) # 1

    # if current_tick % 200 == 0:
    #     bullets.append(classes.Bullet(constants.get_angle(player_location, (100, 100)), (100, 100), 15, 30000, current_tick))

    if keys.attack():
        if attacks.has(attack, current_tick):
            cages.append(classes.Cage(keys.compare_to_mouse(player_location), player_location, attacks.get_attack(attack), current_tick, attack))
            attacks.use(attack, current_tick)

    times.append(time.time()) # 2

    for cage in cages:
        cage.move(window_size, current_tick)
        if cage.sprite.distance(player.sprite) < constants.player_size + cage.size and current_tick - 20 > cage.tick:
            attacks.pickup(cage.key)
            cages.remove(cage)
            cage.delete()
            break
        for enemy in enemies:
            if cage.sprite.distance(enemy.sprite) < enemy.size + cage.size:
                enemy.cage(cage.sprite.shape())
                caged.append((enemy, current_tick))
                enemies.remove(enemy)
                attacks.pickup(cage.key)
                cages.remove(cage)
                cage.delete()

    times.append(time.time()) # 3

    for enemy in caged:
        if enemy[1] + (constants.enemy_tte * difficulty)< current_tick:
            enemy[0].uncage()
            enemies.append(enemy[0])
            caged.remove(enemy)

        if enemy[0].sprite.distance(player.sprite) < constants.player_size + enemy[0].size:
            caged.remove(enemy)
            enemy[0].delete()

    times.append(time.time()) # 4

    for bullet in classes.bullets:
        bullet.move(window_size)
        if bullet.expired(current_tick):
            classes.bullets.remove(bullet)
            
        elif bullet.sprite.distance(player.sprite) < constants.player_size + bullet.size:
            classes.bullets.remove(bullet)
            bullet.delete()
            player.hp -= 25

    times.append(time.time()) # 5

    for enemy in enemies:
        enemy.move(window_size, player_location, current_tick)


    player.move(keys.get_movment(), keys.sprinting(), keys.compare_to_mouse(player_location), window_size)

    times.append(time.time()) # 6

    if constants.debug:
        debug.printout(player.hp, player.sprint_left, attacks.get_ammo(), attack, current_tick, times, tick_time)

    ui.update(player.hp, attacks.get_ammo(), attack, window_size)


    if player.hp <= 0 or len(enemies) + len(caged) <= 0:
        if player.hp <= 0:
            gameover.gameover(root)
        else:
            win.win(root)

        player.delete()
        for bullet in classes.bullets:
            bullet.delete()
        for enemy in enemies:
            enemy.delete()
        for cage in cages:
            cage.delete()
        for enemy in caged:
            enemy[0].delete()
        ui.hide()
        root.quit()

    else:
        screen.update()
        screen.ontimer(tick, int(1000/constants.target_framerate))