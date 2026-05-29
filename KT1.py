import random as rnd


rand = rnd.randint(1930,1950)

count = 0
while count <= 3:
    us = input('')
    if us.isupper() == True:
        print(f"НЕТ, НИ РАЗУ С {rand} ГОДА!")
        if us == "ПОКА!":
            count += 1
        else:
            count = 0
    else:
        print("АСЬ?! ГОВОРИ ГРОМЧЕ, ВНУЧЕК!")
    if count == 3:
        print('ДО СВИДАНИЯ, МИЛЫЙ!')
        break
