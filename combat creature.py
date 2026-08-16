import time

#liste de kashu
def kasha():
    
    nom_du_joueur= input("quel est votre nom : ")

    print(f"-BIENVENUE {nom_du_joueur}, vous avez {diamant}💎, diamant dans votre sac" )
    print(f"-votre creature🦈 s'appelle {nom_du_creature} ; ")
    print(f"-voici ses caractéristiques,pouvoir {power}⚡,attack {attackk},protection {protection}🛡️. et une durée de vie de {life}")
    print("votre premier combats ce face a kasha creature de l'eau🌊")
    print("attackez")
    attack= input("ecrivez votre attack : ")
    
    if attack == "feu":
        print("🫣😲votre attack lui touche et il reste encore en vie se son tour de jouer")
        time.sleep(4)
        print("il vous lance une rafale violent")
        print("💥💥💥")
        print("GAME 🎮 OVER")
    elif attack == "feufeu":
        print("vous avez utilisé le coup secret 😵🤯")
        print("votre attack la tueà un coup")
        print("vous avez gagné🤓")
        print("You WIN💥🤯")
    else:
         
        print("🫣😲votre attack lui touche et il reste encore en vie se son tour de jouer")
        time.sleep(4)
        print("il vous lance une rafale violent")
        print("💥💥💥")
        print("GAME 🎮 OVER")   
        
def chiga1():
    
    nom_du_joueur= input("quel est votre nom : ")

    print(f"-BIENVENUE {nom_du_joueur}, vous avez {diamant}💎, diamant dans votre sac" )
    print(f"-votre creature🦈 s'appelle {nom_du_creature} ; ")
    print(f"-voici ses caractéristiques,pouvoir {power}⚡,attack {attackk},protection {protection}🛡️. et une durée de vie de {life}")
    print("votre premier combats ce face a chiga1 creature de du feu🔥")
    print("attackez")
    attack= input("ecrivez votre attack : ")
    
    if attack == "eau":
        print("🫣😲votre attack lui touche et il reste encore en vie se son tour de jouer")
        time.sleep(4)
        print("il vous lance une rafale violent")
        print("💥💥💥")
        print("GAME 🎮 OVER")
    elif attack == "eaueau":
        print("vous avez utilisé le coup secret 😵🤯")
        print("votre attack la tueà un coup")
        print("vous avez gagné🤓")
        print("You WIN💥🤯")
    else:
        print("🫣😲votre attack lui touche et il reste encore en vie se son tour de jouer")
        time.sleep(4)
        print("il vous lance une rafale violent")
        print("💥💥💥")
        print("GAME 🎮 OVER")
        
        
        
def chiga2():
    
    nom_du_joueur= input("quel est votre nom : ")

    print(f"-BIENVENUE {nom_du_joueur}, vous avez {diamant}💎, diamant dans votre sac" )
    print(f"-votre creature🦈 s'appelle {nom_du_creature} ; ")
    print(f"-voici ses caractéristiques,pouvoir {power}⚡,attack {attackk},protection {protection}🛡️. et une durée de vie de {life}")
    print("votre premier combats ce face a chiga2 creature de la terre")
    print("attackez")
    attack= input("ecrivez votre attack : ")
    
    if attack == "plante":
        print("🫣😲votre attack lui touche et il reste encore en vie se son tour de jouer")
        time.sleep(4)
        print("il vous lance une rafale violent")
        print("💥💥💥")
        print("GAME 🎮 OVER")
    elif attack == "plantee":
        print("vous avez utilisé le coup secret 😵🤯")
        print("votre attack la tueà un coup")
        print("vous avez gagné🤓")
        print("You WIN💥🤯")
    else:
         
        print("🫣😲votre attack lui touche et il reste encore en vie se son tour de jouer")
        time.sleep(4)
        print("il vous lance une rafale violent")
        print("💥💥💥")
        print("GAME 🎮 OVER")  
        
def toro():
    
    nom_du_joueur= input("quel est votre nom : ")

    print(f"-BIENVENUE {nom_du_joueur}, vous avez {diamant}💎, diamant dans votre sac" )
    print(f"-votre creature🦈 s'appelle {nom_du_creature} ; ")
    print(f"-voici ses caractéristiques,pouvoir {power}⚡,attack {attackk},protection {protection}🛡️. et une durée de vie de {life}")
    print("votre premier combats ce face a toro creature du desert")
    print("attackez")
    attack= input("ecrivez votre attack : ")
    
    if attack == "feu":
        print("🫣😲votre attack lui touche et il reste encore en vie se son tour de jouer")
        time.sleep(4)
        print("il vous lance une rafale violent")
        print("💥💥💥")
        print("GAME 🎮 OVER")
    elif attack == "eaueau":
        print("vous avez utilisé le coup secret 😵🤯")
        print("votre attack la tueà un coup")
        print("vous avez gagné🤓")
        print("You WIN💥🤯")
    else:
         
        print("🫣😲votre attack lui touche et il reste encore en vie se son tour de jouer")
        time.sleep(4)
        print("il vous lance une rafale violent")
        print("💥💥💥")
        print("GAME 🎮 OVER")    
        
                
        
                
nom_du_creature = "Kashi"
power = "feu🔥,eau,terre,plante"
attackk = 20
protection = 30
life = 100
diamant = 100


def co():
    adv = input("qui voulez vous combattre : kasha, chiga1,chiga2, toro : ")
    if adv == "kasha":
        kasha()
        co()
  
    elif adv == "chiga1":
        chiga1()
        co()
   
    elif adv == "chiga2":
        chiga2()
        co()
  
    elif adv == "toro":
        toro()
        co()
   
    
        

co()
        
