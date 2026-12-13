#Name: Braylee Gramer
#Class: 6th Hour
#Assignment: Semester Project 1

import random,time


#Due to weird time travelling circumstances beyond explanation, you find yourself in 2018 or so
#working for Larian Studios. Currently, they are working on the early prototypes of the hype
#upcoming game "Baldur's Gate 3". BG3 is a game that uses the Dungeons & Dragons 5th edition rules
#as its framework for gameplay. You have been given a basic dictionary of some of the main hero
#characters and some of the enemies they may face, and are tasked with making an early prototype
#of one of the party members fighting against an enemy until one of them hits zero HP (dies).

partyDict = {
    "Laezel" : {
        "HP" : 48,
        "Init" : 1,
        "AC" : 17,
        "AtkMod": 6,
        "Damage" : random.randint(1,6) + random.randint(1,6) + 3
    },
    "Shadowheart" : {
        "HP" : 40,
        "Init" : 1,
        "AC" : 18,
        "AtkMod": 4,
        "Damage" : random.randint(1,6) + 3,
    },
    "Gale" : {
        "HP" : 32,
        "Init" : 1,
        "AC" : 14,
        "AtkMod": 6,
        "Damage" : random.randint(1,10) + random.randint(1,10),
    },
    "Astarion" : {
        "HP" : 40,
        "Init" : 3,
        "AC" : 14,
        "AtkMod": 5,
        "Damage" : random.randint(1,8) + random.randint(1,6) + 4,
    }
}

enemyDict = {
    "Goblin" : {
        "HP" : 7,
        "Init" : 0,
        "AC" : 12,
        "AtkMod": 4,
        "Damage" : random.randint(1,6) + 2
    },
    "Orc": {
        "HP" : 15,
        "Init": 1,
        "AC" : 13,
        "AtkMod": 5,
        "Damage" : random.randint(1,12) + 3
    },
    "Troll": {
        "HP" : 84,
        "Init": 1,
        "AC" : 15,
        "AtkMod": 7,
        "Damage" : random.randint(1,6) + random.randint(1,6) + 4
    },
    "Mindflayer": {
        "HP" : 71,
        "Init": 1,
        "AC" : 15,
        "AtkMod": 7,
        "Damage" : random.randint(1,10) + random.randint(1,10) + 4
    },
    "Dragon": {
        "HP" : 127,
        "Init": 2,
        "AC" : 18,
        "AtkMod": 7,
        "Damage" : random.randint(1,10) + random.randint(1,10) + random.randint(1,8) + 4
    },
}
#Combat consists of these steps:

#1. Rolling for 'initiative' to see who goes first. This is determined by rolling a
#20-sided die (d20) and adding their initiative modifier (If the roll is the same,
#assume the hero goes first).
herolist=["Laezel","Shadowheart","Gale","Astarion"]
player=random.randint(0,3)
heroname=herolist[player]
enemylist=["Goblin","Orc","Troll","Mindflayer","Dragon"]
enemyy=random.randint(0,4)
enemyname=enemylist[enemyy]
print(heroname)
print(enemyname)

herohp=partyDict[heroname]["HP"]
enemyHP=enemyDict[enemyname]["HP"]

h=(random.randint(1,20,)+partyDict[heroname]["Init"])
e=(random.randint(1,20)+enemyDict[enemyname]["Init"])
print(h)
print(e)

# 2. Rolling to attack. This is determined by rolling a 20-sided die (d20) and adding their
# attack modifier. The attack hits if it matches or is higher than the target's Armor Class (AC).
# If the d20 rolled to attack is an unmodified ("natural") 20, the attack automatically hits and
# the character deals double damage. If the d20 rolled to attack is an unmodified ("natural") 1,
# the attack automatically misses
while(herohp>0 and enemyHP>0):
    if(h>=e):
        roll=random.randint(1,20)
        if(roll==20):
            dmg=partyDict[heroname]["Damage"]*2
            enemyHP-=dmg
            print("crit",dmg)
        elif(roll==1):
            print("miss")
        elif(roll+partyDict[heroname]["AtkMod"]>enemyDict[enemyname]["AC"]):
            dmg=partyDict[heroname]["Damage"]
            enemyHP-=dmg
            print("hit",dmg)
        else :
            print("miss")
        roll=random.randint(1,20)
        if(roll==20):
            dmg=enemyDict[enemyname]["Damage"]*2
            herohp-=dmg
            print("enemy crit",dmg)
        elif(roll==1):
            print("enemy miss")
        elif(roll+enemyDict[enemyname]["AtkMod"]>partyDict[heroname]["AC"]):
            dmg=enemyDict[enemyname]["Damage"]
            herohp-=dmg
            print("enemy hit",dmg)
        else :
            print("enemy miss")
    else :
        roll=random.randint(1,20)
        if(roll==20):
            dmg=enemyDict[enemyname]["Damage"]*2
            herohp-=dmg
            print("enemy crit",dmg)
        elif(roll==1):
            print("enemy miss")
        elif(roll+enemyDict[enemyname]["AtkMod"]>partyDict[heroname]["AC"]):
            dmg=enemyDict[enemyname]["Damage"]
            herohp-=dmg
            print("enemy hit",dmg)
        else :
            print("enemy miss")
        roll=random.randint(1,20)
        if(roll==20):
            dmg=partyDict[heroname]["Damage"]*2
            enemyHP-=dmg
            print("crit",dmg)
        elif(roll==1):
            print("miss")
        elif(roll+partyDict[heroname]["AtkMod"]>enemyDict[enemyname]["AC"]):
            dmg=partyDict[heroname]["Damage"]
            enemyHP-=dmg
            print("hit",dmg)
        else :
            print("miss")
    print(herohp)
    print(enemyHP)

# 3. If the attack hits, roll damage and subtract it from the target's hit points.

# 4. The second in initiative rolls to attack (and rolls damage) afterwards.

#5. Repeat steps 2-5 until one of the characters is dead.
if(herohp<=0):
    print(heroname,"died")
else :
    print(heroname,"wins")